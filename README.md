<div align="center">
  <img src="docs/images/banner.jpg" alt="Codex · GPT-Flavor — 让 DeepSeek 接入的 Codex，也有一身 GPT 味" width="100%">
</div>

<h3 align="center">Codex · GPT-Flavor</h3>
<p align="center"><b>给 DeepSeek 接入的 Codex，一副「GPT 味」的底子。</b><br>
优化准则 · 技能路由 · 对话内可视化 · 海报 / 生图 / 动画 / 表情包</p>

<p align="center">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-3B82F6?style=flat-square">
  <img alt="for Codex" src="https://img.shields.io/badge/for-Codex-111827?style=flat-square">
  <img alt="made for DeepSeek in Codex" src="https://img.shields.io/badge/built%20for-DeepSeek%20in%20Codex-22D3EE?style=flat-square">
  <img alt="skills" src="https://img.shields.io/badge/skills-16%20(9%20original%20%2B%207%20curated)-F59E0B?style=flat-square">
  <img alt="size" src="https://img.shields.io/badge/size-~2%20MB-6B7280?style=flat-square">
</p>

<p align="center">
  <a href="#-这是什么">这是什么</a> ·
  <a href="#-效果展示">效果展示</a> ·
  <a href="#-快速开始">快速开始</a> ·
  <a href="#-包里有什么">包里有什么</a> ·
  <a href="#-技能清单">技能清单</a> ·
  <a href="#-把可视化的倾向调高">调高可视化倾向</a> ·
  <a href="#-license">License</a>
</p>

---

## 💡 这是什么

**把「一个好用的 Codex」需要的三样东西，打成一个轻量的包：**

| 层 | 内容 | 解决什么 |
| --- | --- | --- |
| 🧭 **准则** | 一份 7 KB 的通用 `AGENTS.md` | 把「先结论、省 token、搜索分流、能画图就画图」写成默认行为，不用每轮重新交代 |
| 🧩 **技能** | 16 个技能：**9 个自研 + 7 个从社区精选**（均注明出处） | 搜索、文献、可视化、海报、生图、表情包、UI 审美……开箱即用 |
| 🎨 **表达** | 对话内可视化 + 审美约定（`docs/design-language.md`） | 回复不再只有「文档体」：该画图时直接在对话里出图 |

原生状态 —— 尤其是把 **DeepSeek 通过兼容接口接进 Codex** —— 通常是这样：没有原生 `web_search`，查资料只能靠记忆或手贴链接；回复偏「文档体」，能给表格绝不画图；海报、生图、表情包各玩各的；每次新会话都要重新交代一遍规矩。

这个包把这些一次补齐，**全程不绑任何付费 API**：搜索走免费源，海报靠本地 HTML 排版 + 无头浏览器截图，可视化用 Codex 内置的 `visualize`。

### 装前 vs 装后

| 场景 | 裸 Codex（DeepSeek 接入） | 装了这个包之后 |
| --- | --- | --- |
| 查资料 | 没有原生搜索，只能凭记忆 | `modsearch` / `browser-search` / `lit-search` / `tavily-search` 按任务自动分流，**免费免 key** |
| 讲清一件事 | 大段 Markdown 表格 | 对话里**直接展示**数据卡 / 示意图，不用另存文件 |
| 做海报 | 只能给一段文案 | `poster-design`：HTML 排版 + 本地生图 + 无头浏览器出 PNG，**零绘图 API** |
| 聊天表达 | 干巴巴的 emoji | `chat-stickers`：按情绪配一张本地表情包（**图可换成自己的**） |
| 每个新会话 | 重新交代规矩 | `AGENTS.md` 写死默认行为：先结论、少堆原文、能画图就画图 |

> **关于「GPT 味」**：这里的「味」指的不是某个模型权重，而是 GPT 系 Codex 让人觉得好用的那部分**工作习惯**——纪律、工具路由、审美、表达方式。DeepSeek 负责推理与写作，这个包负责把它的「外显」拉到一个水准。换成别的模型同样能用。

---

## 🖼️ 效果展示

