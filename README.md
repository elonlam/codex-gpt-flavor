<div align="center">
  <img src="docs/images/banner-v3.jpg" alt="DeepSeek × Codex · GPT-Flavor — 让 DeepSeek 接入的 Codex，也有一身 GPT 味" width="100%">
</div>

<h1 align="center">DeepSeek × Codex · GPT-Flavor</h1>
<p align="center"><b>给 DeepSeek 接入的 Codex，一副「GPT 味」的底子。</b><br>
优化准则 · 技能路由 · 对话内可视化 · 海报 / 生图 / 动画 / 表情包</p>

<p align="center">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-3B82F6?style=flat-square">
  <img alt="for Codex" src="https://img.shields.io/badge/for-Codex-111827?style=flat-square">
  <img alt="built for DeepSeek in Codex" src="https://img.shields.io/badge/built%20for-DeepSeek%20in%20Codex-22D3EE?style=flat-square">
  <img alt="skills" src="https://img.shields.io/badge/skills-17%20(10%20original%20%2B%207%20curated)-F59E0B?style=flat-square">
  <img alt="visual first" src="https://img.shields.io/badge/visual--first-inline%20in%20chat-A78BFA?style=flat-square">
  <img alt="size" src="https://img.shields.io/badge/size-~2.5%20MB-6B7280?style=flat-square">
</p>

<p align="center">
  <a href="#-这是什么">这是什么</a> ·
  <a href="#-效果展示">效果展示</a> ·
  <a href="#-快速开始">快速开始</a> ·
  <a href="#-包里有什么">包里有什么</a> ·
  <a href="#-技能清单">技能清单</a> ·
  <a href="#-创作扩展按需自装不随包">创作扩展</a> ·
  <a href="#-把可视化的倾向调高">调高可视化倾向</a> ·
  <a href="#-隐私与边界">隐私与边界</a> ·
  <a href="#-license">License</a>
</p>

---

## 💡 这是什么

把「一个好用的 Codex」拆成三层，打成一个约 2.5 MB 的轻量包：

| 层 | 内容 | 默认给你什么 |
| --- | --- | --- |
| 🧭 **准&nbsp;则** | 约 9 KB 通用 `AGENTS.md` | 先结论、省 token、搜索分流、**能画图就画图**，不用每轮重新交代 |
| 🧩 **技&nbsp;能** | 17 个：**10 个自研 + 7 个社区精选**（均注明出处与许可） | 搜索、文献、可视化、海报、生图、表情包、选项弹窗、UI 审美……开箱即用 |
| 🎨 **表&nbsp;达** | 对话内可视化约定 + `docs/design-language.md` | 回复不再只有「文档体」：该画图时，**直接在对话里出图** |

尤其是把 **DeepSeek 通过兼容接口接进 Codex**：没有原生 `web_search`，查资料只能凭记忆或手贴链接；回复偏文档体，能给表格绝不画图；海报、生图、表情包各玩各的；每次新会话都要重新交代规矩。这个包把缺口一次补齐——**全程不绑付费 API**：搜索走免费源，海报靠本地 HTML 排版 + 无头浏览器截图，可视化用 Codex 内置的 `visualize`。

### 装前 vs 装后

| 场景 | 裸装 Codex（DeepSeek 接入） | 装上 GPT-Flavor 之后 |
| --- | --- | --- |
| 🔍 **查资料** | 没有原生搜索，只能凭记忆 | `modsearch` / `browser-search` / `lit-search` / `tavily-search` 自动分流，**免费免 key** |
| 📊 **讲清楚** | 大段 Markdown 表格 | 对话里**直接展示**数据卡 / 示意图，不用另存文件 |
| 🖼️ **做海报** | 只能给一段文案 | `poster-design`：HTML 排版 + 本地生图 + 无头浏览器出 PNG，**零绘图 API** |
| 💬 **聊天** | 干巴巴的 emoji | `chat-stickers`：按情绪配一张本地表情包（**图可换成自己的**） |
| 🤔 **拿不准时** | 只能把选择全推回给你，或者自己瞎猜 | `choice-popup`：2–3 个选项的桌面毛玻璃小弹窗，推荐项默认、25 秒不点自动走推荐 |
| 🔄 **新会话** | 重新交代规矩 | `AGENTS.md` 写死默认行为：先结论、少堆原文、能画图就画图 |

