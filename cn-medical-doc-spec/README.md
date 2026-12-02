# `cn-medical-doc-spec`

中文医学科研文档规划思路与 Word（`.docx`）出版级排版规范叠加技能（独立目录，与 `researchwrite`、`nature-writing`、`grant-proposal` 及 `ARIS` 零冲突协同）。

## 目录结构

```text
cn-medical-doc-spec/
├── SKILL.md                              # 技能入口与渐进披露路由
├── README.md                             # 本说明文档
└── references/
    ├── use-case-planning.md              # 中文期刊综述/论著、临床科研计划书/伦理方案、2026 NSFC本子规划指南
    ├── word-docx-typesetting.md          # CN-MED Word 默认样式、A4/表宽联动、OOXML参数及修改安全红线
    ├── cn-typography-citations.md        # 中文排印、统计符号、MeSH对齐与GB/T 7714—2025/2015核查规范
    └── prompt-hard-constraints.md        # 可直接复制嵌入任何提示词的 29 条硬约束模板
```

## 适用场景

1. **中文医学期刊投稿**（综述 / 临床论著）：控制字数预算、双语摘要一致、规范三线表与 GB/T 7714 顺序编码。
2. **临床研究科研计划书与伦理方案**：闭环 PICO/STARD/SPIRIT 设计边界、参数字典、造影剂/预算核算与安全保护。
3. **NSFC 与省市医学基金本子**：对齐 2026 NSFC 三段式正文结构及两类科学问题属性，梳理 9 项实质论证要素。
4. **Word `.docx` 排版与安全改造**：解决 A4 改版表宽溢出、`eastAsia` 字体缺失、静态目录、网页风配色及公式/域破坏问题。

## 使用方式

- **仓库归档与隔离**：本技能完全自包含于 `cn-medical-doc-spec/` 目录内，后续新增其他技能只需在 `SSC-SKILLS/` 下新建独立 `kebab-case` 文件夹，互不干扰。
- **Agent 挂载**：可将 `cn-medical-doc-spec/` 文件夹链接或复制到全局技能目录（如 `~/.gemini/config/skills/` 或 `~/.agents/skills/`）中按需调用，或直接引用 `references/prompt-hard-constraints.md`。
