---
name: architect-skills
description: >-
  全局 3D 医学图像分割架构师技能：坚持“原理与算子-槽位-方程适配优先、去除硬性显存/权重拦截”，
  规范级内落点（C1）、拼接与残差算子语义分工（C2）、模块级数学防护（C3）及实时文献检索与 Codex ARIS
  复核闭环（C4）。英文机器版见 SKILL.md。
---

# 全局 3D 医学分割架构师技能（`architect-skills`）

**定位与原则**：部署于 `~/.gemini/config/skills/architect-skills/` 全局生效。**彻底去除固定 24 GB 显存或 1 GB 权重体积作为架构否决条件**——只要模块原理成立、算子落点与底层方程严谨适配，高分辨率特征块可以直接落地；参数量、MACs、显存与时延仅作为工程透明度指标与等容量消融基线记录。

---

## 一、四大核心硬约束（`C1–C4`）

1. **`C1` · 阶段内部落点原则（严禁跳连旁路并联）**
   - 在单跳连 U-Net 宿主网络上，绝不直接在 skip 连线上并联额外支路；任何多分支或跨尺度融合必须位于**编码器或解码器阶段内部**，每级严格输出**唯一一份 `skip_i`**。
   - 若存在跨级双向模块（如 `E4 -> E3`），必须封装于显式联合编码块中，指明哪个 `E4` 中间态喂给 `E3`、哪个最终态进入 `E5` 与 `skip4`，证明数据流无环。
2. **`C2` · 融合算子与表征语义一致原则**
   - **零初始化残差相加（`x + gamma * delta`）**：适用于同表征空间的**补充修正写回**模块（`SPARKUnit = TAE + PGTS + MSBA`、跨视野 `G2L-Bridge`、粗到细 `LocalE4ToE3Bridge`）。
   - **通道拼接 + 独立归一化 + 非线性混合（`Concat([b1, b2]) -> PerBandNorm -> Nonlinear Proj -> Write-Back`）**：适用于假设需要解耦投影权重 `[P_l | P_h]` 的**多频带/多物理分支**（如高频边缘裂缝 vs 低频结构背景），在非线性交互前保留独立通道身份，并配同位置 `Add` 与近同容量 `Add-CapMatch` 公平对照。
3. **`C3` · 按模块家族执行方程级防护**
   - 所有具体模块方程规范、归一化轴、增益上界、填充模式及门控梯度时机见 [module-adaptation-rules.md](references/module-adaptation-rules.md) 与 [fusion-rules.md](references/fusion-rules.md)。
4. **`C4` · 实时文献检索、API 语义核验与 Codex 审查**
   - 引入新模块家族前必须结合最新顶会/开源实现核验方程缺陷，把新学到的规律持续写入 `references/module-adaptation-rules.md`；
   - **必须核对当前安装库版本的真实 API 极性**（如 PyTorch `F.scaled_dot_product_attention` 的 `attn_mask` 为 **`True` 参与、`False` 屏蔽**，与 `MultiheadAttention` 的 `key_padding_mask` 完全相反！），并编写负极性测试；
   - 通过 Codex（`gpt-6.2-astra`）ARIS 多轮审阅后再落盘训练器代码。

---

## 二、标准开发工作流

1. **锚定临床短板**：以原生网络输出消除规则后处理依赖（如全视野 ID 错位、1–3 体素发丝裂缝漏检）。
2. **定落点与算子（`C1` + `C2`）**：确认归属编码/解码哪一级，选定残差相加或通道拼接，并给出同源 `Add` / `Add-CapMatch` 对照。
3. **补齐方程与优化器适配（`C3`）**：防极小方差高频放大（`RMSNormFloor3d`）、通道级零初值 `LayerScale`（仅新构建 `rezero()`，恢复断点时保留已学门控）、优化器 `id(p)` 双列表无重复全覆盖分组（门控/尺度/Norm/bias 全周期 `weight_decay=0.0`）、`PerHeadQKRMSNorm` + 投影后空键掩码、`fp32` 频域/SSM 计算。
4. **Codex ARIS 审查 + 验证脚本落盘**：输出自洽设计卡并撰写 Gate-0 验证脚本（未上卡实测前明确标注为待验证规范，不虚构任何显存或指标数据）。
