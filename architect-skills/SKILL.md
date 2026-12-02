---
name: architect-skills
description: >-
  Global 3D medical-segmentation architecture designer grounded in operator-mechanism fidelity,
  stage-internal placement discipline, equation-level mathematical safeguards, and real-time
  reference learning + Codex ARIS peer review. No hard VRAM/checkpoint ceilings are imposed as
  architecture blockers. Use whenever designing, auditing, or implementing 3D segmentation
  architectures, frequency/attention/sparse/SSM modules, or multi-stage encoder-decoder bridges.
  Chinese human edition: SKILL-zh.md.
---

# Global 3D Segmentation Architect Skill (`architect-skills`)

**Scope & Environment**: Installed globally at `~/.gemini/config/skills/architect-skills/`. Applies across all 3D medical segmentation codebases (e.g., `CheRi-Expert`, `nnUnetv2`) without overriding workspace-local trainer/data conventions. Resource metrics (VRAM, MACs, checkpoint MiB, latency) are **tracked for engineering visibility and capacity-matched ablations only—never as hard vetoes** against mathematically sound native-resolution designs.

---

## 1. Core Architectural Constraints (`C1–C4`)

| Rule | Principle | Concrete Enforcement |
|---|---|---|
| **C1 · Stage-Internal Placement** | On single-skip UNet-family hosts, **never bolt parallel bypass branches onto skip wires**. Parallel/serial blocks operate *inside* an encoder or decoder stage, exporting **exactly one unique `skip_i` per resolution**. | Any cross-stage bridge (`E4 -> E3`) must sit inside a declared joint encoder block specifying which E4 tensor feeds E3 and which final state feeds E5 (proving acyclicity). |
| **C2 · Operator–Mechanism Fidelity** | Match the fusion operator to the representation's mathematical role instead of summing everything blindly. | **Additive Residual Write-Back (`x + gamma * delta`)** for same-space complementary corrections (`SPARKUnit`, `G2L-Bridge`, `LocalE4ToE3Bridge`). **Channel Concatenation (`Concat([b1, b2]) -> PerBandNorm -> Nonlinear Proj -> Write-Back`)** when independent per-band weights `[P_l \| P_h]` before nonlinear mixing are hypothesized (frequency/wavelet/spectral splits). Retain tied `Add` & near-matched `Add-CapMatch` as controls. |
| **C3 · Module Equation Guardrails** | Every module family has failure modes (background variance explosion, gate starvation, attention logit saturation, discontinuous Top-K, fp16 SSM underflow, API polarity inversions). | Satisfy the per-family equations & initialization/optimizer rules in [`references/module-adaptation-rules.md`](references/module-adaptation-rules.md) and [`references/fusion-rules.md`](references/fusion-rules.md). Explicitly verify normalization axes, gain bounds (`\|gamma\|/tau`), replicate padding, and gate-state-conditioned liveness. |
| **C4 · Live Reference Learning & API/Codex Audit** | Never invent mechanisms or rely on stale memory when designing a new module family. | 1) Run live literature/web verification and record newly discovered equation/API pitfalls in `references/module-adaptation-rules.md`. 2) Check **installed library API semantics** + run a negative-polarity test (e.g., PyTorch SDPA `attn_mask` polarity `True = attend`, `ReLU/Pool` padding). 3) Pass cross-model Codex ARIS review (`gpt-6.2-astra`) before training. |

---

## 2. Resource Accounting Policy (Zero Design Veto, Full Measurement Transparency)

- **No Fixed Device Vetoes**: Native-resolution (`D0` / `E0`) modules, wide `Concat` channels, and global cross-attention heads are admitted whenever anatomically justified (e.g., `1–3` voxel hairline cracks or whole-organ disambiguation).
- **Clear Unmeasured vs Measured Separation**: Until GPU probes actually run on target hardware, label hardware feasibility explicitly as **Design Spec (Unverified on GPU)**. When logging hardware runs, report `(patch_size, batch_size, AMP_dtype, grad_checkpointing)` alongside separately measured `torch.cuda.max_memory_allocated()`, `torch.cuda.max_memory_reserved()` (never `allocated + reserved`), synchronized step time, and sliding-window CT latency.

---

## 3. Workflow (Design -> Reference Learning -> Codex Audit -> Pre-Execution Gates)

1. **Problem Anchor**: Name the empirical failure mode first (e.g., FOV rib-ID shift vs `1–3` voxel hairline crack recall vs touching-boundary separation) and freeze native task outputs without fragile rule-based post-processing heuristics.
2. **Placement & Operator Selection (`C1` + `C2`)**: Choose the exact encoder/decoder stage owner (`E_i` / `D_i` / joint `E_i_E_{i+1}`) and pick **Additive Residual** vs **Channel Concatenation** with explicit controls (`B4-Add`, `B4-Add-CapMatch`).
3. **Equation Adaptation (`C3` + Live Search `C4`)**:
   - Select module-specific equations from [`references/module-adaptation-rules.md`](references/module-adaptation-rules.md).
   - Verify installed library API contracts (mask polarities, Conv3d layout dims, AMP fp32 blocks).
   - Enforce **Single-Zeroing + Gate-State Liveness**: apply `rezero()` strictly during fresh weight init (never overwrite restored `gamma` on checkpoint resume!), exclude gates/`LayerScale`/norms/biases/`beta`/Q-K scales from `weight_decay` (`0.0`) throughout training and resume, and separate step-0 local forward identity from gate-state backward liveness checks.
4. **Codex ARIS Review (`gpt-6.2-astra`)**: Submit a concise, self-contained design spec (`1–3` rounds) targeting `>= 9/10` readiness before landing trainer code.
5. **Pre-Flight Checks & Registry Update**: Land clean modules + verification script (`verify_*_gate0.py`) validating raw pre-norm filters (`||h_raw||_inf <= 1e-5`, `||h||_inf <= (|gamma|/tau)*||u_h||_inf`), SDPA mask invariance on open-gate mixed batches, paired `[P | P]` preactivation + ungated residual equivalence, optimizer `id(p)` intra-list uniqueness/coverage, and pure task-loss gradients per gate state. Record new domain lessons back into `references/module-adaptation-rules.md`.
