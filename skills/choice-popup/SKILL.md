---
name: choice-popup
description: 桌面毛玻璃选项弹窗（Windows）——有 2–3 个方向拿不准时，让用户点一下而不是猜：自绘半透明圆角卡片，2–3 个选项（推荐项默认、25 秒超时自动按推荐继续、Esc 跳过），结果以 JSON 返回。任何模式都可用，不限 Plan 模式。触发词：让用户选 / 弹窗问一下 / 选项弹窗 / choice popup / ask user choice。
---

# choice-popup — 2–3 个选项的小弹窗

> 自研（MIT）。**Windows 专用**：Windows PowerShell 5.1 / PowerShell 7 均可（`System.Windows.Forms` 分层窗口自绘，不需安装任何依赖）。macOS / Linux 请退回 Markdown 编号选项。

## 什么时候弹（命中任一才弹，别滥用）

1. 有 2 条以上合理路线 / 方案 / 风格 / 审美 / 方向上的取舍，猜错会返工；
2. 要下载、安装、删除、覆盖、花钱这类有成本或不可逆的操作，拿不准用户要不要；
3. 需求有关键歧义，自己定风险大；
4. 正给建议 / 推荐，其中有 2–3 个可选方向（审美、风格、做法偏好等），让用户点一下更省事。

**不弹**：纯问答 / 闲聊、只有一条明显正解、用户已说清楚、几十秒能自己搞定的执行类小事 → 直接做。

> 不限 Plan 模式：任何模式都能弹。遇到复杂多步 / 方案未定 / 要先对齐再动手，可以主动提议「切 Plan 模式」用原生内嵌选择卡确认方案；普通取舍走本弹窗。

## 用法（在对话里直接跑，同进程执行，不会多出命令框）

```powershell
& "$env:USERPROFILE\.codex\skills\choice-popup\scripts\ask_user_choice.ps1" -SpecFile .\spec.json -OutFile .\out.json
```

（脚本路径按你的安装位置改；从仓库直接跑就是 `.\skills\choice-popup\scripts\ask_user_choice.ps1`。）

`spec.json`（UTF-8）：

```json
{
  "header": "选项弹窗 · 选方向",
  "question": "一句话问题，尽量短",
  "timeout": 25,
  "tag": "推荐",
  "footer": "25 秒后自动按「推荐」继续 · 点一下选项即可 · Esc 跳过",
  "options": [
    { "label": "推荐项", "desc": "一句话说明影响", "default": true },
    { "label": "备选 A", "desc": "一句话说明代价" },
    { "label": "无所谓，你定都行", "desc": "按推荐走" }
  ]
}
```

- `options` **2–3 项**即可；推荐项标 `"default": true`（超时自动取它；都不标则取第一项）。
- `timeout` 默认 25 秒；`tag` 默认「推荐」；`header` / `footer` 可省。
- 结果 `out.json`：`{"outcome":"picked|timeout|skipped","index":0,"label":"…","desc":"…"}` —— `picked` 用户点了 / `timeout` 超时自动推荐 / `skipped` 用户按 Esc 跳过。
- 拿到结果后一句话复述用户选了什么，再继续干活；`skipped` 就按最稳妥的默认走并说明。

## 外观

自绘分层窗口（`UpdateLayeredWindow`）：半透明毛玻璃圆角卡片 + 星火暖黄强调色，标题小标签、问题一行、2–3 个选项按钮（推荐项高亮，悬停变亮），底部小字倒计时。整套 UI 在 `scripts/ask_choice_ui.cs`，改颜色改 `Accent` / `Fg` 常量即可。

## 文件

| 文件 | 作用 |
| --- | --- |
| `scripts/ask_user_choice.ps1` | 入口：读 spec → 调 UI → 写 out.json |
| `scripts/ask_choice_ui.cs` | 自绘窗口（内嵌 C#，运行时 `Add-Type` 编译，无外部依赖） |
