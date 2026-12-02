---
name: cn-medical-doc-spec
description: Non-overlapping Chinese medical document planning, structure mapping, and publication-grade Word (.docx) typesetting overlay. Use when planning, drafting, revising, or formatting Chinese medical journal reviews/original articles, hospital clinical research/ethics protocols, or NSFC/provincial medical grant proposals (including Word OOXML styling, A4 layout, paired eastAsia/ascii fonts, three-line tables, GB/T 7714—2025/2015 citations, and bilingual abstract synchronization). Do NOT replace researchwrite, nature-writing, grant-proposal, or ARIS scientific/review workflows; act strictly as their Chinese delivery and DOCX engineering overlay.
---

# 中文医学科研文档规划与 Word 排版规范 (`cn-medical-doc-spec`)

本技能是一层**轻量、零冲突的中文交付与排版规范叠加层**。科学研究问题、证据链论证、文献查新与跨模型审稿继续交给现有技能处理，本技能只负责**中文用途规划、结构映射、双语一致与 Word（`.docx`）出版级排版工程**。

## 1. 与现有技能的零冲突分工

| 现有技能 | 继续负责 | 本技能补充 | 边界约定 |
|---|---|---|---|
| `researchwrite` (`nature-proposal-writer`) | 事实库、证据表、论证地图与分节起草 | 中文用途结构映射与 Word 交付规范 | 不另建平行事实库或写作状态机 |
| `nature-writing` / `nature-polishing` | 科学问题、证据分层与语言精炼 | 中英摘要对齐与中文体例约束 | 不套用 Nature 专属篇幅；不默认英文化中文正文 |
| `grant-proposal` | 申请论证与可行性设计 | 2026 NSFC 最新提纲、机构模板及版式 | 年度官方模板与指南优先级最高 |
| `ARIS` (`research-review` / `auto-review-loop` / `citation-audit`) | 外部跨模型审稿、闭环与引文真实性核验 | 中文用途、字数口径与 DOCX 检查清单 | 不嵌套第二个自动审稿循环 |

## 2. Step 0：开工前先锁定任务元数据

执行任何起草、修订或 `.docx` 排版前，先从用户请求或项目文件中明确以下字段（缺失项标注为待确认或通用默认，**绝不编造**）：

- **文档用途**：中文期刊综述 / 中文临床论著 / 医院临床科研计划书 / 伦理方案 / NSFC 或省市基金本子
- **目标期刊 / 机构、栏目或项目类别、年度与模板版本**
- **字数或页数限制及统计范围**（如是否含中英文摘要、表格、图注、参考文献）
- **引文样式**（明确 `GB/T 7714—2025`、`GB/T 7714—2015` 或目标期刊特定细则）
- **指定排版要求**（字体、字号、行距、边距；**官方年度模板与具体稿约无条件覆盖本技能默认值**）
- **本次范围**：内容规划起草 / 内容修订压缩 / 纯 Word 排版

> 无目标官方模板时，成品只能标注为**“通用规范稿（CN-MED 默认样式）”**，不得声称符合特定期刊或基金的全部专属要求；官方固定标题、说明文字、表格与页眉页脚严禁擅自删除或替换。

## 3. 按需加载参考文档（Progressive Disclosure）

不要一次性预读全部文件；根据当前任务按需读取对应的单份参考文件：

| 任务需求 | 加载文件 |
|---|---|
| 规划文档结构、区分期刊综述/论著、临床计划书/伦理方案、2026 NSFC 基金本子思路 | [`references/use-case-planning.md`](references/use-case-planning.md) |
| 生成全新 `.docx` 或重构现有 Word 版式、A4/表宽联动、OOXML 字体/字号/三线表/TOC 域 | [`references/word-docx-typesetting.md`](references/word-docx-typesetting.md) |
| 检查中文全半角标点、SI 单位、统计斜体、双语摘要、MeSH 词及 GB/T 7714 引文规范 | [`references/cn-typography-citations.md`](references/cn-typography-citations.md) |
| 需要一段简明硬约束提示词直接附加到其他生成/改写任务末尾 | [`references/prompt-hard-constraints.md`](references/prompt-hard-constraints.md) |

## 4. 不可违背的交付与安全底线

1. **只读保护原稿**：修订或排版已有 `.docx` 时必须输出新文件，严禁直接覆盖原稿。
2. **禁止破坏性容器覆盖**：修改已有 `.docx` 时严禁用 `paragraph.text = ...` 或 `cell.text = ...` 整体重写（会销毁局部加粗/斜体/上标、超链接、域或公式），严禁全局合并 run 或盲删小字号/蓝字/空段，完整保全 OMML 公式、交叉引用、书签、脚注尾注、合并单元格、批注与修订标记。
3. **纯排版不改科学内容**：纯样式/版式重构任务不得改变正文文字、数字、引用关系或研究结论强度。
4. **诚实验收声明**：未经 Word 或目标渲染器实际导出 PDF 逐页检查前，只能报告“XML 结构与属性检查通过，视觉排版尚待目标软件渲染验收”，不得虚称已完成视觉定稿验收。