> **关于「GPT 味」**：不是某个模型权重，而是 GPT 系 Codex 让人觉得好用的那部分**工作习惯**——纪律、工具路由、审美、表达方式。DeepSeek 负责推理与写作，这个包负责把它的「外显」拉到同一个水准。换成别的模型同样能用。

---

## 🖼️ 效果展示

> 全部由包内技能产出，**不含任何个人信息、账号、用量或账单数据**。

### 1 · 对话内可视化（`visualize` 数据卡）

<p align="center">
  <img src="docs/images/showcase-visualize.png" width="800" alt="对话内可视化：能力水位 dashboard">
</p>

不用另存文件，也不用来回切窗口：回复末尾直接弹出一张**透壁纸玻璃**卡片——数字卡 + 条形图 + 结论徽章，一眼看完。

| 什么时候画 | 画成什么 |
| --- | --- |
| ≥3 个数据点 / ≥2 个选项对比 / ≥3 个步骤 / 有层级·时间线·结构 / 报告·复盘·盘点·调研 | `visualize` 数据卡：数字卡 + 图表 + 结论徽章 |
| 概念 / 原理 / 流程 / 排障 / 界面结构 | `visual-explainer`：一张简洁示意图（最多 1 张真实参考图） |
| 纯闲聊 / 单个事实 / 纯代码与长日志 | 不画，直接用清晰 Markdown |

### 2 · 海报设计（2 张）

<p align="center">
  <img src="docs/images/poster-learning-curve.jpg" width="370" alt="海报：从 2.5 到 9.0 —— 技能是怎么长出来的">
  &nbsp;&nbsp;&nbsp;
  <img src="docs/images/poster-ai-workflow.jpg" width="430" alt="海报：三大 AI 协同工作流指南">
</p>

左：**《从 2.5 到 9.0》** · 数据复盘长图——宋体大字制造对比，折线 + 数字卡讲一条「学习方法论」曲线。
右：**《三大 AI 协同工作流指南》** · 信息图——三列并排 + 判断流程图，把「什么时候用谁」讲清楚。
两张都出自 `poster-design` 流水线：**字交给 HTML/CSS 排版，图交给本地生图 / 素材库，无头浏览器截图出终稿**，没有调用任何绘图 API。

### 3 · 生图（2 张）＋ 仿原版进度的点阵加载

<p align="center">
  <img src="docs/images/gen-night-city.jpg" width="420" alt="生图示例：夜色城市与回望的少女">
  &nbsp;&nbsp;&nbsp;
  <img src="docs/images/gen-cloud-terrace.jpg" width="420" alt="生图示例：云端露台与远方的城">
</p>

同一世界观的**角色 / 场景一致性**：同一色板、同一建筑语言、同一光的质感。生图只负责「图」，标题文案一律用 HTML 叠字——中文正文小字交给模型几乎必错。

#### ⏳ 等图的 80–90 秒：一个仿原版进度的点阵 loading

<p align="center">
  <img src="docs/images/showcase-dotmatrix-loading.jpg" width="460" alt="自研点阵加载动画：本地生图 62% · 采样去噪">
</p>

本地生一张要 80–90 秒，干等太亏。生图那会儿，对话里内嵌的是我们自己做的**透明点阵加载动画**（[`docs/dot-matrix-loader.html`](docs/dot-matrix-loader.html)，Canvas 2D，仿原版 GPT 生图进度那种「点阵呼吸」）：

- **进度波前 + 阶段文案**——按实测耗时同步 `载入模型 → 编码提示词 → 采样去噪 → 解码大图`；90.5 s 那张的实测节奏是 **8.5% / 13% / 96% / 100%**（载入 ≈ 7.7 s → 编码 ≈ 4.1 s → 采样 ≈ 75 s → 解码 ≈ 3.6 s）
- **出图即收束**——100% 淡出切成品图；`data-duration="90500"` + `data-ease="linear"` 对齐真实耗时，也可以 `window.DmLoader.setProgress(0~1)` / `finish()` / `replay()` 手动控制
- **很轻**——约 400 个点（≤56 列 × 11 行）、30 fps 上限、每帧 12 次批量 fill、无阴影 / 滤镜；页面隐藏或滚出视口自动暂停；`prefers-reduced-motion` 给 100% 静态帧；颜色跟随 `var(--foreground)`，明暗主题自动适配
- **用法**——整段贴到可视化 fragment 最前面；用云端 API 几秒出图的话，把 `data-duration` 调短或直接不用它

