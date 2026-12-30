# -*- coding: utf-8 -*-
"""lit.py — 免费多源文献检索 / DOI 核验（Python 标准库，无 key）

  python lit.py search "主题词" [--since 2024] [--until 2026] [--limit 8]
                           [--source openalex,arxiv,crossref,europepmc,pubmed,doaj,core]
                           [--sort relevance|year|citations] [--abstract] [--json] [--json-out out.json] [--csv out.csv]
  python lit.py doi 10.1038/nature12373 [--json] [--json-out out.json]

数据源（2026-12-18 本机实测）：OpenAlex（偶发 429）、arXiv、Crossref、Europe PMC、PubMed、DOAJ、CORE（偶发 429）。
"""
import argparse
import csv
import html
import json
import math
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 lit-search/1.1")
UNPAYWALL_EMAIL = os.environ.get("UNPAYWALL_EMAIL", "research@example.org")
CTX_SECURE = ssl.create_default_context()
CTX_INSECURE = ssl._create_unverified_context()  # 仅用于本机证书链异常的 NCBI eutils
DEF_SOURCES = ["openalex", "arxiv", "crossref", "europepmc", "pubmed", "doaj", "core"]
MAX_LIMIT = 50
_STOPWORDS = {"and", "or", "not", "the", "of", "for", "in", "on", "with", "a", "an", "to", "from", "by",
              "is", "are", "was", "were", "be", "been", "that", "this", "it", "as", "at", "can", "do",
              "does", "how", "what", "why", "when", "which", "who", "will", "would", "should", "could",
              "has", "have", "had", "all"}


def _get(url, timeout=25, insecure=False, retries=0):
    ctx = CTX_INSECURE if insecure else CTX_SECURE
    last = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url, headers={"User-Agent": UA, "Accept": "application/json, text/xml, */*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 502, 503) and attempt < retries:
                time.sleep(1.5 + attempt)
                continue
            raise
        except Exception as e:
            last = e
            if attempt < retries:
                time.sleep(1.0)
                continue
            raise
    raise last


def _get_json(url, timeout=25, insecure=False, retries=0):
    return json.loads(_get(url, timeout=timeout, insecure=insecure, retries=retries).decode("utf-8", "ignore"))


def _clean(s, n=400):
    if isinstance(s, (list, tuple)):
        s = " ".join(str(x) for x in s if x)
    if isinstance(s, dict):
        s = s.get("title") or s.get("name") or s.get("value") or ""
    s = html.unescape(re.sub(r"<[^>]+>", " ", str(s or "")))
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n]


def _year(v):
    m = re.search(r"(19|20)\d{2}", str(v or ""))
    return int(m.group(0)) if m else None


def _norm_title(s):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", _clean(s, 500).lower())


def _norm_match(s):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", html.unescape(str(s or "")).lower()).strip()


def _authors_crossref(auth, limit=3):
    auth = auth or []
    names = []
    for a in auth[:limit]:
        fam = (a.get("family") or "").strip()
        giv = (a.get("given") or "").strip()
        name = (fam + (" " + giv[:1] if giv else "")).strip() or (a.get("name") or "").strip()
        if name:
            names.append(name)
    out = ", ".join(names)
    if len(auth) > limit:
        out += " et al."
    return out


# ---------------- sources: each returns (items, total) ----------------

def src_crossref(q, since, until, limit):
    p = {"query.bibliographic": q, "rows": str(limit),
         "select": "DOI,title,container-title,issued,is-referenced-by-count,abstract,author,type,URL",
         "mailto": UNPAYWALL_EMAIL}
    flt = []
    if since:
        flt.append("from-pub-date:%d-01-01" % since)
    if until:
        flt.append("until-pub-date:%d-12-31" % until)
    if flt:
        p["filter"] = ",".join(flt)
    j = _get_json("https://api.crossref.org/works?" + urllib.parse.urlencode(p), retries=1)
    m = j.get("message", {})
    out = []
    for it in m.get("items", []):
        auth = it.get("author") or []
        dp = (it.get("issued", {}).get("date-parts") or [[None]])[0]
        out.append({
            "title": _clean((it.get("title") or [""])[0], 300),
            "year": dp[0] if dp else None,
            "venue": _clean((it.get("container-title") or [""])[0], 120),
            "authors": _authors_crossref(auth)[:160],
            "doi": (it.get("DOI") or "").lower() or None,
            "url": it.get("URL"),
            "citations": it.get("is-referenced-by-count"),
            "type": it.get("type"),
            "abstract": _clean(it.get("abstract", ""), 400),
            "source": "crossref",
        })
    return out, m.get("total-results")


