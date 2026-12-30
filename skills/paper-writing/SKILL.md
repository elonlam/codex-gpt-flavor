---
name: paper-writing
description: "学术论文 / 研究报告 / 文献综述的端到端写作与排版：先用 lit-search 查文献并核验 DOI，再用 documents 技能生成带目录、编号、脚注、题注交叉引用、公式与规范引用格式（GB/T 7714 / APA / IEEE）的 .docx，最后逐页渲染检查。也适用于开题报告、课程论文、技术白皮书。"
---

# paper-writing — 论文 / 报告写作与排版

目标：不编造任何文献，交付一份格式规范的 Word 文档，并逐页验证。

## 路由（先读再动手）

| 步骤 | 用什么 | 读哪份 |
|---|---|---|
| 1 查文献 | `lit-search`：`python "$env:USERPROFILE\.codex\skills\lit-search\scripts\lit.py" search "<关键词>" --since 2024 --limit 8 --abstract --json-out out.json` | 该技能 SKILL.md |
| 2 核验引用 | `lit.py doi <10.xxxx/...>`，每条引用必须有可核验 DOI 或权威 URL | 同上 |
| 3 写正文 | `documents` 技能（bundled）：python-docx 写正文，OOXML 助手写域/脚注/题注 | `documents/SKILL.md` → `tasks/create_edit.md` |
| 4 排版要素 | 标题编号 `tasks/headings_numbering.md`；目录 `tasks/toc_workflow.md`（insert_toc.py）；脚注 `tasks/footnotes_endnotes.md`（insert_note.py）；题注与交叉引用 `tasks/captions_crossrefs.md`（captions_and_crossrefs.py）；公式 `tasks/equations.md`；引用域 `scripts/insert_ref_fields.py` | 同名文件 |
| 5 渲染检查 | `render_docx.py` 出 PDF/PNG，逐页看版面后交付 | `tasks/verify_render.md` |
| 6 导出 PDF | `pdf` 技能 | 该技能 SKILL.md |

## 硬规则

- **零编造文献**：只引用 lit-search 返回且 DOI 核验通过的条目；不确定就不写。
- **引用格式**：默认 GB/T 7714（中文论文/报告）；用户指定则用 APA / IEEE / 数字上标。
- **引用域而非手打编号**：用 Word 域（`insert_ref_fields.py`）以便增删后更新。
- **数字一致**：正文、表格、图题里的数字与来源必须能对上。
- **中文排版**：正文宋体/等线、标题黑体、1.5 倍行距、首行缩进 2 字符（未指定时）；图表居中 + 编号 + 题注。
- **先大纲后成文**：长文（>3000 字）先给大纲让用户确认，再分段写。
- **验证**：docx 用 python-docx 重新打开确认段落/域/脚注数量；必要时渲染看版面。
- 不把「做不了」当答案：documents / spreadsheets / presentations / pdf 四个 bundled 技能 + lit-search 就是官方同款工具链，能用就干。

## 公式：原生可编辑 OMML（实测通过）

- 一律写 `<m:oMath>`（行内）/ `<m:oMathPara>`（居中独立）而不是图片或纯文本；python-docx 用 `docx.oxml.parse_xml` 拼 XML 后 `paragraph._p.append(...)`。
- 命名空间：`xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"`。
- 常用结构：`m:sSup`（上标）`m:sSub`（下标）`m:f`（分式，`m:num`/`m:den`）`m:rad`（根号，`m:degHide`）`m:nary`（求和/积分）`m:d`（括号）`m:r/m:t`（文本 run）。
- 验证：`New-Object -ComObject Word.Application` 打开 → `$doc.OMaths.Count` 应等于公式个数 → `$doc.ExportAsFixedFormat(pdf, 17)` → 转 PNG 肉眼确认渲染。
- 也可让 Word 自己把线性文本（如 `x=(-b±√(b^2-4ac))/(2a)`）`OMaths.Add` 后 `BuildUp()` 成 OMML；或 pandoc / MML2OMML.XSL 做 LaTeX→OMML 批量转换（本机未装 pandoc，Word 自带 XSL 位于 Office 安装目录）。
- 交付前必须确认：不是图片、无残留 LaTeX 原文、Word 打开可编辑。
