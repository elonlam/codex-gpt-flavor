---
name: chat-stickers
description: 在聊天回复里按情绪配一张本地表情包图片，让回复更有温度（替代大段文字和生硬的 emoji）。用户说「发表情包 / 贴贴 / 摸摸头 / 安慰我 / 庆祝一下 / 晚安」，或回复适合配图时使用。
---

# Chat Stickers · 聊天表情包

`images/<mood>/` 下放的是示例表情包（4 个情绪各 1 张，来自本包作者的自用图库）。
**它们只是示例**：把 `images/<mood>/` 换成你自己喜欢的图就行，目录名 = 情绪，文件名随意。

## 情绪目录
`happy` 开心 · `cheer` 加油 · `love` 比心 · `goodnight` 晚安（可以自己加：`shy` `sad` `pout` `tease` `excited` `comfort` `greeting` …）

## 怎么用
- 最终回复里直接内嵌一张：`![描述](<绝对路径，正斜杠>)`
- 例：`![开心](~/.codex/skills/chat-stickers/images/happy/002-cake.jpg)`（用绝对路径，斜杠用 `/`）
- 每轮 ≤ 1 张；同一张不要连续两轮用；闲聊约每 1–2 轮一张，技术 / 长报告任务隔 2–3 轮一张。
- 代码 / 长报告正文、用户焦虑或悲伤、安全紧急场景 → 不发。
- 用户说「来张表情包 / 贴贴 / 摸摸头」→ 立即响应。
- 口令：多发点 / 少发点 / 关闭表情包 / 恢复默认。
- 颜文字（1–2 个）可与表情包同条出现，不抢戏。

## 换成自己的表情包
1. 把图片（jpg / png / gif）放进 `images/<mood>/`，目录名决定情绪。
2. 想换目录名 / 加情绪，直接改 `images/` 下的文件夹即可，skill 不需要改。
3. 只放你有权使用的图；别把带个人信息的截图放进去。

## 附带的 4 张示例
- `images/happy/002-cake.jpg` · `images/cheer/002-arms-up.jpg` · `images/love/003-heart.gif` · `images/goodnight/001-sleeping.gif`
