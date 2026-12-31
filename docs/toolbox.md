# 🧰 创作工具箱 · 可选扩展（不随包，按需自装）

> 这页不是技能本体，而是一份**「装什么、什么时候用、去哪装」**的索引。
> 它们都是体量较大的第三方工具（几 MB 到近 1 GB 不等），为了保持本仓库约 2.5 MB 的轻量，**不随包分发**；出处与许可见 [`../CREDITS.md`](../CREDITS.md)。
> 装好后把「触发索引」那段粘进你的 `AGENTS.md`（模板里已留一小节），命中就会自动用对应工具。

## 触发索引（命中就直接用）

| 用户这么说 / 意图 | 工具 | 一句话入口 |
| --- | --- | --- |
| 宣传片·发布片·片头·动效标题·数据 / 图表动画·口播包装·字幕条·透明叠加层（给剪映）·竖屏短片·`om` | **huashu-motion** | `om new <目录> --template keynote-ui` → `om render <目录>` |
| 手绘故事 / 绘本动画·彩铅日记·翻书动画·几张图变翻页视频 | **story-to-handdrawn-video** | 先出母图（`local-imagegen`），再 `run_story_video.py --images a.png b.png --transition page-flip --mode full` |
| 3D 道具 / 宝箱 / 机甲 / 飞船 / 角色 / 场景·GLB·OBJ·STL·游戏资产·程序化建模 | **geomeshy** | `geomeshy build x.rhai --out <目录>`；`geomeshy render x.rhai -o x.png --view 35,-25` |
| CAD·3D 打印·参数化零件·支架 / 齿轮 / 外壳·STL / STEP·三视图 | **sculta** | `sculta eval x.sculta -o x.stl`（先 `sculta spec`） |
| 像素特效·精灵图 / sprite sheet·游戏 juice·火焰 / 爆炸 / 闪电像素 | **pixelfx** | 在 pixelfx 目录里 `node tools/render.mjs fire/torch` |
| 音效·提示音·点击 / 成功音·whoosh 转场·冲击·环境氛围·游戏音效包（不做人声 / 旋律） | **earshot** | `earshot make "a deep cinematic whoosh" -o x.wav` |
| 文档转格式·md→docx / pdf / html·排版导出·当 pandoc 用 | **weavon** | `weavon notes.md -o notes.docx` |
| 太慢 / 卡 / 内存涨·给代码或命令做性能体检 + 提速对比 | **fast-anything** | `fast scan -- "python app.py"`；`fast optimize --goal memory --script bench` |

> 通用组合：画面（huashu-motion / remotion / hyperframes / story-to-handdrawn-video）＋ 音效（earshot）＋ 生图（local-imagegen）＋ 文档（weavon）＋ 3D（geomeshy / sculta）。

## 逐个说明

### 1. huashu-motion · 代码写成的动效 / 宣传片

- **做什么**：用 HTML + GSAP 写运动图形，headless 浏览器逐帧渲染 + FFmpeg 合成 mp4 / mov / webm / gif；模板有 `keynote-ui` 等；`om templates` 看全部。
- **出处 / 许可**：[alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion) · 花叔 · MIT（npm 包 `huashu-motion`）。
- **安装**：`npm i -g huashu-motion`，然后 `om doctor` 自检（Node 24+、FFmpeg、Chrome / Edge 任一）。
- **体量 / 实测**：npm 包约 22 MB；30 秒级别的片子首次渲染约 49 秒（含冷启动），之后 12–15 秒级（官方数据，14 核 Mac）。
- **备注**：Windows 上 `om` 是 `om.cmd`，直接用 `om ...`，别跑技能目录里的 `/bin/sh` 脚本。

### 2. story-to-handdrawn-video · 中文故事 → 手绘漫画动画

