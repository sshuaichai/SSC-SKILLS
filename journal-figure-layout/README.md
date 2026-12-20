# `journal-figure-layout`

*Nature* / *Science* / *Cell* / *NEJM* / CCF-A 出版级科研作图规范与高信息密度「一图多义」多面板绘图技能，涵盖矢量排版、Times New Roman 纯黑字体红线、多含义子图库、CPU 离屏 VTK 3D 解剖渲染、混合科研总流程图提示词以及可复用 Matplotlib 工具包。

## 目录结构

```text
journal-figure-layout/
├── SKILL.md                                  # 技能入口（核心规范 + 默认一图多义蓝图 + 验收门禁）
├── README.md                                 # 本说明文档
├── references/
│   ├── nature_editorial_playbook.md          # 高信息密度多含义子图库、避坑清单、制图与离线 HTML 规范
│   ├── cads_3d_vtk_playbook.md               # CPU 离屏 VTK 3D 实例网格/中心线渲染与 1:1 物理毫米流程图规范
│   └── workflow_figure_prompts.md            # 真实数据 + 扁平矢量动作图标混合科研流程图提示词模板
└── scripts/
    └── journal_figure_kit.py                 # 可复用 Matplotlib 辅助套件（NATURE_EDITORIAL 配色、样式与图注导出）
```

## 核心特性

1. **物理双栏与无图注画布**：严格 `183 mm` 双栏 / `89 mm` 单栏，同步导出 `300 DPI PNG` + `Type-42` 可编辑矢量 PDF（可选 SVG），画布 `len(fig.texts) == 0`，中英双语精简图注输出至 `*_caption.txt`。
2. **字体、纯黑坐标与统一精度**：全图英文字母与数字统一 **`Times New Roman`**（`serif` + `stix`），所有坐标轴刻度/标签、混淆矩阵与桑基图文字统一纯黑 `#000000`；`0–1` 指标与差值统一三位小数（禁用 `pp` 缩写），百分比统一一位小数。
3. **默认「一图多义」高信息密度子图**：优先选用三阶段桑基图（柔和矿物浅底 + 彩色细框 + 纯黑字）、三视图并排等尺度弦图（右侧纵向色条 + 下方通栏宽间距图例、高对比紫线 `#8E44AD` 替代灰线）、六维能力雷达、双层 FROC + 迁移箭头 + 全标注内嵌子图、分半小提琴、紧贴分组四段归因条形图与云雨图 + `Median (IQR)` 假阳须线图。
4. **真实数据红线与闭环门禁**：严禁 AI 伪造医学影像与数据曲线；复杂改版先出双样例画册确认，再经 `python -W error::UserWarning`、零遮挡校验与逐张 300 DPI 原图视觉复核后交付。

## 使用方式

- 将 `journal-figure-layout/` 文件夹复制或符号链接至本地 Agent 全局技能目录（如 `~/.gemini/config/skills/` 或 `~/.agents/skills/`）即可在科研绘图、论文出图、流程图设计与离线 HTML 报告任务中自动触发。
