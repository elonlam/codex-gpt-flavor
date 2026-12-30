# -*- coding: utf-8 -*-
"""Tavily keyless（免账号、免 key，共享限流）搜索与正文提取。

  python tavily.py search "关键词" [--count 8] [--depth basic|advanced] [--json]
  python tavily.py extract <url> [<url> ...] [--depth basic|advanced] [--max-chars 3000] [--json]

实测（2026-12-18）：search 0.4–1.1s，extract 0.8s（返回 markdown）；约 10 次左右会被 IP 级限流：
HTTP 429 {"error":{"code":"ip_rate_limit_exceeded",...}}，Retry-After: 600（10 分钟后可再用）。
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

API = "https://api.tavily.com"
HEADERS = {
    "Content-Type": "application/json",
    "X-Tavily-Access-Mode": "keyless",
    "User-Agent": "Mozilla/5.0",
}


def post(path, payload, timeout=40):
    req = urllib.request.Request(API + path, data=json.dumps(payload).encode("utf-8"), method="POST", headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Tavily keyless 搜索/提取（免 key，轻量限流）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query", nargs="+")
    s.add_argument("--count", type=int, default=8)
    s.add_argument("--depth", choices=["basic", "advanced"], default="basic")
    s.add_argument("--json", action="store_true")
    e = sub.add_parser("extract")
    e.add_argument("urls", nargs="+")
    e.add_argument("--depth", choices=["basic", "advanced"], default="basic")
    e.add_argument("--max-chars", type=int, default=3000)
    e.add_argument("--json", action="store_true")
    ns = ap.parse_args()

    try:
        if ns.cmd == "search":
            q = " ".join(ns.query).strip()
            d = post("/search", {"query": q, "max_results": ns.count, "search_depth": ns.depth})
            items = [{
                "title": it.get("title", ""),
                "url": it.get("url", ""),
                "snippet": (it.get("content") or "")[:500],
                "score": it.get("score"),
            } for it in d.get("results", [])]
            if ns.json:
                print(json.dumps({"query": q, "engine": "tavily-keyless", "items": items}, ensure_ascii=False, indent=1))
            else:
                for i, it in enumerate(items, 1):
                    print("%d. %s\n   %s\n   %s" % (i, it["title"], it["url"], it["snippet"][:200]))
                if not items:
                    print("(no results)")
            return 0
        else:
            urls = [u for u in ns.urls if u.startswith("http")]
            d = post("/extract", {"urls": urls, "extract_depth": ns.depth})
            results = [{"url": r.get("url", ""), "content": (r.get("raw_content") or "")[:ns.max_chars]} for r in d.get("results", [])]
            if ns.json:
                print(json.dumps({"engine": "tavily-keyless", "results": results, "failed": d.get("failed_results", [])}, ensure_ascii=False, indent=1))
            else:
                for r in results:
                    print("URL: " + r["url"])
                    print("-----")
                    print(r["content"])
                if d.get("failed_results"):
                    print("failed:", d["failed_results"])
            return 0
    except urllib.error.HTTPError as ex:
        body = ex.read().decode("utf-8", "ignore")[:400]
        if ex.code == 429:
            ra = ex.headers.get("Retry-After", "?")
            print("Tavily keyless 被限流（HTTP 429，Retry-After=%ss，10 分钟内别再用）：%s" % (ra, body))
            print("→ 改用 modsearch：powershell -ExecutionPolicy Bypass -File \"%USERPROFILE%\\.codex\\skills\\modsearch\\scripts\\run.ps1\" -q \"关键词\"")
            return 3
        print("Tavily HTTP %s: %s" % (ex.code, body))
        return 1
    except Exception as ex:
        print("Tavily error: %s: %s" % (type(ex).__name__, ex))
        return 1


if __name__ == "__main__":
    sys.exit(main())
