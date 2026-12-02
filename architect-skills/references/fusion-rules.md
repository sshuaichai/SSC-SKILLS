# Operator Algebra & Verification Contract (`C2` & Pre-Flight Probes)

## 1. Operator Taxonomy (Residual Add vs Channel Concatenation)

| Family | Mathematical Form | When Mandatory | Pre-Gate & Fairness Invariants |
|---|---|---|---|
| **Complementary Write-Back (`Residual Add`)** | `y = x + gamma * R_theta(x)` (`gamma` zero-init `[1, C, 1, 1, 1]`) | Same-space semantic/spatial refinement (`G2L-Bridge`, `LocalE4ToE3Bridge`, `SPARKUnit` sparse write-back). | `max\|out_new - out_base\| == 0.0` on copied shared weights + deterministic RNG (scoped to local logits when global aux branch changes). |
| **Dual-Band Separation (`Concat`)** | `U = Concat([Norm(L), Norm(H)], dim=1)`, `y = x + gamma * Conv_mix(Act(Conv_proj(U)))` | Independent band projections `[P_l \| P_h]` hypothesized before nonlinear cross-band gating (`D-FCU-Concat`). | Pre-gate constant plateau check (`h == 0` exact on literal zero; `\|\|h_raw\|\|_inf <= 1e-5` and `\|\|h\|\|_inf <= (\|gamma\|/tau)*\|\|u_h\|\|_inf + tol` on nonzero plateau across faces/edges/corners). |

---

## 2. Single-Zeroing + Gate-State Backward Liveness Contract

- **Forbidden**: Stacked-zeroing (2+ zero layers in series on initial active path), re-zeroing on checkpoint resume, or freezing a duplicate shadow branch `R_theta(x) - R_{theta_0}(x)` just to force step-0 internal gradients.
- **Required Probes (`L_task` Only + Separate `L_aux` Check)**:
  1. **Step 0 Forward**: Exact local segmentation output match against copied-weight baseline.
  2. **Backward 0 (Zero-Gate State)**: Finite nonzero `||∂L_task/∂gamma|| > 0` on nondegenerate fixture, exact `0` through-gate path grad to internal weights.
  3. **Step 1 + Backward 1 (Open Outer Gate)**: Verify optimizer step actually moves `gamma` away from `0` (covering BF16 or FP16 `GradScaler`), then verify finite nonzero `||∂L_task/∂θ_branch|| > 0` across every internal tensor (and state condition nested gates like SPARK `beta` separately).

---

## 3. Matched-Initial-Function & Capacity-Control Protocol (`Concat` vs `Add`)

1. **`Concat` (`[P_l | P_h]`) vs Equal-Width `Add` (`P(l + h)`)**:
   - Copy `conv_mix` weight/bias + set `concat_proj = [P | P]` (no rescaling) and `add_proj = P` with identical `b_proj` **after** `InitWeights_He` and `rezero()`.
   - Verify closeness (`<= 1e-5`, fp32) at **both** projection preactivation (`[P | P][l; h] + b == P(l + h) + b`) AND ungated residual (`R_concat == R_add`).
2. **`Add-CapMatch`**: Keep band count `C_b` and extractor fixed; widen ONLY hidden projection channels `C_m` (e.g., `32 -> 43` at `C=32, C_b=16`; `64 -> 86` at `C=64, C_b=32`) to give `Add` `>=` head parameters without changing the extractor.
