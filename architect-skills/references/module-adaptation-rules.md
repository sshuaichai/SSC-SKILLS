# Module-Level Algorithmic & Equation Adaptation Rules (`C3` & `C4`)

> Living knowledge base updated via live literature search and cross-model Codex ARIS reviews.

---

## 1. Frequency & Low/High-Pass Decomposition Modules (`D-FCU`, `FreqFusion`, `WTConv`, `rFFT`)

1. **Zero-Mean Kernel Axes & Boundary Handling**:
   - PyTorch 3D weights use layout `[C, 1, kD, kH, kW]` (`groups=C`, `bias=False`). Always subtract mean along each directional filter's **actual spatial axis** (`dim=-3` for `D`, `-2` for `H`, `-1` for `W`)—never apply a single `dim=-1` across all 3!
   - Always use **`replicate` (or `reflect`) padding** on both smoothing filters (`LP`) and directional high-pass filters (`HP_{D,H,W}`); zero-padding creates artificial step edges along patch faces/corners.
2. **Anti-Zero-Variance Normalization on High-Frequency Features**:
   - *Root failure*: `InstanceNorm3d` subtracts the per-sample, per-channel spatial mean and divides by $\sqrt{\mathrm{Var}_{DHW}(u)+\epsilon}$. On near-zero whole-volume variance regions at default `eps=1e-5`, the inverse **standard deviation** approaches $\approx 316\times$, amplifying tiny quantization/CT quantum noise.
   - *Approved Adaptation (`RMSNormFloor3d`, fixed initial `tau=0.05`)*: Compute spatial RMS **in `fp32`** over `(D, H, W)` independently per `(b, c)` **without mean subtraction and without bias** (`bias-free Conv1x1_hf` upstream):
     $$\text{rms}_{b,c} = \sqrt{\frac{1}{DHW}\sum_{\mathbf{y}} u_{b,c,\mathbf{y}}^2 + \tau^2}, \qquad \hat{u}_{b,c,\mathbf{x}} = \gamma_c \cdot \frac{u_{b,c,\mathbf{x}}}{\text{rms}_{b,c}}$$
     Properties: literal `0` input stays exact `0.0`; bounded initial gain $|\hat{u}_i| \le (|\gamma_c|/\tau)|u_i| = 20|u_i|$; low-pass band retains spatially constant plateaus (unlike `InstanceNorm3d`). Note: `tau=0.05` lives in post-projection feature units and should be audited empirically against logged pre-norm HF RMS on background vs fracture patches.
   - *Anisotropy Note (`FreqFusion` TPAMI'24)*: If thick-slice $Z$-anisotropy blurs thin axial structures, evaluate separable `XY` vs `Z` smoothing or softmax-normalized `ALPF` weights ($\sum_k W_{\text{ALPF}}(p,k)=1, W\ge 0$).
   - *FFT/Wavelet Mixed Precision*: Always cast tensors to **`torch.float32`** for `rfftn/irfftn` before casting back to AMP dtype.

---

## 2. Zero-Initialized Residual Write-Back Modules (`ChannelLayerScale3d`, `G2L`, `LocalBridge`, `SPARK`)

1. **Channel-Wise Unbounded `LayerScale` vs Saturated Scalar `tanh(g)`**:
   - Prefer `y = x + gamma * R(x)` with $\gamma \in \mathbb{R}^{1 \times C \times 1 \times 1 \times 1}$ initialized to `0.0` (single zero-init tensor per branch; all internal `Conv`/`Linear` layers use normal He/Xavier init!).
   - Call `rezero()` **strictly after fresh `InitWeights_He`**, NEVER during checkpoint resume (`load_state_dict`), so learned nonzero gates are preserved.
2. **Optimizer Decay Exclusion (`weight_decay = 0.0`)**:
   - At exact `gamma = 0`, `weight_decay` exerts zero force, so it does not prevent initial step-0 opening. However, **once a gate opens to a small positive/negative value, nonzero weight decay continuously shrinks it back toward zero**.
   - Throughout all training and resumed runs, partition parameters by `id(p)` into mutually exclusive exhaustive `decay` and `no_decay` groups, keeping **`LayerScale.gamma`, norm scales/biases, all Conv/Linear biases, `DifferentiableFracWritebackGate.beta`, and `PerHeadQKRMSNorm.scale` in `no_decay`** (while `D-FCU.conv_mix.weight` remains in `decay`). Assert intra-list uniqueness, empty intersection, and 100% parameter coverage.

---

## 3. Cross-FOV / Cross-Scale Attention (`GlobalSelfAttn3D`, `G2L-Bridge`, `LocalE4ToE3Bridge`)

1. **`PerHeadQKRMSNorm` (`[B, H, L, d]`)**:
   - Normalize $Q$ and $K$ over `dim=-1` (`d`) only in **`fp32`** (`t * torch.rsqrt(t.pow(2).mean(dim=-1, keepdim=True) + 1e-6)`), multiply by separate learned per-head, per-dim gain parameters `q_scale, k_scale` of shape `[1, H, 1, d]` (initialized to `1.0`, `no_decay`), then cast back to `v.dtype`. Retain SDPA's built-in $1/\sqrt{d}$ scaling once.
2. **PyTorch `F.scaled_dot_product_attention` Mask Polarity & Post-Projection Empty-Key Guard**:
   - **Polarity Warning**: In `nn.MultiheadAttention`, `key_padding_mask=True` means **masked/ignored**. In **`F.scaled_dot_product_attention(..., attn_mask=...)`**, Boolean **`True` means the key PARTICIPATES (`valid`)**! Always invert: `valid_kv = (~key_padding_mask)[:, None, None, :]`.
   - **All-Masked Batch Item & Biased Output Projection Trap**: If all keys for sample $b$ are padded, raw boolean SDPA yields `softmax(-inf) = NaN`, and a biased `out_proj` can turn a zeroed SDPA vector back into a nonzero bias! Fix BOTH:
     ```python
     has_valid = valid_kv.any(dim=-1, keepdim=True)  # [B, 1, 1, 1]
     safe_mask = torch.where(has_valid, valid_kv, torch.ones_like(valid_kv))
     attn_out = F.scaled_dot_product_attention(q_norm, k_norm, v, attn_mask=safe_mask)
     delta = out_proj(attn_out_flat)
     delta = delta * has_valid.view(B, 1, 1).to(delta.dtype) * query_valid[..., None].to(delta.dtype)
     ```
   - Verify on an **open-gate mixed batch** (one valid sample + one all-padded sample) AND by perturbing padded K/V entries with `1e4` noise!

---

## 4. Sparse Top-K Token Selection & Write-Back (`PGTS` + `MSBA`)

1. **Nested-Gate Liveness & Differentiable Score Conditioning**:
   - Hard `topk` has zero gradient for dropped indices (`> K`) and centered multiplier `w_k = 1 + tanh(beta)*(p_k - mean)` yields `1.0` everywhere when `beta=0`, blocking `∂L_task/∂scores` at initial `beta=0`!
   - Always probe **by gate state**: (i) outer `gamma=0, beta=0` -> nonzero `∂L_task/∂gamma`, zero branch-weight path gradient; (ii) `gamma!=0, beta=0` -> nonzero `∂L_task/∂beta` & MSBA weights; (iii) `gamma!=0, beta!=0` -> nonzero `∂L_task/∂selected_scores`; plus probe `L_prior` scorer loss separately.
2. **Unique Indices & Normalized Scatter**: Enforce uniqueness via single `topk` (Masking already-chosen anchors cleanly in `quota_topk_indices`), avoiding atomic race collisions or density bias.

---

## 5. State-Space Models (`Mamba` / `SS3D`) & High-Resolution Upsampling

- **SSM (`fp32` Mandate)**: Compute `A = -torch.exp(self.A_log.float())`, `dt = F.softplus(dt_proj.float() + dt_bias)`, ZOH $\bar{A}, \bar{B}$, and recurrent hidden states strictly in `fp32`; exempt `A_log` & `dt_bias` from He init and `weight_decay`.
- **High-Res Checkerboard Audit**: Check `D0` high-pass features for periodic stride-2 checkerboard artifacts before attributing false-positive edges to `D-FCU`.
