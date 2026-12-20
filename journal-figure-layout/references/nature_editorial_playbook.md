# Nature / NEJM Editorial & Specialized Figure Playbook

Load this reference when building specialized statistical panels, overview/architecture workflows, world maps, or standalone offline HTML briefings.

---

## 1. High-Density Multi-Meaning Statistical Subplot Catalog

Prefer multi-layered subplots that communicate complementary mechanisms inside a single clean panel rather than flat, low-information bar charts:

- **3-Stage Alluvial Sankey Diagram (`Centers → Views/Models/Tiers → 1-to-1 Outcomes`)**:
  - Routes external hospital scan/GT counts → imaging representations, pipeline arms (`Raw` vs `3D-NMS`), or nested locked confidence tiers → exhaustive 1-to-1 outcomes (`Detected TP`, `Duplicate FP`, `Other FP`, `Missed FN`) with per-flow counts/shares annotated cleanly on ribbons.
  - **Legibility rule**: Use **harmonized mineral pastel node fills** (`#C5D7EA`, `#BCE6DC`, `#F4DFB0`, `#F7C3B9`, `#F2C1CB`) with bold colored borders and **100% pure jet-black `#000000` text** (never white text that spills onto white margins on narrow nodes); keep distinct narratives (e.g., before-vs-after NMS vs confidence-tier flow) in separate Sankeys rather than forcing a destructive merge; never replace a user-approved Sankey with a plain bar chart.
- **Unbiased Multi-Column 24-Rib Mis-ID Chord + Per-Rib F1 Ring Comparison (`MIP | Panorama | CPR`)**:
  - Plot ALL views side-by-side (never single-view favoritism!) with chord widths/alphas normalized identically **per 1,000 GT** against one global maximum rate across all views, surrounded by each view's per-rib F1 ring on one shared color scale (verify zero values fall below `vmin` / silent clipping).
  - **Mandatory layout**: Place the **F1 colorbar vertically along the right edge** (height-aligned with the rings, clean label `"Per-rib Mask F1"` with ZERO color prose on the axis), and place a **single full-width centered horizontal line legend** below with wide spacing (`columnspacing ≥ 2.4`, `handlelength ≥ 2.2`) showing `L↔R swap` (red `#E64B35`), `Adjacent ±1` (deep navy `#1B365D`), and `Other mis-ID` (**vivid purple `#8E44AD`** — never grey, which blends into navy). Never split colorbar left / legend right.
- **6-Axis Multi-Metric Capability Radar**:
  - Overlay all representations across `Box AP50`, `Mask AP50*`, `Mask F1*`, `Mask AP75`, `Matched Dice`, and `All-rib Dice` with crisp black 3-decimal vertex triples (`A|B|C`) and an in-panel legend explicitly stating `AP swept; F1/Dice at locked Conf.`.
- **Compact `1×K` Multi-Center PR Row + Vertically Aligned `1×K` Pure-Graphical Forest Row**:
  - Top row (`1×3` PR): combine `Internal val` (dashed) + all External centers + `External Pooled` across all views with locked-`Conf.` markers and self-contained in-panel `Mask AP50` legends.
  - Bottom row (`1×3` Forest): vertically aligned pure-graphical multi-center `Macro F1` (`●` Site / `◆` Pooled with 2,000-replicate patient-clustered 95% CIs) + `Mask AP50` (`□`), with **matching spacious in-panel legends in every column** and **zero bare text tables**.
- **Split-Violin Subgroup Distribution (e.g., Thin vs Thick NIfTI `pixdim[3]` z-spacing)**:
  - Face-to-face half-violins across views with white median bars and top `Δ` values strictly in **raw 3-decimal y-axis units** (`Δ +0.077`, `Δ 0.000`, `Δ −0.057`, neutral charcoal for `0.000` — zero `pp` abbreviations!).
