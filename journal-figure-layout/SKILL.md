---
name: journal-figure-layout
description: >-
  Publication-grade scientific figure standard for Nature, Science, Cell, NEJM, and CCF-A
  papers (183/89 mm physical widths, caption-free vector exports, 2-tier typography, real-data
  VTK 3D red line). Use for "科研绘图", "Nature 风格", "论文/期刊作图", "流程图/workflow figure",
  "study overview", or multi-panel publication plots.
---

# Journal Figure Layout Standard (*Nature* / CCF-A)

Apply this standard over generic Matplotlib defaults whenever generating publication-grade scientific plots, overview workflows, or clinical figures.

## Core Invariants

1. **Physical Widths & Vector Exports**
   - **Double-column**: `183 mm` (`7.205 in`); **single-column**: `89 mm` (`3.504 in`).
   - Always save `300 DPI` PNG (`#FFFFFF` background) **and** editable vector PDF (`pdf.fonttype = 42`, `ps.fonttype = 42`; add `svg.fonttype = "none"` SVG when vector editing is requested).
   - Hide top and right spines (`spines['top']`, `spines['right']`).

2. **Title-Free, Caption-Free Artwork (`len(fig.texts) == 0`)**
   - **No** main `fig.suptitle`, **no** top banner boxes, **no** subplot titles (`ax.set_title`), **no** in-panel prose callout boxes, and **no** figure captions drawn on the artwork canvas.
   - Mark subplots solely with bold lowercase panel letters (**`a`**, **`b`**, **`c`**, **`d`**) at top-left (`10.5 pt`, bold).
   - Write ultra-concise bilingual captions (EN above ZH: 1 short declarative title + 1 concise sentence per subpanel + 1 brief abbreviation/symbol line) exclusively to `*_caption.txt` sidecars and manuscript/HTML `<figcaption>`.

3. **Times New Roman Typography, Jet-Black Axes & Contrast**
   - **Font family**: Use **`Times New Roman`** for ALL English letters, numbers, panel letters, axes, ticks, and legends (`font.family = "serif"`, `font.serif = ["Times New Roman", "Times", "DejaVu Serif"]`, `mathtext.fontset = "stix"`), verifying zero missing-glyph warnings.
   - **Jet-black text (`#000000`)**: ALL x/y axis tick labels, axis titles, and confusion-matrix cell text MUST be pure jet-black `#000000` — **never** use colored axis labels or faded grey text, and never use overly pale confusion-matrix fills.
   - Minimum font size **`>= 6.2 pt`** (absolute floor `>= 5.0 pt` strictly in dense multi-panel statistical grids).
   - **Uniform precision & matching units**: Keep ALL `0–1` metrics, thresholds, and `Δ` values at **3 decimals (`0.XXX`)**, percentages at **1 decimal (`XX.X%`; use `<0.1%` for non-zero `<0.05%` vs `0.0%` for true zero counts)**. On `0–1` metric axes (e.g., F1), express subgroup/paired differences directly in raw 3-decimal units (`Δ +0.077`, `Δ 0.000`, `Δ −0.057`) — **never mix `pp` abbreviations onto a `0–1` axis**.
   - Avoid glyphs missing from standard fonts (e.g., use Matplotlib `marker="D"` instead of Unicode `◆` in text).

4. **Bespoke *Nature* Editorial Palette, High-Contrast Lines & Legend Discipline**
   - Use restrained, print-safe mineral/botanical hues (`NATURE_EDITORIAL` in [journal_figure_kit.py](./scripts/journal_figure_kit.py): Prussian ink `#1B365D`, steel blue `#3C5488`, glacier cyan `#4DBBD5`, viridian `#00A087`, ochre `#C89B3C`, coral `#E64B35`, dusty plum `#8E5A82`, vivid purple `#8E44AD`).
   - **Ban indistinguishable grey lines next to navy**: Use a clearly distinct hue (e.g., vivid purple `#8E44AD`) for tertiary categories (`Other mis-ID`) alongside red `#E64B35` and navy `#1B365D`.
   - **Proper graphical legends (never prose on axes)**: Never explain line colors as prose inside a colorbar/axis label (`"red X, navy Y"`). Place legends **cleanly inside each subpanel** (never floating above the top figure margin), give **every column** of a faceted row (`1×3`) its own matching legend, and for wide multi-panel rows place a **vertical colorbar on the right edge** plus a **full-width centered horizontal legend** below (never split colorbar left / legend right).
   - Never collapse candidate curves into a gray `"Others"` bucket, never diverge point color from legend swatch, and never overload one accent hue across unrelated meanings.