def src_europepmc(q, since, until, limit):
    query = "(%s)" % q
    if since or until:
        query += " AND (PUB_YEAR:[%d TO %d])" % (since or 1900, until or 3000)
    u = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
        {"query": query, "format": "json", "pageSize": limit})
    j = _get_json(u)
    out = []
    for it in j.get("resultList", {}).get("result", []):
        out.append({
            "title": _clean(it.get("title", ""), 300),
            "year": _year(it.get("pubYear")),
            "venue": _clean(it.get("journalTitle") or "", 120),
            "authors": _clean(it.get("authorString") or "", 160),
            "doi": (it.get("doi") or "").lower() or None,
            "url": "https://europepmc.org/article/%s/%s" % (it.get("source", "MED"), it.get("id", "")),
            "citations": it.get("citedByCount"),
            "type": _clean(it.get("pubType", ""), 80),
            "abstract": _clean(it.get("abstractText", ""), 400),
            "source": "europepmc",
        })
    return out, j.get("hitCount")


def _arxiv_query(q, since, until):
    phrases = [p.strip() for p in re.findall(r'"([^"]+)"', q) if p.strip()]
    rest = re.sub(r'"[^"]+"', " ", q)
    toks = [t for t in re.findall(r"[A-Za-z0-9]+", rest) if t.lower() not in _STOPWORDS][:10]
    parts = ['all:"%s"' % p.replace('"', "") for p in phrases]
    parts += ["all:" + t for t in toks]
    if not parts:
        parts = ["all:" + re.sub(r'[^A-Za-z0-9]+', " ", q).strip()]
    qs = " AND ".join(parts)
    if since or until:
        qs += " AND submittedDate:[%d01010000 TO %d12312359]" % (since or 1990, until or 3000)
    return qs


def src_arxiv(q, since, until, limit):
    p = {"search_query": _arxiv_query(q, since, until), "max_results": str(limit), "sortBy": "relevance"}
    raw = _get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(p)).decode("utf-8", "ignore")
    tm = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", raw)
    total = int(tm.group(1)) if tm else None
    out = []
    for e in re.findall(r"<entry>(.*?)</entry>", raw, re.S):
        t = re.search(r"<title>(.*?)</title>", e, re.S)
        pub = re.search(r"<published>(.*?)</published>", e)
        ident = re.search(r"<id>(.*?)</id>", e)
        summ = re.search(r"<summary>(.*?)</summary>", e, re.S)
        all_names = re.findall(r"<name>(.*?)</name>", e)
        names = all_names[:3]
        out.append({
            "title": _clean(t.group(1), 300) if t else "",
            "year": _year(pub.group(1)) if pub else None,
            "venue": "arXiv",
            "authors": ", ".join(names) + (" et al." if len(all_names) > 3 else ""),
            "doi": None,
            "url": ident.group(1) if ident else "",
            "citations": None,
            "type": "preprint",
            "abstract": _clean(summ.group(1), 400) if summ else "",
            "source": "arxiv",
        })
    return out, total


def src_doaj(q, since, until, limit):
    dq = q
    if since or until:
        dq = "bibjson.year:[%d TO %d] AND (%s)" % (since or 1900, until or 3000, q)
    u = "https://doaj.org/api/search/articles/" + urllib.parse.quote(dq) + "?pageSize=%d" % limit
    j = _get_json(u)
    out = []
    for r in j.get("results", []):
        b = r.get("bibjson", {}) or {}
        doi = None
        for ident in b.get("identifier", []):
            if (ident.get("type") or "").lower() == "doi":
                doi = (ident.get("id") or "").lower()
        links = b.get("link") or []
        url = links[0].get("url") if links and isinstance(links[0], dict) else None
        out.append({
            "title": _clean(b.get("title", ""), 300),
            "year": _year(b.get("year")),
            "venue": _clean((b.get("journal") or {}).get("title") or "", 120),
            "authors": ", ".join(_clean(a.get("name", ""), 80) for a in (b.get("author") or [])[:3]),
            "doi": doi or None,
            "url": url,
            "citations": None,
            "type": "article",
            "abstract": _clean(b.get("abstract", ""), 400),
            "source": "doaj",
        })
    return out, j.get("total")


