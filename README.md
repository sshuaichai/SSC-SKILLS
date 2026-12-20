<div align="center">

# 🚀 SSC-SKILLS

**Shuaishuai Chai's Personal Skills & Tools Repository**

[![GitHub Repo](https://img.shields.io/badge/GitHub-SSC--SKILLS-181717?style=for-the-badge&logo=github)](https://github.com/sshuaichai/SSC-SKILLS)
[![Maintained](https://img.shields.io/badge/Maintained-Yes-brightgreen?style=for-the-badge)](https://github.com/sshuaichai/SSC-SKILLS)
[![AI Ready](https://img.shields.io/badge/AI%20Workflow-Friendly-blueviolet?style=for-the-badge&logo=openai)](#🤖-ai-协作与自动化上传规范-ai-guidelines)

*集中管理、分类存放、规范更新的个人技能库* ✨

</div>

---

## 📖 仓库简介

欢迎来到 **SSC-SKILLS**！本仓库用于统一归档和管理我的各类个人技能、脚本工具、自动化工作流以及独立功能模块。为了保持仓库整洁、便于检索和长期维护，**所有技能均严格按照独立文件夹进行分类存放**。

---

## 📂 目录结构规范

本仓库采用**扁平化技能目录结构**，根目录仅保留全局配置文件（如 `README.md`、`.gitignore` 等），**严禁将具体技能的代码文件直接散落在根目录中**。

```text
SSC-SKILLS/
├── 📄 README.md                 # 仓库总览与规范说明（本文件）
├── 📁 skill-category-a/         # 技能文件夹 A（建议使用小写英文与短横线命名）
│   ├── 📄 README.md             # 该技能的独立说明文档
│   └── 📄 ...                   # 技能源码、脚本或配置文件
├── 📁 skill-category-b/         # 技能文件夹 B
│   ├── 📄 README.md
│   └── 📄 ...
└── 📁 ...                       # 更多技能文件夹
```

---

## 🤖 AI 协作与自动化上传规范 (AI Guidelines)

> **⚠️ 致 AI 助手 / 自动化脚本的重要指令（System Instructions for AI）：**
> 在对本仓库执行任何文件创建、代码上传、修改或提交操作前，**必须严格遵守以下规则**，以防止文件错放或目录混乱：

1. **🔍 上传前强制路径检查（Pre-Upload Check）**
   - **禁止污染根目录**：任何属于具体技能的代码、脚本、资源文件，严禁直接放入仓库根目录。
   - **先检索后创建**：在上传新内容前，必须先扫描仓库现有的所有一级文件夹，确认是否已存在相同或高度相关的技能目录。
2. **🔄 自动合并与增量更新（Auto-Merge & Update）**
   - **严禁重复造目录**：如果目标技能已存在对应文件夹（例如 `pdf-tools/`），更新代码时**必须直接合并更新到该文件夹内**，绝对不要新建类似 `pdf-tools-v2/`、`pdf-tools-new/` 或 `pdf-tools-copy/` 的冗余目录。
   - **保持结构兼容**：更新时请保留该技能文件夹内原有的合理结构，仅对变更部分进行精准覆盖或增量合并。
3. **🏷️ 文件夹命名规范（Naming Convention）**
   - 仅当确认为全新技能时，才允许在根目录下新建文件夹。
   - 文件夹命名统一使用 **全小写字母 + 短横线**（`kebab-case`），例如：`auto-backup`、`data-scraper`、`prompt-templates`，避免使用空格或特殊字符。
4. **📝 同步更新索引（Keep Index Synced）**
   - 每次新增技能文件夹，或对现有技能的功能进行重大调整后，请同步更新下方 `🗂️ 技能目录索引` 表格中的对应条目。

---

## 🗂️ 技能目录索引

> 💡 *以下表格用于快速检索本仓库包含的所有技能，新增技能后请按格式补充：*

| 技能名称 (Skill) | 所属目录 (Directory) | 功能简介 (Description) | 状态 (Status) |
| :--- | :--- | :--- | :---: |
| `cn-medical-doc-spec` | [`./cn-medical-doc-spec/`](./cn-medical-doc-spec/) | 中文医学科研文档规划思路（期刊综述/论著、临床计划书/伦理方案、2026 NSFC 本子）与 Word (`.docx`) 出版级排版规范叠加层 | 🟢 维护中 |
| `architect-skills` | [`./architect-skills/`](./architect-skills/) | 全局 3D 医学分割架构设计：阶段内部落点（C1）、算子-机制保真（C2）、方程级防护（C3）、实时文献/API 学习与 Codex ARIS 复核（C4） | 🟢 维护中 |
| `journal-figure-layout` | [`./journal-figure-layout/`](./journal-figure-layout/) | Nature / Science / Cell / NEJM / CCF-A 科研期刊作图标准（183/89 mm 矢量导出、Times New Roman 纯黑规范、默认一图多义子图库、CPU VTK 3D 渲染与 Matplotlib 套件） | 🟢 维护中 |
| *待添加...* | `-` | *等待录入更多精彩技能* | 🚧 规划中 |

---

## ✅ 上传前自检清单 (Pre-Commit Checklist)

在执行 `git push` 或由 AI 提交代码前，请快速核对以下事项：

- [ ] **位置正确**：文件是否已准确放入对应的技能子文件夹中？根目录是否保持整洁？
- [ ] **避免重复**：本次是否为已有技能的更新？是否已直接合并至原文件夹而非新建重复目录？
- [ ] **文档完整**：新技能文件夹内是否包含简要的 `README.md` 说明其用途与运行方式？
- [ ] **隐私安全**：代码中是否已剔除 API Key、密码、Token 等敏感信息？

---

## 📝 Git 提交规范 (Commit Convention)

为了让提交历史清晰可读，建议在提交代码时标明对应的技能目录名：

- `✨ feat(技能目录名): 新增某项技能或功能`
- `🔄 update(技能目录名): 更新或合并优化现有技能代码`
- `🐛 fix(技能目录名): 修复某项技能中的 Bug`
- `📝 docs(技能目录名): 补充或修改技能说明文档`
- `🧹 chore: 仓库全局配置维护或结构整理`

---

<div align="center">
  <sub>Made with ❤️ by <a href="https://github.com/sshuaichai">Shuaishuai Chai</a></sub>
</div>