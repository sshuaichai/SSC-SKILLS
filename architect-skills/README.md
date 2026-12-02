# `architect-skills`

全局 3D 医学图像分割架构设计技能：以算子-机制保真、阶段内部落点纪律、方程级数学防护，以及实时文献学习 + Codex ARIS 复核闭环为核心，适用于任意 3D 医学分割代码库（如 `CheRi-Expert`、`nnUnetv2`）的架构设计、审计与实现。

## 目录结构

```text
architect-skills/
├── SKILL.md                                  # 英文机器版技能入口（frontmatter + 渐进披露路由）
├── SKILL-zh.md                               # 中文人工版技能说明
├── README.md                                 # 本说明文档
└── references/
    ├── module-adaptation-rules.md            # 模块家族方程适配规则（频域/残差写回/注意力/稀疏 Top-K/SSM）
    └── fusion-rules.md                       # 融合算子代数（残差相加 vs 通道拼接）与预检契约
```

## 核心约束（`C1–C4`）

1. **`C1` · 阶段内部落点**：单跳连 U-Net 宿主上禁止在 skip 连线上并联旁路；多分支/跨尺度融合必须位于编码器或解码器阶段内部，每级只输出唯一 `skip_i`。
2. **`C2` · 算子-机制保真**：同空间补充修正用零初始化残差写回（`x + gamma * delta`）；多频带/多物理分支需要独立投影权重时用通道拼接 + 独立归一化 + 非线性混合，并配 `Add` / `Add-CapMatch` 公平对照。
3. **`C3` · 模块方程防护**：按模块家族执行归一化轴、增益上界、replicate 填充、门控梯度时机等方程级规则，见 `references/module-adaptation-rules.md` 与 `references/fusion-rules.md`。
4. **`C4` · 实时学习与审查**：新模块家族先做文献/API 实检（含负极性测试），再通过 Codex（`gpt-6.2-astra`）ARIS 多轮审阅后方可落地训练器代码。

## 适用场景

1. **3D 分割架构设计与审计**：编码/解码阶段落点、跨视野/跨尺度桥接、粗细融合模块选型。
2. **频率/注意力/稀疏/SSM 模块适配**：`D-FCU`、`FreqFusion`、`WTConv`、`GlobalSelfAttn3D`、`PGTS + MSBA`、`Mamba/SS3D` 等模块的方程与初始化修正。
3. **多阶段编码器-解码器桥接**：`G2L-Bridge`、`LocalE4ToE3Bridge`、`SPARKUnit` 等写回模块的算子语义与公平对照设计。
4. **上线前门禁**：Gate-0 验证脚本（门控活性、SDPA 掩码极性、`[P | P]` 等价性、优化器参数分组覆盖）。

## 使用方式

- **仓库归档与隔离**：本技能完全自包含于 `architect-skills/` 目录内，不覆盖工作区本地的训练器/数据约定。
- **Agent 挂载**：可将 `architect-skills/` 文件夹链接或复制到全局技能目录（如 `~/.gemini/config/skills/` 或 `~/.agents/skills/`）中按需调用。
- **资源口径**：显存、MACs、权重大小与时延仅作工程透明度指标与等容量消融基线，不构成架构否决条件；未实测前明确标注为 “Design Spec (Unverified on GPU)”。