5. **Causal Order, High-Density Multi-Meaning Subplots & Exact Terminology**
   - Order panels left-to-right, top-to-bottom by causal derivation. Prefer **rich multi-meaning subplots** (Alluvial Sankey, equal-scale multi-view Chords + F1 rings, 6-axis Radar, Split-Violin, Raincloud + symmetric IQR `FP/scan`, Paired Joint Scatter + Marginal KDEs; see [references/nature_editorial_playbook.md](./references/nature_editorial_playbook.md)) over repetitive flat bars. Never delete a user-approved Sankey/rich subplot without explicit approval.
   - **Zero bare text tables & zero premature CT case overlays**: Never place pure-text metric tables on figure canvases (they belong in Source Data tables), and never mix CT case examples into quantitative single-model result figures (reserve case studies for multi-model comparisons after all models finish).
   - **View fairness & honest methodology**: Compare all clinical representations fairly at equal normalized scale (never show chords/errors for only one favored view, never over-split clinical views by arbitrary angles, never keep orphaned sub-experiment panels, and never mislabel single-model internal validation as 5-fold CV).
   - Never suppress upper-track x-axes in stacked/faceted panels — every subplot displays its own independent x/y ticks, tick labels, and axis titles with explicit cohort scope (`Internal val`, `External (838 scans)`).
   - Unify model-score labels as **`Conf.`** (defined as `Conf., confidence` in captions) separate from geometric **`IoU threshold`** with uniform `≥` operators. Explicitly distinguish confidence-swept AP (`AP swept`) from locked-`Conf.` operating-point metrics (`F1 / Dice at locked Conf.`). Ban cryptic abbreviations (`@`, `ref`, `pred`, `Int`, `Ext`, `C2`, `T1`, `T4`, `14v`, `Pano`, `pp`, `pat`, `frac`).

6. **Real-Data Red Line**
   - Never use AI image generation to fabricate medical images, masks, histograms, or curves. When real 3D segmentation masks exist, render genuine offscreen CPU VTK 3D surface/tube meshes (see [references/cads_3d_vtk_playbook.md](./references/cads_3d_vtk_playbook.md)).

## Default Multi-Meaning Figure Blueprint (Priority Logic)

Whenever generating publication-grade multi-panel figures (unless the user explicitly requests a simpler chart), default to **high-density multi-meaning subplots** rather than flat single-meaning bar charts:

- **Flow & Attribution**: **3-Stage Alluvial Sankey** using harmonized mineral pastel node fills (`#C5D7EA`, `#BCE6DC`, `#F4DFB0`, `#F7C3B9`, `#F2C1CB`) + bold colored borders + **100% jet-black `#000000` text** (never white text that can bleed onto white margins on thin nodes). Keep distinct scientific narratives (e.g., *Raw vs Post-Proc* vs *Confidence-Tier Decomposition*) in separate Sankeys rather than collapsing them.
- **Multi-View / Multi-Model Error Mechanisms**: **Equal-Scale Side-by-Side Chords + Outer F1 Rings** (normalized identically per 1,000 GT across all views/models; **right-edge vertical colorbar** + **centered full-width wide-spaced horizontal line legend** below; never grey next to navy — use vivid purple `#8E44AD`).
- **Multi-Metric Trade-offs**: **6-Axis Capability Radar** (3-decimal vertex triples; legend explicitly separates threshold-swept AP/CPM from locked-`Conf.` operating metrics).
- **Generalization & Gain**: **Dual-Layer FROC / PR** (95% CI bands + Internal OOF → External migration arrows + full-axis-labeled per-site inset with locked operating dots), **Multi-Criterion Strictness Curve + Shaded Gain Band** (raw 3-decimal `Δ` inside the ribbon), and **Diverging Paired `Δ` Forest** (raw 3-decimal units, zero `pp`).
- **Per-Case Heterogeneity**: **Raincloud** (half-violin + jittered dots + black IQR + white median circle; jet-black cohort labels floating cleanly in whitespace **above** waveforms with zero overlap) paired with **Symmetric Capped IQR `FP/scan`** (`Median (IQR)` only, axis strictly `≥ 0`).
- **Paired Cohort Attribution**: **Flush-Paired Grouped Stacked Bars** — place `Internal val` and `External` of the **same** threshold flush together (`0` gap, separated only by a crisp `0.6 pt` white hairline) and leave generous visual gaps **between** different thresholds.
- **Task Boundary Discipline**: Never leak downstream multi-class/subtype labels (e.g., fracture acuity `Fresh/Healing/Old/Post-op`) onto a binary detector's figures.

## Verification Gate

- For open-ended figure redesigns, render **2 side-by-side candidate gallery sheets** on frozen real data first so the user picks preferred panels before modifying production scripts.
- Run plotting scripts with `python -W error::UserWarning` (zero missing-glyph or layout warnings) and verify renderer-measured zero text/legend-to-data overlap + `len(fig.texts) == 0`.
- Visually inspect every exported 300-DPI PNG via `read_file` before concluding.
- Write accompanying HTML Results prose strictly as **scientific conclusions & statistical boundaries** (zero chart-aesthetic narration, zero copy-pasting Source Data tables, zero causal overclaiming from cross-sectional contrasts).

## References & Helper Kit

- **Specialized panels, *Nature/NEJM* workflows, maps & offline HTML**: [references/nature_editorial_playbook.md](./references/nature_editorial_playbook.md)
- **CPU VTK 3D mesh/tube rendering**: [references/cads_3d_vtk_playbook.md](./references/cads_3d_vtk_playbook.md)
- **Workflow prompt templates (only when explicitly asked)**: [references/workflow_figure_prompts.md](./references/workflow_figure_prompts.md)
- **Reusable Matplotlib helper**: [scripts/journal_figure_kit.py](./scripts/journal_figure_kit.py) (`NATURE_EDITORIAL`, `apply_journal_rc`, `style_axes`, `add_panel_letter`, `annotate_column_values`, `write_caption_sidecar`)