#### 🧪 我们的参考路线（RTX 3080 10 GB 实测）

不接云端绘图 API，全部本地跑；**一张图一个进程，跑完即退，显存立刻释放**。

- **通用 / 中文大字 / 海报 → Qwen-Image 2.1**：Q4_K_M GGUF（`qwen-image-2.1-UC-Q4_K_M.gguf`）+ Qwen3-VL-8B int8 文本编码器 + bf16 VAE，`sd-cli`（stable-diffusion.cpp）单进程推理，不启动 ComfyUI
- **二次元 / 指定角色 → Illustrious SDXL · WAI Illustrious v170**：+ 角色 LoRA 池（ComfyUI `models/loras`），同样是 `sd-cli` 单进程；中文角色名通过 `anime-loras.json` 映射到 LoRA 文件 / 权重 / 触发词
- **改图 / 图生图 → Qwen-Image 2.1 走 ComfyUI**：`127.0.0.1:8192`，脚本按需拉起、出图后在 `finally` 里自动停，失败也不留进程；也支持 SDXL img2img（`--strength`）
- **离线备用 → MOSS-Image SFT 4-bit 蒸馏版**：效果一般，只在其它后端不可用时兜底

| 路线 | 模型 / 引擎 | 默认参数 | 实测耗时（RTX 3080 10 GB） |
| --- | --- | --- | --- |
| 通用文生图（默认） | Qwen-Image 2.1 Q4_K_M GGUF · sd-cli | 1024×1024 · 25 步 · CFG 1.0 | **86–88 s**（含加载）；512×512 · 20 步 ≈ **48 s** |
| 二次元 / 指定角色 | WAI Illustrious v170（SDXL）+ 角色 LoRA · sd-cli | 832×1216 · 28 步 · CFG 5 · euler_a | **82 s**（25 步，LoRA 0.8）；**90.5 s**（28 步，LoRA 0.8） |
| 改图 | Qwen-Image 2.1 · ComfyUI | 1024 级 | **92 s** / 张 |
| 文生图（ComfyUI 引擎） | Qwen-Image 2.1 · ComfyUI | 1024（冷启动） | **78 s**；512 ≈ **41 s** |
| 离线备用 | MOSS-Image SFT 4-bit | 512×512 · 8 步 | **26 s** |

**显存与资源占用（实测）**

| 引擎 | 显存策略 | 占用 / 回落 |
| --- | --- | --- |
| `sd-cli` 单进程（Qwen / Illustrious） | `--offload-to-cpu --mmap --max-vram 4.0 -t 4`（anime 用 `--max-vram 3`）；Qwen 的文本编码器放 CPU、扩散模型与 VAE 放显卡 | 进程结束即释放，回落到空闲水位（约 **1.5 GB**） |
| ComfyUI（改图 / 备用引擎） | 按需拉起，出图后自动停；批量连出时加 `--keep-server` 保热，最后一张停 | 加载峰值 **8.7 GB** → 停后回落 **~1.5 GB** |

> 一句话：10 GB 的老卡靠 **CPU offload + mmap + 4-bit 量化**，用时间换显存——80–90 秒一张，完全够「想到就画一张」。

**两个踩过的坑**：① **LoRA 先验兼容性**——只有 Illustrious / SDXL 的 LoRA 能喂给 SDXL 底模（上下文维度 2048），SD1.5 / Flux 的 LoRA 会被直接拒绝，省得白等 90 秒出一张废图；② **中文小字别交给模型**——Qwen-Image 的中文大字已经不错，但正文级小字仍交给 HTML 叠字最稳。

> 📎 这套 `local-imagegen` 技能（约 30 KB Python + 两个 JSON）是**本机自用件，不在本包内**：它强绑定本机的 `sd-cli.exe`、ComfyUI 与几十 GB 权重。下面把选型和显存建议写出来，你可以照这条路线搭，也可以直接接自己的 API。

#### 🔌 想换成你自己的？两条路

**A. 云端 API —— 不用显卡，通常几秒到十几秒一张**

