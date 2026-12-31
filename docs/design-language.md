# 设计语言 · 透壁纸玻璃（Visual Design Language）

这是 GPT-Flavor 的「审美」底座：一套在 Codex 对话里就能直接落地的可视化风格。
配合内置 `visualize`（数据）与 `visual-explainer`（概念示意）两个技能使用，`AGENTS.md` 里已经写好触发规则。

## 1. 原则

- **能画图就先画图**：≥3 个数据点、≥2 个选项对比、≥3 个步骤，或任何层级 / 分类 / 时间线 / 流程 / 结构关系 → 至少 1 张图。
- **对话内直接展示**：用 `visualize` 的 inline fragment（写到本会话的 visualizations 目录 + 最终回复里的引用行），不要只落成文件让用户自己点开。
- **图说数据，文说结论（不两边铺长文）**：细节只放一边。默认**图详文略**——卡片 / 示意图承载要点，正文只留 1–2 句结论（约 ≤60 字），不再用段落、列表或表格复述；需要正文讲清背景 / 推理时改**文详图略**——图只做一眼结论的轻量卡（标题 + 1–3 个关键数字 / 结论），不把长解释塞进图里。顺序：一句结论 → 可视化引用 → 至多 2–3 条图里没有的补充（风险 / 下一步）。
- **单图 1–3k tokens**：超 5k 先简化；不堆多图多面板。
- **主题自适应**：所有颜色走宿主 CSS 变量（`--background`、`--foreground`、`--card`、`--viz-series-1..6`…），不写死明暗色值。

## 2. 透壁纸玻璃（Wallpaper-transparent glass）

```html
<style>html:root,html:root body{background:transparent!important;background-color:transparent!important}</style>
<script>
(() => {
  const id = "codex-viz-transparent-surface";
  const css = "html:root,html:root body{background:transparent!important;background-color:transparent!important}";
  let w = window;
  for (let i = 0; i < 3; i++) {
    try {
      const d = w.document;
      if (!d || !d.documentElement) break;
      if (!d.getElementById(id)) {
        const s = d.createElement("style"); s.id = id; s.textContent = css;
        (d.head || d.documentElement).appendChild(s);
      }
      if (!w.parent || w.parent === w) break;
      w = w.parent;
    } catch { break; }
  }
})();
</script>
```

根容器：

```css
#viz-root {
  --card: color-mix(in srgb, var(--foreground) 5%, color-mix(in srgb, var(--background) 82%, transparent));
  --muted-foreground: color-mix(in srgb, var(--foreground) 74%, transparent);
  display: grid; gap: 16px; width: 100%; padding: 20px 22px;
  border-radius: 24px;
  background: color-mix(in srgb, var(--background) 48%, transparent);
  -webkit-backdrop-filter: blur(22px) saturate(1.1);
  backdrop-filter: blur(22px) saturate(1.1);
  box-shadow: 0 16px 46px rgb(0 0 0 / 18%);
  color: var(--foreground);
}
```

- 卡片嵌套：`background: color-mix(in srgb, var(--foreground) 4%, transparent)` + `1px solid color-mix(in srgb, var(--foreground) 9%, transparent)`。
- 不修改 visualize 的宿主 CSS；宿主不支持时自然回退成普通卡片。
- 字体：`"Segoe UI", "Microsoft YaHei", system-ui, sans-serif`（英文 / 数字可换 `ui-monospace`）。

## 3. 版式菜单（自行按内容选用，不用先问）

| 版式 | 适合 | 构成 |
| --- | --- | --- |
| ① Brief Board 数字看板 | 能力评估 / 数据对比 / 用量 / 盘点 | 核心指标卡（3–6 个）+ 一张主图 + ≤3 个重点 badge |
| ② Rank Ledger 榜单 | 工具榜 / 项目对比 / TOP N | 一句关键结论 + 排序条 / 排名卡 + 变化或标签列 |
| ③ Compare Matrix 对比矩阵 | A / B / C 选型 | 左右分栏或精简对比表 + 推荐 badge |
| ④ Flow / Timeline | 流程 / 升级路径 / 研究步骤 | 横向步骤或纵向时间线 + 状态节点 |
| ⑤ Quick Look 两栏直观图 | 教学 / 实物 / 设备 / 界面 | 左：基础图形示意；右：至多 1 张真实参考图（标出处） |

## 4. 视觉温度

- 可读性优先；暖色点缀（星火橙 `#ffb86b` / 杏色 `#ffd9a0`）+ 冷色辅助（天蓝 `#7dd3fc`），中性底色靠主题变量。
- 大圆角（16–24px）、留白充足、层级用字号 + 透明度表达，不靠重边框。
- 一句温柔的收尾可以接受，但不堆装饰、不演舞台剧。
- 自研 vs 第三方、主 vs 次这类「类别」用色相区分（橙 / 蓝），数值大小用长度表达。

## 5. 图表小抄

- 横向条形（排行）：左 `名` + 中 `条`（`var(--viz-series-1)`）+ 右 `值`；最多 10–12 行，按值降序。
- 数字卡：标签（muted，小号）+ 大数字（26–40px，750）+ 一句注释（muted，小号）。
- badge 最多 3 个：每条 ≤ 18 字，写「结论 + 数字」。
- 需要交互 / 悬停 tooltip 时再用 `@persistent.oaistatic.com/plugins/visualize/charts/.../plot.js`（见 `visualize` 技能）；静态小图用纯 CSS / SVG 即可。

## 6. 反例

- ❌ 大段文字硬塞进图里
- ❌ 不透明大黑底（盖住壁纸）
- ❌ 一屏堆 5 个以上 badge / 10 个以上色块
- ❌ 正文又抄一遍图表里的每个数字
- ❌ 正文先写一大段，后面再挂一张把同一件事又讲一遍的详细卡片（两边都铺长文）
- ❌ 正文列完 1 / 2 / 3，图里再重复同样的 1 / 2 / 3
- ❌ 只给文件链接，让用户自己点开看