def src_openalex(q, since, until, limit):
    p = {"search": q, "per-page": str(limit), "mailto": UNPAYWALL_EMAIL}
    flt = []
    if since:
        flt.append("from_publication_date:%d-01-01" % since)
    if until:
        flt.append("to_publication_date:%d-12-31" % until)
    if flt:
        p["filter"] = ",".join(flt)
    j = _get_json("https://api.openalex.org/works?" + urllib.parse.urlencode(p), retries=1)
    out = []
    for it in j.get("results", []):
        inv = it.get("abstract_inverted_index")
        abstract = ""
        if inv:
            pos = {}
            for w, idxs in inv.items():
                for i in idxs or []:
                    pos[i] = w
            abstract = " ".join(pos[k] for k in sorted(pos))
        src = ((it.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        names = [a.get("author", {}).get("display_name", "") for a in (it.get("authorships") or [])[:3]]
        doi = (it.get("doi") or "").replace("https://doi.org/", "").lower() or None
        out.append({
            "title": _clean(it.get("title") or it.get("display_name") or "", 300),
            "year": it.get("publication_year"),
            "venue": _clean(src, 120),
            "authors": ", ".join(n for n in names if n)[:160],
            "doi": doi,
            "url": it.get("doi") or (it.get("primary_location") or {}).get("landing_page_url"),
            "citations": it.get("cited_by_count"),
            "type": it.get("type"),
            "abstract": _clean(abstract, 400),
            "source": "openalex",
        })
    return out, (j.get("meta") or {}).get("count")


def src_pubmed(q, since, until, limit):
    p = {"db": "pubmed", "term": q, "retmode": "json", "retmax": str(limit), "sort": "relevance"}
    if since or until:
        p.update({"mindate": str(since or 1800), "maxdate": str(until or 3000), "datetype": "pdat"})
    j = _get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode(p),
                  insecure=True)
    es = j.get("esearchresult", {})
    ids = es.get("idlist", [])
    total = int(es.get("count", 0) or 0)
    if not ids:
        return [], total
    u2 = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(ids)
    res = _get_json(u2, insecure=True).get("result", {})
    out = []
    for pid in ids:
        it = res.get(pid, {})
        doi = None
        for aid in (it.get("articleids") or []):
            if aid.get("idtype") == "doi":
                doi = (aid.get("value") or "").lower()
        out.append({
            "title": _clean(it.get("title", ""), 300),
            "year": _year(it.get("pubdate")),
            "venue": _clean(it.get("source", ""), 120),
            "authors": ", ".join(a.get("name", "") for a in (it.get("authors") or [])[:3]),
            "doi": doi or None,
            "url": "https://pubmed.ncbi.nlm.nih.gov/%s/" % pid,
            "citations": None,
            "type": "article",
            "abstract": "",
            "source": "pubmed",
        })
    return out, total


def src_core(q, since, until, limit):
    u = "https://api.core.ac.uk/v3/search/works?" + urllib.parse.urlencode({"q": q, "limit": limit})
    j = _get_json(u, timeout=40, retries=1)
    out = []
    for it in j.get("results", []):
        if not isinstance(it, dict):
            continue
        yr = _year(it.get("yearPublished"))
        if since and yr and yr < since:
            continue
        if until and yr and yr > until:
            continue
        venue = ""
        journals = it.get("journals") or []
        if isinstance(journals, list) and journals and isinstance(journals[0], dict):
            venue = _clean(journals[0].get("title") or "", 120)
        if not venue:
            pub = it.get("publisher")
            venue = _clean(pub, 120) if isinstance(pub, str) else ""
        urls = it.get("sourceFulltextUrls")
        if not isinstance(urls, list):
            urls = []
        if urls and isinstance(urls[0], dict):
            urls = [urls[0].get("url") or ""]
        urls = [u for u in urls if isinstance(u, str) and u]
        url = it.get("downloadUrl") or (urls[0] if urls else None)
        names = [a.get("name", "") for a in (it.get("authors") or [])[:3] if isinstance(a, dict)]
        out.append({
            "title": _clean(it.get("title") or "", 300),
            "year": yr,
            "venue": venue,
            "authors": ", ".join(n for n in names if n)[:160],
            "doi": (it.get("doi") or "").lower() or None,
            "url": url,
            "citations": it.get("citationCount"),
            "type": it.get("documentType") or "",
            "abstract": _clean(it.get("abstract") or "", 400),
            "source": "core",
        })
    return out, j.get("totalHits")


SRC_FUNCS = {
    "crossref": src_crossref, "europepmc": src_europepmc, "arxiv": src_arxiv, "doaj": src_doaj,
    "openalex": src_openalex, "pubmed": src_pubmed, "core": src_core,
}


def _run_one(name, q, since, until, limit):
    t0 = time.time()
    try:
        items, total = SRC_FUNCS[name](q, since, until, limit)
        return {"source": name, "items": items, "total": total, "error": None, "sec": round(time.time() - t0, 1)}
    except urllib.error.HTTPError as e:
        return {"source": name, "items": [], "total": None, "error": "HTTP %s" % e.code,
                "sec": round(time.time() - t0, 1)}
    except Exception as e:
        return {"source": name, "items": [], "total": None,
                "error": "%s: %s" % (type(e).__name__, str(e)[:80]),
                "sec": round(time.time() - t0, 1)}


def _item_keys(it):
    keys = []
    if it.get("doi"):
        keys.append("doi:" + it["doi"].strip().lower())
    nt = _norm_title(it.get("title") or "")
    if nt:
        keys.append("t:" + nt[:160])
    return keys


def _merge_into(base, other):
    srcs = list(base.get("sources") or ([base.get("source")] if base.get("source") else []))
    for s in (other.get("sources") or ([other.get("source")] if other.get("source") else [])):
        if s and s not in srcs:
            srcs.append(s)
    base["sources"] = srcs

    if not base.get("doi") and other.get("doi"):
        base["doi"] = other["doi"]
    if not base.get("url") and other.get("url"):
        base["url"] = other["url"]
    if not base.get("venue") and other.get("venue"):
        base["venue"] = other["venue"]
    if not base.get("year") and other.get("year"):
        base["year"] = other["year"]
    if not base.get("type") and other.get("type"):
        base["type"] = other["type"]
    if len(other.get("abstract") or "") > len(base.get("abstract") or ""):
        base["abstract"] = other.get("abstract") or ""
    if len(other.get("authors") or "") > len(base.get("authors") or ""):
        base["authors"] = other.get("authors") or ""
    oc = other.get("citations")
    bc = base.get("citations")
    if isinstance(oc, (int, float)) and (not isinstance(bc, (int, float)) or oc > bc):
        base["citations"] = oc
    base["_pos"] = min(base.get("_pos", 99), other.get("_pos", 99))


def _dedupe_merge(results):
    merged, index = [], {}
    for r in results:
        for pos, raw in enumerate(r["items"]):
            it = dict(raw)
            it["_pos"] = pos
            it["sources"] = [it.get("source")] if it.get("source") else []
            keys = _item_keys(it)
            hit = next((index[k] for k in keys if k in index), None)
            if hit is not None:
                _merge_into(merged[hit], it)
                for k in _item_keys(merged[hit]):
                    index.setdefault(k, hit)
            else:
                idx = len(merged)
                merged.append(it)
                for k in keys:
                    index.setdefault(k, idx)
    return merged


def _query_tokens(q):
    toks = re.findall(r"[a-z0-9]+|[\u4e00-\u9fff]{2,}", q.lower())
    toks = [t for t in toks if (len(t) > 1) and t not in _STOPWORDS]
    return list(dict.fromkeys(toks))[:12]


def _query_phrase(q):
    m = re.search(r'"([^"]{3,80})"', q)
    if m:
        return m.group(1).lower().strip()
    if re.search(r"\b(?:AND|OR|NOT)\b", q):
        return ""
    p = re.sub(r"\s+", " ", q.lower()).strip(" .?;")
    return p if 6 <= len(p) <= 80 and len(p.split()) <= 12 else ""


def _score_item(it, tokens, phrase):
    title = _norm_match(it.get("title") or "")
    body = _norm_match(" ".join([it.get("title") or "", it.get("abstract") or "", it.get("venue") or ""]))
    n = len(tokens) or 1
    th = sum(1 for t in tokens if t in title) / n
    bh = sum(1 for t in tokens if t in body) / n
    score = 55.0 * th + 25.0 * bh
    pn = _norm_match(phrase) if phrase else ""
    if pn and len(pn) >= 4:
        if pn in title:
            score += 22.0
        elif pn in body:
            score += 6.0
    cit = it.get("citations")
    if isinstance(cit, (int, float)) and cit > 0:
        score += min(12.0, math.log1p(cit) * 1.6)
    score += max(0.0, 10.0 - 1.5 * it.get("_pos", 5))
    return round(score, 1)


def _rank_items(merged, query, sort_mode):
    tokens, phrase = _query_tokens(query), _query_phrase(query)
    for it in merged:
        it["rankScore"] = _score_item(it, tokens, phrase)
        it.pop("_pos", None)
    if sort_mode == "year":
        merged.sort(key=lambda x: (-(x.get("year") or 0), -x["rankScore"], -(x.get("citations") or -1)))
    elif sort_mode == "citations":
        merged.sort(key=lambda x: (-(x.get("citations") if isinstance(x.get("citations"), (int, float)) else -1),
                                   -x["rankScore"], -(x.get("year") or 0)))
    else:
        merged.sort(key=lambda x: (-x["rankScore"], -(x.get("year") or 0),
                                   -(x.get("citations") if isinstance(x.get("citations"), (int, float)) else -1)))
    return merged


def cmd_search(a):
    a.query = " ".join(a.query).strip()
    if not a.query:
        print("查询不能为空", file=sys.stderr)
        return 2
    if a.since and a.until and a.since > a.until:
        print("--since 不能大于 --until", file=sys.stderr)
        return 2
    if a.limit < 1:
        print("--limit 必须 >= 1", file=sys.stderr)
        return 2
    if a.limit > MAX_LIMIT:
        print("--limit 已限制为 %d" % MAX_LIMIT, file=sys.stderr)
        a.limit = MAX_LIMIT

    req_sources = [s.strip().lower() for s in a.source.split(",") if s.strip()]
    bad = [s for s in req_sources if s not in SRC_FUNCS]
    if bad:
        print("未知来源: %s；可选: %s" % (", ".join(bad), ", ".join(DEF_SOURCES)), file=sys.stderr)
        return 2
    sources = req_sources or DEF_SOURCES

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=len(sources)) as ex:
        results = list(ex.map(lambda n: _run_one(n, a.query, a.since, a.until, a.limit), sources))
    merged = _rank_items(_dedupe_merge(results), a.query, a.sort)
    elapsed = round(time.time() - t0, 1)

    payload = None
    if a.json or a.json_out:
        payload = {
            "query": a.query, "since": a.since, "until": a.until, "sort": a.sort,
            "elapsedSec": elapsed,
            "sources": [{"source": r["source"], "n": len(r["items"]), "total": r["total"],
                         "error": r["error"], "sec": r["sec"]} for r in results],
            "items": merged,
        }
    if a.json_out:
        parent = os.path.dirname(os.path.abspath(a.json_out))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(a.json_out, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=1)
        print("已导出 JSON: " + a.json_out, file=sys.stderr)

    if a.json:
        print(json.dumps(payload, ensure_ascii=False, indent=1))
    else:
        print("查询: %s%s%s  | 排序: %s  (%.1fs)" % (
            a.query, ("  since %s" % a.since) if a.since else "",
            ("  until %s" % a.until) if a.until else "", a.sort, elapsed))
        print("来源: " + " | ".join(
            "%s %s %d/%s (%.1fs)%s" % (
                "✓" if not r["error"] else "✗", r["source"], len(r["items"]),
                r["total"] if r["total"] is not None else "?",
                r["sec"], (" " + r["error"]) if r["error"] else "")
            for r in results))
        print("=" * 100)
        for i, it in enumerate(merged, 1):
            srcs = "+".join(it.get("sources") or [it.get("source") or "?"])
            cit = (", %s cites" % it["citations"]) if isinstance(it.get("citations"), (int, float)) else ""
            typ = (" [%s]" % it["type"]) if it.get("type") else ""
            print("%d. [%s] %s (%s%s)%s" % (
                i, srcs, it.get("title") or "(no title)", it.get("year") or "?", cit, typ))
            meta = " | ".join(x for x in [
                it.get("venue") or "", it.get("authors") or "",
                ("doi:" + it["doi"]) if it.get("doi") else "",
                ("score %.1f" % it["rankScore"]),
            ] if x)
            print("    " + meta)
            if it.get("url"):
                print("    " + it["url"])
            if a.abstract and it.get("abstract"):
                print("    摘要: " + it["abstract"][:320])
        print("=" * 100)
        print("共 %d 条（去重后）| --json 全量 JSON，--csv 导出文献表，--sort year|citations 换排序" % len(merged))

    if a.csv:
        parent = os.path.dirname(os.path.abspath(a.csv))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(a.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["#", "title", "year", "venue", "authors", "doi", "url", "citations",
                        "source", "sources", "type", "rank_score", "abstract"])
            for i, it in enumerate(merged, 1):
                w.writerow([i, it.get("title", ""), it.get("year"), it.get("venue", ""),
                            it.get("authors", ""), it.get("doi") or "", it.get("url") or "",
                            it.get("citations"), it.get("source") or "",
                            ",".join(it.get("sources") or []), it.get("type") or "",
                            it.get("rankScore"), (it.get("abstract") or "")[:500]])
        print("已导出 CSV: " + a.csv, file=sys.stderr)
    return 0