- 在提示词或 `AGENTS.md` 里写清生图 / 改图走哪家：OpenAI `gpt-image`、Google Gemini / Imagen、通义千问-Image、豆包 Seedream、腾讯混元……key 放进环境变量（如 `OPENAI_API_KEY`、`DASHSCOPE_API_KEY`），让 Codex 直接发 HTTP 请求；用 Codex 内置 `imagegen` 也可以直接出图
- 仍然守「**字用 HTML、图给模型**」：API 出底图 → `poster-design` 叠字排版 → 点阵 loading 按实际耗时同步或调短
- 适合：无独显 / 轻薄本 / 要反复改稿 / 要 2K 或用模型写英文小字

**B. 本地模型 —— 免费、离线、无 key，按显存对号入座**
（经验值，具体以模型官方说明与实测为准）

| 显存 | 能跑什么 | 建议 / 体感 |
| --- | --- | --- |
| 无独显 / 核显 | 不建议本地 | 走云端 API 或 Codex 内置生图 |
| 6–8 GB | SD 1.5（512×768）最稳；SDXL / Illustrious 需 offload + 降分辨率 | 二次元 832×1216 一张数分钟级；优先 GGUF / 量化版并调小 `--max-vram` |
| **10 GB（RTX 3080 · 我们的配置）** | Illustrious SDXL 全流程 + LoRA；Qwen-Image 2.1 Q4 GGUF（offload + mmap） | 实测二次元 82–90 s、Qwen 1024 约 86–88 s；能画、够用 |
| 12–16 GB | Qwen-Image 2.1 Q4/Q5、Flux.1 系 GGUF、SDXL 高步数 / 高分辨率 | 可少开 offload，同尺寸更快更稳；1280 级更从容 |
| 20–24 GB 及以上 | Qwen-Image 2.1、Flux.1 系可开更高精度 / 更少 offload | 体验最舒服，可上 2K、批量出图 |

- **模型怎么选**：通用 / 中文海报 → Qwen-Image 2.1；二次元 / 指定角色 → Illustrious SDXL + 角色 LoRA；轻量尝鲜 → SD 1.5；离线兜底 → MOSS-Image 4-bit
- **显存先紧着文本编码器**：Qwen-Image 2.1 的文本编码器是 Qwen3-VL-8B，和主模型一样吃显存——不够就放 CPU（`--backend diffusion=cuda0,te=cpu,vae=cuda0`）、加 `--offload-to-cpu --mmap`，再不够换更小的 GGUF（Q4 → Q3）
- **两个最直接的提速旋钮**：步数（25 → 20）与长边分辨率（1024 → 832）——先低步数 / 小图试构图，满意了再出终稿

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
**包里只带 4 张示例**（每个情绪 1 张）演示目录结构——**请换成你自己喜欢的表情包**：把图片丢进 `skills/chat-stickers/images/<情绪>/` 即可，目录名就是情绪，不用改 skill。

### 5 · 吉祥物彩蛋：鲸鱼娘 &amp; 龙娘（社区二创 · 非商用）

<p align="center">
  <img src="docs/images/mascots/whale-girl-chibi-yunyue.webp" width="150" alt="DeepSeek 鲸鱼娘 Q 版 · YunYueSama">
  &nbsp;&nbsp;
  <img src="docs/images/mascots/whale-girl-chibi-think.webp" width="128" alt="DeepSeek 鲸鱼娘 Q 版歪头思考 · luckui">
  &nbsp;&nbsp;
  <img src="docs/images/mascots/whale-girl-chibi-newyear.webp" width="190" alt="DeepSeek 鲸鱼娘 Q 版贺岁提灯 · CrossPet">
</p>
<p align="center"><sub>🐋 <b>DeepSeek 鲸鱼娘</b>　桌宠正面 @YunYueSama · 歪头思考 @luckui · 贺岁提灯 CrossPet（设定 ZipZipPipe）</sub></p>

<p align="center">
  <img src="docs/images/mascots/dragon-girl-chibi-painter.webp" width="170" alt="GPT 龙娘 Q 版小画家 · CrossPet">
  &nbsp;&nbsp;&nbsp;
  <img src="docs/images/mascots/dragon-girl-chibi-avatar.webp" width="120" alt="GPT 龙娘 Q 版趴趴头像 · CrossPet">
</p>
<p align="center"><sub>🐉 <b>GPT 龙娘</b>　Q 版小画家 · 趴趴头像　CrossPet（设定 ZipZipPipe「御姐白龙」）</sub></p>