> 所有截图 / 示例图都是本包作者用包内技能产出的作品，**不含任何个人信息、账号、用量或账单数据**。

### 1 · 对话内可视化（`visualize` 数据卡）

<p align="center">
  <img src="docs/images/showcase-visualize.png" width="760" alt="对话内可视化：能力水位 dashboard">
</p>

不用另存文件，也不用来回切窗口：Codex 回复末尾直接弹出一张**透壁纸玻璃**卡片——数字卡 + 条形图 + 结论徽章，一眼看完。规则写在 `AGENTS.md` 的「交付与可视化」一节：**≥3 个数据点 / ≥2 个选项对比 / ≥3 个步骤 / 有层级·时间线·结构 / 报告·复盘·盘点·调研 → 至少 1 张图。**

### 2 · 海报设计（2 张）

<p align="center">
  <img src="docs/images/poster-learning-curve.jpg" width="370" alt="海报：从 2.5 到 9.0 —— 技能是怎么长出来的">
  &nbsp;&nbsp;&nbsp;
  <img src="docs/images/poster-ai-workflow.jpg" width="430" alt="海报：三大 AI 协同工作流指南">
</p>

左：**《从 2.5 到 9.0》** · 数据复盘长图 —— 标题用宋体大字制造对比，折线 + 数字卡讲一条「学习方法论」曲线。
右：**《三大 AI 协同工作流指南》** · 信息图 —— 三列并排 + 判断流程图，把「什么时候用谁」讲清楚。
两张都由 `poster-design` 流水线产出：**字永远交给 HTML/CSS 排版，图交给本地生图 / 素材库，无头浏览器截图出终稿**，没有调用任何绘图 API。

### 3 · 生图（2 张）

<p align="center">
  <img src="docs/images/gen-night-city.jpg" width="420" alt="生图示例：夜色城市与回望的少女">
  &nbsp;&nbsp;&nbsp;
  <img src="docs/images/gen-cloud-terrace.jpg" width="420" alt="生图示例：云端露台与远方的城">
</p>

本地生图模型的出图效果：同一世界观的**角色 / 场景一致性**（同一色板、同一建筑语言、同一光的质感）。生图在 `poster-design` 里只负责「图」，标题文案一律用 HTML 叠字——中文小字交给模型几乎必错。

### 4 · 聊天表情包（4 张示例，可替换）

<p align="center">
  <img src="skills/chat-stickers/images/happy/002-cake.jpg" width="150" alt="开心">
  &nbsp;&nbsp;
  <img src="skills/chat-stickers/images/cheer/002-arms-up.jpg" width="150" alt="加油">
  &nbsp;&nbsp;
  <img src="skills/chat-stickers/images/love/003-heart.gif" width="150" alt="比心">
  &nbsp;&nbsp;
  <img src="skills/chat-stickers/images/goodnight/001-sleeping.gif" width="150" alt="晚安">
</p>

`chat-stickers` 按情绪配图：开心 `happy` · 加油 `cheer` · 比心 `love` · 晚安 `goodnight`。
**包里只带了 4 张示例**（每个情绪 1 张），只为演示目录结构——**请换成你自己喜欢的表情包**：把图片丢进 `skills/chat-stickers/images/<情绪>/` 即可，目录名就是情绪，不用改 skill。

---

## 🚀 快速开始

### 1）一键安装（推荐）

```powershell
# Windows · PowerShell 7 或 Windows PowerShell 5.1
git clone https://github.com/elonlam/codex-gpt-flavor.git
cd codex-gpt-flavor
pwsh -File .\install.ps1
# Windows PowerShell 5.1: powershell -ExecutionPolicy Bypass -File .\install.ps1
```

```bash
# macOS / Linux
git clone https://github.com/elonlam/codex-gpt-flavor.git
cd codex-gpt-flavor
bash ./install.sh
```

脚本只做两件事：