def _doi_clean(s):
    s = (s or "").strip()
    s = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", s, flags=re.I)
    return s.strip().strip("/").lower()


def cmd_doi(a):
    doi = _doi_clean(a.doi)
    if not doi:
        print("DOI 不能为空", file=sys.stderr)
        return 2
    out = {"doi": doi, "crossref": None, "datacite": None, "unpaywall": None, "europepmc": None, "errors": []}

    try:
        j = _get_json("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        m = j.get("message", {})
        auth = m.get("author") or []
        out["crossref"] = {
            "title": _clean((m.get("title") or [""])[0], 400),
            "authors": _authors_crossref(auth, limit=8),
            "year": ((m.get("issued", {}).get("date-parts") or [[None]])[0] or [None])[0],
            "venue": _clean((m.get("container-title") or [""])[0], 200),
            "volume": m.get("volume"), "issue": m.get("issue"), "page": m.get("page"),
            "citations": m.get("is-referenced-by-count"), "type": m.get("type"),
            "abstract": _clean(m.get("abstract", ""), 800),
        }
    except Exception as e:
        out["errors"].append("crossref: %s %s" % (type(e).__name__, str(e)[:60]))

    if not out["crossref"]:
        try:
            j = _get_json("https://api.datacite.org/dois/" + urllib.parse.quote(doi, safe=""))
            attrs = (j.get("data") or {}).get("attributes") or {}
            titles = attrs.get("titles") or []
            creators = attrs.get("creators") or []
            container = attrs.get("container") or {}
            out["datacite"] = {
                "title": _clean(titles[0].get("title") if titles and isinstance(titles[0], dict) else "", 400),
                "authors": "; ".join(_clean(c.get("name") or "", 80) for c in creators[:8] if isinstance(c, dict)),
                "year": attrs.get("publicationYear"),
                "venue": _clean(container.get("title") if isinstance(container, dict) else "", 200),
                "publisher": _clean(attrs.get("publisher") if isinstance(attrs.get("publisher"), str) else "", 200),
                "type": ((attrs.get("types") or {}) if isinstance(attrs.get("types"), dict) else {}).get("resourceTypeGeneral"),
                "url": attrs.get("url"),
            }
        except Exception as e:
            out["errors"].append("datacite: %s %s" % (type(e).__name__, str(e)[:60]))

    try:
        j = _get_json("https://api.unpaywall.org/v2/%s?email=%s" % (
            urllib.parse.quote(doi), urllib.parse.quote(UNPAYWALL_EMAIL)))
        best = j.get("best_oa_location") or {}
        out["unpaywall"] = {
            "is_oa": j.get("is_oa"), "oa_status": j.get("oa_status"),
            "best_oa_url": best.get("url"), "best_pdf": best.get("url_for_pdf"),
            "journal": j.get("journal_name"), "publisher": j.get("publisher"),
        }
    except Exception as e:
        out["errors"].append("unpaywall: %s %s" % (type(e).__name__, str(e)[:60]))

    try:
        u = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
            {"query": 'DOI:"%s"' % doi, "format": "json", "pageSize": 1, "resultType": "core"})
        rs = _get_json(u).get("resultList", {}).get("result", [])
        if rs:
            it = rs[0]
            out["europepmc"] = {
                "pmid": it.get("pmid"), "pmcid": it.get("pmcid"),
                "isOpenAccess": it.get("isOpenAccess"),
                "abstract": _clean(it.get("abstractText", ""), 800),
                "citedByCount": it.get("citedByCount"),
            }
    except Exception as e:
        out["errors"].append("europepmc: %s %s" % (type(e).__name__, str(e)[:60]))

    found = bool(out["crossref"] or out["datacite"])
    if a.json_out:
        parent = os.path.dirname(os.path.abspath(a.json_out))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(a.json_out, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print("已导出 JSON: " + a.json_out, file=sys.stderr)
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0 if found else 1

    cr = out.get("crossref") or {}
    dc = out.get("datacite") or {}
    up = out.get("unpaywall") or {}
    ep = out.get("europepmc") or {}
    print("DOI: " + doi)
    if cr:
        print("标题: " + cr.get("title", ""))
        print("作者: " + cr.get("authors", ""))
        print("年份: %s | 期刊: %s | 卷期页: %s(%s):%s | 类型: %s | 被引: %s" % (
            cr.get("year"), cr.get("venue"), cr.get("volume") or "-", cr.get("issue") or "-",
            cr.get("page") or "-", cr.get("type"), cr.get("citations")))
    if dc:
        print("标题(DataCite): " + dc.get("title", ""))
        print("作者(DataCite): " + dc.get("authors", ""))
        print("年份: %s | 来源: %s | 类型: %s | URL: %s" % (
            dc.get("year"), dc.get("venue") or dc.get("publisher") or "-", dc.get("type"), dc.get("url")))
    if up:
        print("OA: %s (%s) | 最佳链接: %s | PDF: %s" % (
            up.get("is_oa"), up.get("oa_status"), up.get("best_oa_url"), up.get("best_pdf")))
    if ep:
        print("EuropePMC: pmid=%s pmcid=%s OA=%s cited=%s" % (
            ep.get("pmid"), ep.get("pmcid"), ep.get("isOpenAccess"), ep.get("citedByCount")))
    ab = (cr.get("abstract") or ep.get("abstract") or "").strip()
    if ab:
        print("摘要: " + ab[:600])
    if out["errors"]:
        print("注意: " + "; ".join(out["errors"]))
    return 0 if found else 1


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="lit.py — 免费多源文献检索 / DOI 核验")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query", nargs="+")
    s.add_argument("--since", type=int)
    s.add_argument("--until", type=int)
    s.add_argument("--limit", type=int, default=6)
    s.add_argument("--source", default=",".join(DEF_SOURCES))
    s.add_argument("--sort", choices=["relevance", "year", "citations"], default="relevance")
    s.add_argument("--json", action="store_true")
    s.add_argument("--json-out")
    s.add_argument("--csv")
    s.add_argument("--abstract", action="store_true")
    d = sub.add_parser("doi")
    d.add_argument("doi")
    d.add_argument("--json", action="store_true")
    d.add_argument("--json-out")
    a = ap.parse_args()
    if a.cmd == "search":
        return cmd_search(a)
    return cmd_doi(a)


if __name__ == "__main__":
    sys.exit(main())