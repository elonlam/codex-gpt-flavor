---
name: browser-search
description: "用本机 Edge（headless + 持久 profile）直接打开百度搜索并读结果：免 key、不耗 modsearch 额度，约 2 秒/次。中文查询好用（生活、社区、中文资讯），可当 modsearch 之外的免费兜底；英文/技术细节仍用 modsearch。"
---

# 浏览器搜索（Edge headless → 百度）

`scripts\baidu_search.mjs`：playwright-core 驱动本机 Edge（headless + 持久 profile，技能目录 `profile\`），打开 `https://www.baidu.com/s?wd=...`，从 `div.result` 里取 title / 真实 url（`mu` 属性）/ snippet。

## 用法

```powershell
node "$env:USERPROFILE\.codex\skills\browser-search\scripts\baidu_search.mjs" --json --count 8 "关键词"
```

- JSON 输出：`{"query","engine":"baidu-browser","captcha":false,"elapsedMs":1652,"items":[{"title","url","snippet"}]}`
- `--headed` 弹可见窗口（headless 遇验证码时用）；`--timeout 20000`
- 退出码 2 = 百度弹了验证码

## 实测（2026-12-18）

| 查询 | 结果 | 评价 |
| --- | --- | --- |
| 小红书 推荐算法 机制 | 百科/CSDN/梅花网/人人都是产品经理 | ✅ 好，1.7s |
| 北京今天天气 | 中国天气网/2345/微博/中央气象台 | ✅ 好，2.0s |
| 英伟达 RTX 6090 发布时间 | 百科/贴吧/百家号 | ✅ 好，1.5s |
| React 19 useActionState 用法 | 抖音/网易/搜狐/简书 | ❌ 弱（百度英文技术语料差）→ 用 modsearch |

- 新 profile 第一次 headless 容易弹「百度安全验证」；先在 `--headed` 可见窗口过一次后，headless 连查 8+ 次都正常。
- 遇 `captcha:true`：`--headed` 手动过一次验证，或隔一会儿再查，或直接用 modsearch。别猛刷（间隔 ≥2–3 秒）。

## 浏览器里也试过、不行的

- Bing（浏览器版）：结果和 HTTP 抓取一样被泛化，长尾/英文不相关
- Sogou / 360：验证码；Google / DuckDuckGo / Brave：本机网络不通

## 读网页正文 --fetch（Edge 渲染，0 额度）

`powershell
node "$env:USERPROFILE\.codex\skills\browser-search\scripts\baidu_search.mjs" --fetch "https://..." --max-chars 6000
node "...\baidu_search.mjs" --fetch "https://..." --json
`

- 用 headless Edge 打开页面，取 rticle/main/[role=main] 的 innerText（没有就用 body），能跑 JS 渲染；输出 TITLE/URL/正文。
- 实测：docs.python.org 中文页干净正文；新浪首页可用（门户页导航较多）。
- 抓不到/需要登录 → 再用 modsearch -u "<url>"（云端浏览器，耗额度）。