1. 把 `skills/` 和 `skills/third-party/` 下的 **16 个技能** 拷到 `~/.codex/skills/`（Windows 为 `%USERPROFILE%\.codex\skills\`）；
2. 把 `AGENTS.md` 放到 `~/.codex/AGENTS.md`。

**已有 `AGENTS.md` 不会被悄悄覆盖**：内容不同时模板会另存为 `AGENTS.gpt-flavor.md`，你手动合并想要的段落；确认要替换时加 `-Force`（或 `--force`），脚本会先把旧文件备份成 `AGENTS.md.bak-<时间>`。只想装技能、完全不碰准则：`-SkipAgents` / `--skip-agents`。

### 2）手动安装（三行）

```powershell
# Windows
New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills" | Out-Null
Copy-Item -Recurse -Force .\skills\* "$env:USERPROFILE\.codex\skills\"
Copy-Item .\AGENTS.md "$env:USERPROFILE\.codex\AGENTS.md"   # 已有就手动合并
```

```bash
# macOS / Linux
mkdir -p ~/.codex/skills && cp -R skills/* ~/.codex/skills/
cp AGENTS.md ~/.codex/AGENTS.md   # 已有就手动合并
```

装完**重启 Codex** 即可生效。

### 3）装完先做三件事（验收）

| # | 试着说 | 应该看到 |
| --- | --- | --- |
| 1 | 「帮我查一下 xxx 的最新进展」 | 自动走 `modsearch`（或 `browser-search` / `lit-search`），带来源链接 |
| 2 | 「对比一下 A 和 B 两个方案」 | 直接在对话里出一张对比可视化，而不是只有大段表格 |
| 3 | 「帮我做一张关于 xxx 的海报」 | 走 `poster-design`：先给你结构 / 版式，再出 PNG |

### 环境要求

| 组件 | 哪些技能需要 | 说明 |
| --- | --- | --- |
| **Codex** | 全部 | 需要支持 `AGENTS.md` 与 skills 目录的版本；**内置的 `visualize` 技能随 Codex 自带，不在本包内** |
| **Node.js ≥ 22.13**（或 Bun） | `modsearch`、`browser-search`、`playwright-cli`、`agent-reach` | `modsearch` 用 `npx` 拉取 CLI；`browser-search` 还需 `npm i -g playwright-core` 并调用**本机 Edge（目前仅 Windows）** |
| **Python ≥ 3.10** | `lit-search`、`tavily-search` | 只用标准库，**免安装依赖、免 key** |
| 无头浏览器（Edge / Chrome）或 Playwright | `poster-design` | `--headless=new --screenshot` 即可出图 |
| 本地生图（可选） | `poster-design` 的配图环节 | 本地 sd-cli / ComfyUI 等；没有也能出纯排版海报 |

---

## 📦 包里有什么

```text
codex-gpt-flavor/
├─ AGENTS.md                  # ⭐ 通用准则（放到 ~/.codex/AGENTS.md）
├─ install.ps1 / install.sh   # 一键安装（Windows / macOS·Linux）
├─ docs/
│  ├─ design-language.md      # 审美与可视化约定：透壁纸玻璃 CSS、版式菜单、图表小抄
│  └─ images/                 # 横幅、Logo、效果图
├─ skills/                    # 自研技能 9 个
│  ├─ modsearch/              #   免费联网搜索 + 读正文（无原生 web_search 时的主力）
│  ├─ browser-search/         #   本机 Edge 无头开百度（中文生活 / 资讯）
│  ├─ lit-search/             #   7 源并发学术检索 + DOI 核验
│  ├─ tavily-search/          #   Tavily keyless 应急搜索
│  ├─ visual-explainer/       #   对话内联示意图（Quick Look）
│  ├─ prompt-optimizer/       #   提示词 / 指令的自动优化与审计
│  ├─ paper-writing/          #   论文 / 报告端到端写作与排版
│  ├─ poster-design/          #   本地零 API 图文海报流水线
│  ├─ chat-stickers/          #   聊天表情包（4 张示例图，可替换）
│  └─ third-party/            # 社区精选 7 个（带原作者许可，见 CREDITS.md）
│     ├─ ui-taste/  apple-design/  frontend-design/
│     ├─ playwright-cli/  agent-reach/  archify-pr/  find-skills/
├─ CREDITS.md                 # 出处、许可、未随包清单
└─ LICENSE                    # MIT
```

**整包约 2 MB**（其中一半是效果图与 4 张示例表情包），纯文本技能只占几百 KB。

---

## 🧩 技能清单

### 自研 · 9 个（MIT）

| 技能 | 做什么 | 依赖 |
| --- | --- | --- |
| **`modsearch`** | 免费联网搜索 + 读网页正文，支持多引擎自动切换与结构化 JSON 证据。**没有原生 `web_search` 的模型的主力搜索** | Node ≥ 22.13 / Bun（`npx`） |
| **`browser-search`** | 用本机 Edge（headless + 持久 profile）直接开百度搜索并读结果，约 2 秒 / 次；中文生活、社区、资讯好用 | Node + `playwright-core` + Edge（Windows） |
| **`lit-search`** | 学术文献检索与核验：OpenAlex / Crossref / Europe PMC / PubMed / arXiv / DOAJ / CORE 七源并发，支持年份 / 引用排序、DOI 核验、CSV / JSON 导出 | Python ≥ 3.10（纯标准库） |
| **`tavily-search`** | Tavily 免账号 keyless 模式，search + 读正文，0.4–1 秒；IP 限流较紧，只当应急兜底 | Python ≥ 3.10（纯标准库） |
| **`visual-explainer`** | 主动在对话里生成紧凑的内联示意图（SVG / CSS 图解、结构图、对比矩阵、流程），最多配 1 张真实参考图 | 无（可选 Python 处理图片） |
| **`prompt-optimizer`** | 提示词 / 指令的自动优化与审计：只在请求明显含糊或用户显式要求时触发，保留原话、只给建议 | 无 |
| **`paper-writing`** | 论文 / 研究报告 / 文献综述端到端写作与排版：先 `lit-search` 查文献核 DOI，再生成规范的 `.docx` 并逐页渲染检查 | `lit-search` + 内置 `documents` 技能 |
| **`poster-design`** | 本地零 API 的图文海报流水线：字交给 HTML/CSS/SVG，图交给本地生图 / 素材库 / 抠图，无头浏览器截图出 PNG | 无头浏览器；生图可选 |
| **`chat-stickers`** | 在回复里按情绪配一张本地表情包，让回复更有温度；**示例图可整套换成自己的** | 无 |

### 社区精选 · 7 个（版权归原作者，出处已标注）

| 技能 | 做什么 | 作者 / 出处 | 许可 |
| --- | --- | --- | --- |
| **`ui-taste`** | 给 coding agent 装上「UI 品味」：反 UI-slop 的界面设计、实现、评审手册 | UIZZE · [uizze.com](https://uizze.com) | Apache-2.0 |
| **`apple-design`** | 按 Apple HIG 评审与构建 iOS / macOS / 跨端界面：可读性、排版、色彩、Liquid Glass、可访问性 | Peilin Wu | MIT |
| **`frontend-design`** | 有辨识度的前端视觉设计指导：审美方向、字体、避免模板感 | Anthropic（Claude Skills） | Apache-2.0 |
| **`playwright-cli`** | 浏览器自动化：页面交互、测试、录像、抓包与取证 | Microsoft Playwright · [playwright.dev](https://playwright.dev) | Apache-2.0 |
| **`agent-reach`** | 让 agent 触达小红书 / B 站 / X / Reddit / YouTube 等社区内容 | Panniantong · [Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 见原仓库 |
| **`archify-pr`** | 把 git 分支 / diff / PR 讲成可视化架构、流程、时序图（需另行安装 archify 核心技能） | tt-a1i · [archify.si](https://archify.si) | Apache-2.0 |
| **`find-skills`** | 帮你发现、筛选并安装新的 agent 技能 | skills.sh（Vercel Labs）· [skills.sh](https://skills.sh) | 见原站 |

> 完整出处、随附的许可文件与**未随包技能清单**见 [`CREDITS.md`](CREDITS.md)。第三方技能按原样随包分发，仅做了少量路径通用化。

---

## 🎛️ 把可视化的倾向调高

这个包最明显的体感来自一条默认规则：**能画图就先画图**。它写在 `AGENTS.md` → `## 交付与可视化` 里，你可以按自己的口味拧旋钮：

| 想更「爱画图」 | 想更「克制」 |
| --- | --- |
| 把触发线的数字调小：例如「≥2 个数据点」就画 | 把「才不画」的范围放宽：纯解释、纯建议也只给文字 |
| 把「拿不准就画一张轻量的」保留为默认 | 删掉这句，只在明确命中触发线时画 |
| 把「报告 / 复盘 / 盘点 / 方案 / 调研 → 至少 1 张图」改成「至少 2 张（数据图 + 结论图）」 | 改成「篇幅 ≥ 500 字才配图」 |

另外两条关键约定：

- **展示位置优先「对话里直接展示」**：数据卡用 Codex 内置 `visualize` 的 inline fragment（HTML 写到 `~/.codex/visualizations/<日期>/<thread-id>/<title>.html`，回复末尾单行引用）；示意图用 `visual-explainer` 的内联片段。只有明确要「文件 / 发给别人 / 长期成品」时才另存项目目录。
- **审美约定集中在 [`docs/design-language.md`](docs/design-language.md)**：透壁纸玻璃的 CSS、版式菜单（Brief Board / Rank Ledger / Compare Matrix / Flow·Timeline / Quick Look）、视觉温度、图表小抄与反例。

> 本机生效的是 `~/.codex/AGENTS.md`，仓库里的 `AGENTS.md` 只是模板：改它之前先想清楚是改「你自己的」，还是改「要发给别人的」。

---

## 🔒 隐私与边界

- **不含任何个人信息**：没有账号、密钥、本机路径、用户名、对话记录、用量统计、token 消耗或账单金额；截图均为示例作品，与真实私人对话无关。
- **不带人格 / 人设**：本包只包含工作习惯、技能与审美约定，不改写任何人的助手性格设定——人格是很私人的东西，请留给你自己定制。
- **表情包只是示例**：4 张图仅用于演示目录结构，请换成你有权使用且自己喜欢的图。
- **不随包的内容**：自研 App（桌面端 / 客户端类项目）不算插件，不发；红队 / 越狱 / 吃灰类技能不发；体积过大的第三方技能不发（清单见 `CREDITS.md`）。

---

## 🌐 其他端 / 其他模型

- **本包只为 Codex 写**：`AGENTS.md` 的约定、`~/.codex/skills/` 的目录结构、以及 Codex 内置 `visualize` 的 inline 引用语法都是 Codex 专属。Claude Code、Cursor、其他 CLI 的玩家请自行把 skills 放进各自的 skills 目录，并把准则并入自己的 rules —— 欢迎 fork 后适配。
- **模型无关**：DeepSeek、GPT、Claude、其他开源模型都能装。其中「搜索分流」对**没有原生 `web_search`** 的模型体感最强；其余技能（可视化、海报、文献、表情包…）对所有模型一视同仁。
- **平台**：安装脚本 Windows / macOS / Linux 通用；`browser-search` 目前调用 Windows 的 Edge 路径，其他系统请改脚本顶部的浏览器路径或直接用 `modsearch`。

---

## 🙏 致谢

- 7 位第三方技能作者与社区：UIZZE、Peilin Wu、Anthropic、tt-a1i、Microsoft Playwright、Panniantong、skills.sh —— 是你们把好东西留在了开源里。
- 以及所有愿意把自己摸索出来的工作习惯写下来分享的人。

如果这个包帮到了你，欢迎 Star ⭐ / Fork / 提 Issue 补充你常用的技能与准则。有署名或许可遗漏的地方，也请直接告诉我们。

## 📄 License

[![License: MIT](https://img.shields.io/badge/License-MIT-3B82F6.svg)](LICENSE)

本仓库**自研内容**（`AGENTS.md`、`docs/`、`skills/` 下 9 个自研技能、安装脚本）以 **MIT © 2026 elonlam** 开源。
`skills/third-party/` 下的 7 个技能版权归原作者，遵循各自原许可（随目录附带许可文件）。