- **做什么**：把中文故事或一组图片做成静音手绘风视频：327 个风格资产（297 风格配方 + 30 主题色板）、中文手写字幕、翻书 / 翻页转场。
- **出处 / 许可**：[gnipbao/story-to-handdrawn-video](https://github.com/gnipbao/story-to-handdrawn-video) · MIT。
- **安装**：`git clone` 后 `npm install`（Remotion 4 + React 19）。
- **体量 / 实测**：含 `node_modules` 约 890 MB；3 张图 + 翻页转场：preview 720×960 / 354 帧约 23 秒，正式 1080×1440 约 20 秒（纯 CPU、静音 H.264）。快 1 GB，轻量玩家慎装。
- **备注**：它**不负责画图**——文字故事先生成 `codex-image-jobs.json` + 每幕提示词，用 `local-imagegen` 出母图再 `--mode import` → `--mode render`。默认 `colored-pencil-diary` 彩铅日记风。

### 3. geomeshy · 程序化 3D 建模（美术向）

- **做什么**：写 `.geo` / Rhai 脚本建角色、生物、道具、宝箱、机甲、飞船、建筑、地形、场景，秒级输出 GLB / OBJ / STL + 多视角 PNG + HTML 查看器；纯 CPU。
- **出处 / 许可**：[LucasLuchetta/GeoMeshy](https://github.com/LucasLuchetta/GeoMeshy) · MIT（Rust，v0.2.3）。
- **安装**：`cargo install --locked --git https://github.com/LucasLuchetta/GeoMeshy geomeshy-cli --bin geomeshy`（Rust 1.98+），或从 Releases 下预编译。
- **体量 / 实测**：CLI 单文件约 14 MB；小飞船 0.4 秒 / 4,549 三角面 / GLB 184 KB；大宝箱 5.3 秒 / 66 万三角面 / GLB 35.6 MB；单张渲染 2.8 秒。
- **分工**：美术向道具 / 角色 / 场景找它；工程零件、3D 打印找 sculta；写实 AI 出图找 `local-imagegen`。

### 4. sculta · 无界面代码化 CAD / 3D 打印

- **做什么**：文本管道式建模（`box` / `cyl` / `gear` / `extrude2d` / `loft` … `| cut / bevel / shell / fillet / array`），导出 STL / STEP / GLB / 3MF / OBJ，渲染 PNG、出三视图 SVG 蓝图；带严格模式（拒非流形 / 出错回滚给原因）。
- **出处 / 许可**：[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) · MIT（纯 Rust，约 1.2 MB，v0.6.0；CLI + MCP server）。
- **安装**：见原仓库 Releases / `cargo install`。
- **体量 / 实测**：单 exe；一个带两孔的 40×20×5 mm 支架：`eval` 2.19 ms，`eval + render + draw` 共 0.06 秒（STL 14 KB / PNG 22 KB / SVG 31 KB）。

### 5. pixelfx · 纯代码像素特效库

- **做什么**：244 个现成像素特效（火、爆炸、水、冰、闪电、科幻、近战、命中、弹道、出生 / 死亡、奥术、神圣、暗影、状态、自然、天气、UI、拾取、转场、小生物，另有 12 个招式串联），可改调色板 / 翻转 / 角度 / 发光，导出帧表、GIF、MP4，给 Godot / Unity / Phaser / canvas 直接用。
- **出处 / 许可**：[patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) · MIT（部分特效改编自 Hugo Duprez 的 Sprite Fusion 开源 VFX、rehan-remade 的 Hollow Crown，均 MIT，见 `NOTICE.md`；gallery 字体不随 MIT）。
- **安装**：`npm i github:patch-gg/pixelfx`，或 clone 后直接用；Node ≥ 18，**免 `npm install`**；ffmpeg 可选（只做 GIF / MP4 预览）。
- **体量 / 实测**：每个特效一个 `src/fx/<类别>/<名称>.js`，纯代码不依赖图片；`node tools/render.mjs fire/torch` 出 72×120、23 fps、2 秒、60 帧的火焰帧表。

### 6. earshot · 离线音效生成器

- **做什么**：给 coding agent 用的离线音效生成：922 个配方（界面音、拟音、环境氛围、游戏音、芯片音、鼓、影视转场 / 命中、3 个短 loop），文字点单出 WAV / FLAC / OGG / MP3 / m4a / webm；还能整套出 `ui` / `game` / `arcade` / `film` 音效包。
- **出处 / 许可**：[Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) · Leon Lin · MIT（Python，纯 CPU，不用显卡 / 音频模型）。
- **安装**：`pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`（或 `uv tool install` 同一地址）。**PyPI 上的 `earshot` 是别的项目**，别装错。
- **体量 / 实测**：基础依赖约 350 MB（numpy / scipy / soundfile / soxr / numba；`listen` 等附加包要 torch + 约 1.1 GB 模型，可不装）；首次调用约 16 秒（numba 编译缓存），之后每条 3–4 秒。
- **不做**：人声、唱歌、旋律（背景音乐生成另找工具）。

### 7. weavon · 单文件文档转换（Pandoc 平替）

- **做什么**：文档格式转换：Markdown / txt / html → docx / PDF / html，内置 PDF 引擎免 TeX，可当 pandoc 用（`weavon setup pandoc`）；合并文档、对比修订、提取正文。
- **出处 / 许可**：[weavon/weavon](https://github.com/weavon/weavon) · MIT / Apache-2.0 双许可（Rust，v0.3.x，单 exe）。
- **安装**：`cargo install --locked weavon-cli`；Windows 可 `scoop bucket add weavon https://github.com/weavon/scoop-bucket`；或从 [Releases](https://github.com/weavon/weavon/releases) 下 exe。
- **体量 / 实测**：单 exe 约 11–16 MB，免运行时；一份示例 md → docx / pdf / html 三件套共 0.15 秒。

### 8. fast-anything · 性能体检 + 有证据的提速

- **做什么**：给代码或命令做性能分析：`fast scan -- "<cmd>"` 找时间花在哪（调用、重复工作、启动、子进程）；`fast optimize --goal memory --script bench` 在项目副本里试改并对比耗时 / 内存 / CPU / IO，出 diff 供择优。
- **出处 / 许可**：[EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) · Apache-2.0（Rust CLI，npm 包 `@el4cteo/fast-anything`，v4.5.0）。
- **安装**：`npm i -g @el4cteo/fast-anything`；命令 `fast`（别名 `fast-anything`），需要 Node ≥ 24.14。
- **实测**：仅验证过安装（v4.5.0）与 `--help`；还没在真实项目里跑过完整优化，效果以实测为准。

## 说明

- 以上信息来自 2026-12-31 ~ 2027-01-01 的一次集中评估：星数 / README 只作初筛，**能装上实测的才写「实测」**，没跑过的一律注明。
- 许可与最新版本以原仓库为准；如发现署名或许可遗漏，欢迎提 Issue 更正。