- **Multi-IoU Strictness AP Decay Curve (`IoU ≥ 0.200–0.900`)**:
  - Confidence-swept `Mask AP` across 6 IoU thresholds marking `0.500*` and `0.750` (terminate vertical reference lines cleanly below top text labels `ymax ≈ 0.93`; omit redundant colliding tick labels while plotting all data points on the curve).
- **Raincloud + Symmetric Capped IQR Error-Bar `FP/scan`**:
  - Pair half-violin density + jittered per-scan dots + black IQR bar + white median circle + pooled reference line (left; **pure jet-black `#000000` cohort labels placed cleanly in whitespace ABOVE each waveform with zero overlap**) with symmetric capped IQR `Median (IQR)` `FP/scan` error bars (right; strictly `≥ 0` axis, never ambiguous half-bars/dashed lines, keep Median-only without redundant Mean markers).
- **Flush-Paired Dual-Cohort Grouped Stacked Attribution Bars**:
  - When comparing `Internal val` vs `External` across multiple IoU thresholds (`TP / Duplicate FP / vivid purple Other FP / Missed FN` + aligned `Sens.` & `Dup` columns), place `Internal val` and `External` of the **same IoU flush together with zero vertical gap** (separated only by a crisp `0.6 pt` white hairline) and leave generous visual gaps **between different IoU thresholds**.
- **Dual-Layer FROC + Cutoff Migration + Full-Info Per-Center Inset**:
  - Combine pooled `Raw vs Post-Proc` 95% CI FROC bands + `Internal val` reference + Internal OOF (open) → External (solid) migration arrows across locked cutoffs, paired with a full-info per-center inset carrying explicit x/y axis labels, locked operating-point markers, and `External Pooled`.
- **Paired Per-Scan Joint Scatter + Marginal KDEs**:
  - Diagonal parity line + `±0.100` band, modest-sized per-site median diamonds with IQR crosshairs (never oversized!), marginal KDEs on top & right, legend cleanly nested in the empty upper-right corner cell, and exact strict win + tie count (`CPR > MIP: 474 (56.6%, 0 ties)` + `Spearman ρ`).
- **Paired Difference (`Δ`) Forest Plots**: Encode sign and hierarchy orthogonally — **color** encodes 95% CI direction (`Δ > 0` coral `#E64B35`; `Δ < 0` steel-blue `#3C5488`; `CI spans 0` neutral slate `#63707E`), **shape** encodes hierarchy (`●` Site vs `◆` Pooled, using Matplotlib `marker="D"`), with one shared single-line legend.
- **Multi-Threshold Confusion Matrices & Orthogonal Count Bars**:
  - Render confusion matrices as **full-size true 1:1 squares (`set_aspect("equal")`)** in compact grids (e.g., `3×2`) with rich editorial fills and **jet-black `#000000` text** (never pale washed-out fills or grey text).
  - Keep confusion matrices and stacked count bars **orthogonal and non-redundant** (CM fixes primary `IoU` across `Conf.` levels; stacked bar fixes `Conf.` across `IoU` levels) and always include `FN` alongside `TP`/`FP`.
- **Multi-Series Point Annotations & Slice-Spacing Histograms**: Resolve vertical stacking around error-bar caps (`annotate_column_values` in `scripts/journal_figure_kit.py`); pair slice-spacing distributions with marginal histograms sharing the x-axis.

---

## 1B. Anti-Pitfall Checklist (Recurring Mistakes to Never Repeat)