上面那条横幅用的是官方 App 图标；这里换一套**拟人化 Q 版**当彩蛋：鲸鱼娘（DeepSeek）与龙娘（GPT）。都是社区作者的同人二创，**仅作非商用展示**，按 **CC BY-NC-SA 4.0**（署名 · 非商用 · 相同方式共享）使用，版权归原作者，不属于 MIT 自研内容——出处与许可见 [`CREDITS.md`](CREDITS.md)。你可以在自己的 `AGENTS.md` / 可视化里把它们当吉祥物或表情包素材，商用请替换成自己的图。

### 6 · 选项弹窗（`choice-popup` · 拿不准就点一下）

<p align="center">
  <img src="docs/images/showcase-choice-popup.png" width="520" alt="choice-popup 毛玻璃选项弹窗：2–3 个选项，推荐项高亮，倒计时自动继续">
</p>

不是只有 Plan 模式才有选项卡：任何模式都能弹这个桌面毛玻璃小卡片（Windows）。2–3 个选项、推荐项高亮并标「推荐」，25 秒不点自动按推荐继续，Esc 跳过；结果以 JSON 回传，点完就按你的选择继续。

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

脚本只做两件事：① 把 `skills/` 与 `skills/third-party/` 下的 **17 个技能**拷到 `~/.codex/skills/`（Windows 为 `%USERPROFILE%\.codex\skills\`）；② 把 `AGENTS.md` 放到 `~/.codex/AGENTS.md`。

**已有 `AGENTS.md` 不会被悄悄覆盖**：内容不同时模板另存为 `AGENTS.gpt-flavor.md`，你手动合并想要的段落；确认替换时加 `-Force`（或 `--force`），脚本先把旧文件备份成 `AGENTS.md.bak-<时间>`。只想装技能用 `-SkipAgents` / `--skip-agents`。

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

### 3）装完先做三件事（验收）

| # | 试着说 | 应该看到 |
| --- | --- | --- |
| 1 | 「帮我查一下 xxx 的最新进展」 | 自动走 `modsearch`（或 `browser-search` / `lit-search`），带来源链接 |
| 2 | 「对比一下 A 和 B 两个方案」 | 直接在对话里出一张对比可视化，而不是只有大段表格 |
| 3 | 「帮我做一张关于 xxx 的海报」 | 走 `poster-design`：先给你结构 / 版式，再出 PNG |

> 装完**重启 Codex** 生效。

### 环境要求

| 组件 | 哪些技能需要 | 说明 |
| --- | --- | --- |
| **Codex** | 全部 | 需要支持 `AGENTS.md` 与 skills 目录的版本；**内置 `visualize` 随 Codex 自带，不在本包内** |
| **Node.js ≥ 22.13**（或 Bun） | `modsearch`、`browser-search`、`playwright-cli`、`agent-reach` | `modsearch` 用 `npx` 拉取 CLI；`browser-search` 还需 `npm i -g playwright-core` 并调用**本机 Edge（目前仅 Windows）** |
| **Python ≥ 3.10** | `lit-search`、`tavily-search` | 只用标准库，**免安装依赖、免 key** |
| 无头浏览器（Edge / Chrome）或 Playwright | `poster-design` | `--headless=new --screenshot` 即可出图 |
| 本地生图（可选） | `poster-design` 的配图环节 | 本地 sd-cli / ComfyUI，或自配云端 API（见「生图」一节）；没有也能出纯排版海报 |

---

## 📦 包里有什么

```text
codex-gpt-flavor/
├─ AGENTS.md                  # ⭐ 通用准则（放到 ~/.codex/AGENTS.md）
├─ install.ps1 / install.sh   # 一键安装（Windows / macOS·Linux）
├─ docs/
│  ├─ design-language.md      # 审美与可视化约定：透壁纸玻璃 CSS、版式菜单、图表小抄
│  ├─ dot-matrix-loader.html  # 仿原版生图进度的点阵加载 fragment（自包含，可直接贴）
│  ├─ toolbox.md              # 可选创作工具箱：8 个第三方工具的去向 / 安装 / 实测（不随包）
│  └─ images/                 # 横幅、Logo、官方 App 图标、吉祥物二创、效果图
│  └─ mascots/             # 鲸鱼娘 / 龙娘 Q 版二创（CC BY-NC-SA 4.0，非商用）
├─ skills/                    # 自研技能 10 个
│  ├─ modsearch/              #   免费联网搜索 + 读正文（无原生 web_search 时的主力）
│  ├─ browser-search/         #   本机 Edge 无头开百度（中文生活 / 资讯）
│  ├─ lit-search/             #   7 源并发学术检索 + DOI 核验
│  ├─ tavily-search/          #   Tavily keyless 应急搜索
│  ├─ visual-explainer/       #   对话内联示意图（Quick Look）
│  ├─ prompt-optimizer/       #   提示词 / 指令的自动优化与审计
│  ├─ paper-writing/          #   论文 / 报告端到端写作与排版
│  ├─ poster-design/          #   本地零 API 图文海报流水线
│  ├─ chat-stickers/          #   聊天表情包（4 张示例图，可替换）
│  ├─ choice-popup/           #   桌面毛玻璃选项弹窗（2–3 项，超时自动推荐，Windows）
│  └─ third-party/            # 社区精选 7 个（带原作者许可，见 CREDITS.md）
│     ├─ ui-taste/  apple-design/  frontend-design/
│     ├─ playwright-cli/  agent-reach/  archify-pr/  find-skills/
├─ CREDITS.md                 # 出处、许可、未随包清单
└─ LICENSE                    # MIT
```

**整包约 2.5 MB**（大头是效果图、吉祥物二创与 4 张示例表情包），纯文本技能只占几百 KB。

---

## 🧩 技能清单

<p align="center">
  <img src="docs/images/skill-map.jpg" width="100%" alt="技能地图：查资料 / 写与梳理 / 做视觉 / 界面与工程">
</p>

> 不用背名字：直接说人话，`AGENTS.md` 会按任务把请求路由到对应技能。

### 自研 · 10 个（MIT）

| 技能 | 做什么 | 依赖 |
| --- | --- | --- |
| **`modsearch`** | 免费联网搜索 + 读网页正文，多引擎自动切换与结构化 JSON 证据。**没有原生 `web_search` 的模型的主力搜索** | Node ≥ 22.13 / Bun（`npx`） |
| **`browser-search`** | 用本机 Edge（headless + 持久 profile）直接开百度搜索并读结果，约 2 秒 / 次；中文生活、社区、资讯好用 | Node + `playwright-core` + Edge（Windows） |
| **`lit-search`** | 学术检索与核验：OpenAlex / Crossref / Europe PMC / PubMed / arXiv / DOAJ / CORE 七源并发，年份 / 引用排序、DOI 核验、CSV / JSON 导出 | Python ≥ 3.10（纯标准库） |
| **`tavily-search`** | Tavily 免账号 keyless 模式，search + 读正文，0.4–1 秒；IP 限流较紧，只当应急兜底 | Python ≥ 3.10（纯标准库） |
| **`visual-explainer`** | 在对话里生成紧凑的内联示意图（SVG / CSS 图解、结构图、对比矩阵、流程），最多配 1 张真实参考图 | 无（可选 Python 处理图片） |
| **`prompt-optimizer`** | 提示词 / 指令的自动优化与审计：只在请求明显含糊或用户显式要求时触发，保留原话、只给建议 | 无 |
| **`paper-writing`** | 论文 / 研究报告 / 文献综述端到端写作与排版：先 `lit-search` 查文献核 DOI，再生成规范 `.docx` 并逐页渲染检查 | `lit-search` + 内置 `documents` 技能 |
| **`poster-design`** | 本地零 API 的图文海报流水线：字交给 HTML/CSS/SVG，图交给本地生图 / 素材库 / 抠图，无头浏览器截图出 PNG | 无头浏览器；生图可选 |
| **`chat-stickers`** | 在回复里按情绪配一张本地表情包，让回复更有温度；**示例图可整套换成自己的** | 无 |
| **`choice-popup`** | 有 2–3 个方向拿不准时弹桌面毛玻璃小卡片让用户点一下：推荐项高亮并标默认、25 秒超时自动按推荐继续、Esc 跳过，结果 JSON 回传。**任何模式都可用**，不限 Plan 模式 | Windows PowerShell 5.1 / 7（WinForms 分层窗口自绘，无额外依赖；其他系统退回 Markdown 选项） |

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

> 完整出处、随附许可文件与**未随包技能清单**见 [`CREDITS.md`](CREDITS.md)。第三方技能按原样随包分发，仅做了少量路径通用化。

---

## 🧰 创作扩展（按需自装，不随包）

除了「查、写、看」，这套底子还能接上创作类工具：宣传片、手绘故事动画、3D 模型、像素特效、音效、文档转换、性能体检。它们体量从几 MB 到近 1 GB，为了保持本包轻量**不随仓库分发**，只给去向、一行安装和实测数据；`AGENTS.md` 里已留「创作类扩展（自选）」触发索引，装好就生效。

| 工具 | 做什么 | 一行安装 | 许可 · 体量 |
| --- | --- | --- | --- |
| [**huashu-motion**](https://github.com/alchaincyf/huashu-motion) | 代码写的动效 / 宣传片：动效标题、数据图表动画、字幕条、竖屏短片 | `npm i -g huashu-motion` → `om doctor` | MIT · 包约 22 MB |
| [**story-to-handdrawn-video**](https://github.com/gnipbao/story-to-handdrawn-video) | 中文故事 / 几张图 → 手绘彩铅日记、绘本翻页动画（327 个风格资产） | `git clone` 后 `npm install` | MIT · 含依赖约 890 MB |
| [**geomeshy**](https://github.com/LucasLuchetta/GeoMeshy) | 程序化 3D 建模（美术向）：宝箱、机甲、飞船、角色、场景 → GLB / OBJ / STL + 渲染图 | `cargo install --locked --git https://github.com/LucasLuchetta/GeoMeshy geomeshy-cli --bin geomeshy` | MIT · CLI 约 14 MB，纯 CPU |
| [**sculta**](https://github.com/wrong-nebula/sculta) | 代码化 CAD / 3D 打印：支架、齿轮、外壳，STL / STEP / 3MF + 三视图 | 见原仓库 Releases | MIT · 约 1.2 MB，毫秒级 |
| [**pixelfx**](https://github.com/patch-gg/pixelfx) | 244 个纯代码像素特效：火焰、爆炸、闪电、连招 → 帧表 / GIF / MP4 | `npm i github:patch-gg/pixelfx` | MIT · 免 `npm install` |
| [**earshot**](https://github.com/Leonxlnx/earshot) | 离线音效：922 个配方（界面音、转场、拟音、氛围、游戏音），文字点单出 WAV 等 | `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` | MIT · 纯 CPU，环境约 350 MB |
| [**weavon**](https://github.com/weavon/weavon) | 单文件 Pandoc 平替：md / txt / html → docx / PDF / html，免 TeX | `cargo install --locked weavon-cli` 或下 Release exe | MIT / Apache-2.0 · 单 exe 约 11–16 MB |
| [**fast-anything**](https://github.com/EL4CTEO/fast-anything) | 性能体检 + 有证据的提速：`fast scan` 找瓶颈，`fast optimize` 在副本里试改出 diff | `npm i -g @el4cteo/fast-anything` | Apache-2.0 · 需 Node ≥ 24.14 |

> 逐项说明、实测耗时与体量见 [`docs/toolbox.md`](docs/toolbox.md)。**微调提醒**：`story-to-handdrawn-video` 不负责画图，母图交给 `local-imagegen`；`earshot` 只做音效，不做人声 / 旋律；`weavon` 是转换器，排版审美仍靠你自己。

---

## 🎛️ 把可视化的倾向调高

这个包最明显的体感来自一条默认规则：**能画图就先画图**。它写在 `AGENTS.md` → `## 交付与可视化` 里，可以按口味拧旋钮：

| 档位 | 触发线 | 适合 |
| --- | --- | --- |
| **克制** | 只在大报告或明确要求时画；把「才不画」的范围放宽 | 喜欢纯文字、极简回复 |
| **默认** | ≥3 个数据点 / ≥2 个选项对比 / ≥3 个步骤 / 有结构 / 报告·调研 → 至少 1 张图；拿不准就画一张轻量的 | 大多数日常与工作场景 |
| **高表达** | ≥2 个数据点就画；重要交付 2 张（数据图 + 结论图） | 视觉 / 文档 / 演示优先 |

三条关键约定：

- **只在对话里直接展示**：数据卡用 Codex 内置 `visualize` 的 inline fragment（HTML 写到 `~/.codex/visualizations/<日期>/<thread-id>/<title>.html`，回复末尾单行引用）；示意图用 `visual-explainer` 的内联片段。只有明确要「文件 / 发给别人 / 长期成品」时才另存到项目目录并用文件卡片交付。
- **图文分工 · 不两边铺长文**：细节只放一边——默认**图详文略**（要点交给卡片，正文只留 1–2 句结论，不复述图里的数字 / 条目 / 步骤）；确需正文讲背景或推理时改**文详图略**（图只做一眼结论的轻量卡）。固定结构：一句结论 → 可视化引用 → 至多 2–3 条图里没有的补充。
- **审美集中管理**：[`docs/design-language.md`](docs/design-language.md) 收录透壁纸玻璃 CSS、版式菜单（Brief Board / Rank Ledger / Compare Matrix / Flow·Timeline / Quick Look）、视觉温度、图表小抄与反例。

> 本机生效的是 `~/.codex/AGENTS.md`，仓库里的 `AGENTS.md` 只是模板：改它之前先想清楚是改「你自己的」，还是改「要发给别人的」。

---

## 🔒 隐私与边界

- **不含任何个人信息**：没有账号、密钥、本机路径、用户名、对话记录、用量统计、token 消耗或账单金额；截图均为示例作品。
- **不带人格 / 人设**：只包含工作习惯、技能与审美约定，不改写任何人的助手性格——人格很私人，请留给你自己定制。
- **表情包只是示例**：4 张图仅用于演示目录结构，请换成你有权使用且自己喜欢的图。
- **吉祥物是社区二创**：`docs/images/mascots/` 的鲸鱼娘 / 龙娘 Q 版按 CC BY-NC-SA 4.0 署名、非商用、同协议展示；不想带或要商用，删掉该目录并换成自己的图即可。
- **不随包的内容**：自研 App（桌面端 / 客户端项目）不算插件，不发；红队 / 越狱 / 吃灰类技能不发；体积过大的第三方技能不发（清单见 `CREDITS.md`；新装的创作工具只在 `docs/toolbox.md` 列去向与安装，不拷文件）。

---

## 🌐 其他端 / 其他模型

- **本包只为 Codex 写**：`AGENTS.md` 约定、`~/.codex/skills/` 目录结构、内置 `visualize` 的 inline 引用语法都是 Codex 专属。Claude Code、Cursor 或其他 CLI 的玩家请自行把 skills 放进各自目录，并把准则并入自己的 rules——欢迎 fork 后适配。
- **模型无关**：DeepSeek、GPT、Claude、其他开源模型都能装。其中「搜索分流」对**没有原生 `web_search`** 的模型体感最强；其余技能（可视化、海报、文献、表情包…）对所有模型一视同仁。
- **平台**：安装脚本 Windows / macOS / Linux 通用；`browser-search` 目前调用 Windows 的 Edge 路径，其他系统请改脚本顶部的浏览器路径或直接用 `modsearch`。

---

## 🙏 致谢

- 7 位第三方技能作者与社区：UIZZE、Peilin Wu、Anthropic、tt-a1i、Microsoft Playwright、Panniantong、skills.sh —— 是你们把好东西留在了开源里。
- 创作扩展的作者们：花叔（huashu-motion）、gnipbao（story-to-handdrawn-video）、LucasLuchetta（GeoMeshy）、wrong-nebula（sculta）、patch-gg（pixelfx）、Leon Lin（earshot）、weavon、EL4CTEO（fast-anything）。
- 以及所有愿意把自己摸索出来的工作习惯写下来分享的人。

如果这个包帮到了你，欢迎 Star ⭐ / Fork / 提 Issue 补充你常用的技能与准则。有署名或许可遗漏的地方，也请直接告诉我们。

## 📄 License

[![License: MIT](https://img.shields.io/badge/License-MIT-3B82F6.svg)](LICENSE)

本仓库**自研内容**（`AGENTS.md`、`docs/`、`skills/` 下 10 个自研技能、安装脚本）以 **MIT © 2026 elonlam** 开源。
`skills/third-party/` 下的 7 个技能版权归原作者，遵循各自原许可（随目录附带许可文件）。
`docs/images/mascots/` 下的鲸鱼娘 / 龙娘二创形象按 **CC BY-NC-SA 4.0**（署名 · 非商用 · 相同方式共享）展示，不属于 MIT 内容，出处见 [`CREDITS.md`](CREDITS.md)。

> DeepSeek、ChatGPT 等名称与图标为各自权利人的商标，此处仅用于标识兼容 / 参考对象，不代表任何背书或隶属关系。