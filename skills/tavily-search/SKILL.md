---
name: tavily-search
description: "Tavily 免账号 keyless 模式（免 key）：search + extract/读正文，0.4–1 秒；但 IP 级限流很紧（约 10 次 / 10 分钟，之后 HTTP 429 要等 600 秒）。只当应急兜底，主力仍用 modsearch；若配置了 tvly API key（1000 credits/月）可走 modsearch 的 tavily 引擎。"
---

# Tavily keyless（免账号、免 key，轻量限流）

`scripts\tavily.py`，只用 Python 标准库。请求带 `X-Tavily-Access-Mode: keyless` 头，不需要账号/API key。

## 用法

```powershell
python "$env:USERPROFILE\.codex\skills\tavily-search\scripts\tavily.py" search "关键词" --json --count 8
python "$env:USERPROFILE\.codex\skills\tavily-search\scripts\tavily.py" extract "https://..." --json --max-chars 3000
```

- `search` → `{"query","engine":"tavily-keyless","items":[{"title","url","snippet","score"}]}`（basic depth；`--depth advanced` 更贵）
- `extract` → 返回页面 markdown（`raw_content` 截断到 `--max-chars`）
- 返回码 3 = 被限流（HTTP 429 `ip_rate_limit_exceeded`，`Retry-After: 600`）→ 等 10 分钟或改 modsearch

## 实测（2026-12-18）

- search 0.4–1.1s，extract 0.8s；结果质量正常（跟官方 API 同一 schema）。
- 本机连发约 9–10 次（search+extract）后被 IP 级 429（body: `retry_after_seconds: 60`，header `Retry-After: 600`）；实测等 62 秒后恢复可用 → 大约 10 次/分钟的量级，只能轻量应急，别当主力。
- 想要 1000 credits/月：去 https://app.tavily.com 注册（不绑卡），拿到 `tvly-...` 后
  `modsearch config set tavily.apiKey <key>`（之后 modsearch 自动把 tavily 当兜底引擎；key 也能通过环境变量 `TAVILY_API_KEY` 给）。