1. **Font & Ink**: Always `Times New Roman` for all Latin letters/numbers; ALWAYS `#000000` jet-black for all axis labels/ticks and CM text (zero colored axis labels, zero faded grey text).
2. **No Grey vs Navy Collision**: Never draw grey lines alongside navy lines; use vivid purple `#8E44AD` + proper graphical line legend (never write `"red X, navy Y, gray Z"` prose on an axis).
3. **No Left/Right Split Under Multi-Panel Rows**: Place colorbars vertically on the right side and wide-spaced horizontal legends centered full-width underneath.
4. **No Unit Mismatch (`pp` on `0–1` plots) & Uniform Decimals**: `0.XXX` (3 decimals) for all `0–1` scores/thresholds/deltas (`Δ +0.077`), `XX.X%` (1 decimal) for percentages (`<0.1%` for non-zero `<0.05%` vs `0.0%` for true zero).
5. **No Cryptic Abbreviations**: Spell out `Internal val`, `External`, `Center 2*`, `Panorama`, `Median` in full; label `Internal val` or `External` explicitly on every subplot.
6. **No Bare Tables or Premature Case Overlays**: Never embed raw text metric tables inside figures, and never mix CT case overlays into quantitative single-model result figures.
7. **No Fabricated CV, Orphaned Panels, or View Favoritism**: Never show 5-fold CV for a single trained model; never keep orphaned sub-experiment panels (`Side prior`); never show error chords for only one view while hiding others.
8. **Pure Scientific Conclusions in HTML Results + Rigorous Statistical Prose**: Results prose states scientific findings and mechanisms ONLY (never narrating chart aesthetics or copying Table 2); distinguish reconstructed `pixdim[3]` z-spacing from acquisition slice thickness without overclaiming causality; distinguish GT-denominator `Exact ID` from `Macro F1`; document exact strict wins vs ties, 2,000-replicate patient-clustered 95% CIs, and upstream centerline/eligibility provenance; enforce hostile first-principles Codex (`gpt-6.3-astra`) audits (never accept rubber-stamp reviews).

---

## 2. Authoritative *Nature / NEJM* Overview & Architecture Figures

- **Bold-Frame Print Aesthetic (Zero AI-Infographic Fluff)**: Ban fluffy pastel rounded bubbles, diagonal/curved arrows, washed-out grey footnotes, and cryptic abbreviations (`NL`, `PT`, `DE`, `US`, `CA`, `GT`, `QC`, `Postop`, `frac`, `med.`, `pat.`).
- **Frame & Routing Grammar**:
  - Use pure `#FFFFFF` sharp-cornered boxes with bold near-black solid frames (`1.15–1.25 pt`, `#14191F`) + deep petrol left-edge accent stripes (`#28565B`) for primary included spines.
  - Use crisp dashed (`--`) side-branch frames for exclusions, hold-outs, and planned/prototype modules.
  - Connect exclusively with **`0° / 90°` orthogonal straight arrows** (merge parallel sources on horizontal bus bars without crossing text).
- **Graphic-First 1:1 Physical-mm Vector Canvas (`0..183 × 0..247 mm`)**: Keep editorial vector icons/schematics undistorted alongside embedded 300-DPI real data; depict clinical viewers with multi-view grids (e.g., 3D + 2×2 Axial/MIP/Panorama/CPR) rather than a single view.
- **Honest Maturity & Estimand Badges**: Explicitly badge `Completed` / `Active` / `Prototype` / `Planned` / `Illustrative` components and match statistical labels to exact estimands (e.g., `Count ratio` for NB2 count models, never `Risk ratio`).

---

## 3. Restrained Scientific Cartography

- Use Natural Earth 110m vector coastlines on pale mineral-grey land with **strictly area-proportional translucent circles** (never double-encode choropleth + circles).
- Add a dedicated regional inset (e.g., Western Europe) when sites cluster, use `0° / 90°` square-elbow callout leaders with full plain-English country names, keep pins at country level for hospital de-identification, and pair with an aligned right-hand bar table keeping multinational consortia in their own row.

---

## 4. Single Canonical Offline HTML Report Standard

When delivering web briefings alongside publication figures:
- Consolidate into **one self-contained offline HTML file** (base64-embedded 300 DPI PNGs, click-to-zoom lightbox, SHA-256 source-file `<meta>` hashes, zero external CDN).
- Follow *Nature* article structure (`Summary → Results [internal validation leading] → Source Data Tables → Discussion / Limitations / Exploratory Arms → Methods → Nomenclature`) with sequential `Fig. 1–N` and `Table 1–M` (never `Table 0A/0B`).
- Archive obsolete plots out of active run directories so only canonical figures and the single HTML report remain.
