# CADS-Style 3D VTK Instance Rendering & Table 1 Playbook

Reference companion to [SKILL.md](../SKILL.md) Section 8 for producing *Nature Communications* / *Nature Medicine* study-overview figures with genuine 3D instance-level anatomical surface renderings and CADS-parity cohort tables.

## 1. CPU-Only VTK Offscreen 3D Surface Rendering Recipe

Always set `os.environ["CUDA_VISIBLE_DEVICES"] = ""` before importing `vtk` when GPUs are busy.

1. **Canonical Orientation (`RAS+`)**:
   - Load every NIfTI volume through `nib.as_closest_canonical(nib.load(path))` and read physical voxel spacing `zooms = img.header.get_zooms()[:3]`.
   - Convert `(X, Y, Z)` integer label arrays to `vtkImageData` in Fortran order (`np.ascontiguousarray(arr.transpose(2, 1, 0)).ravel()`) with `SetSpacing(zx, zy, zz)`.
   - Keep focal pathology labels (e.g., fractures) at **full native resolution**; large host structures (ribs, vertebrae, muscles) can optionally be `2×` in-plane downsampled for smooth, fast CPU meshing.
2. **Smooth Per-Instance Surface & Tubular Centerline Extraction**:
   - Extract each instance ID individually with `vtkDiscreteFlyingEdges3D` (`SetValue(0, float(label_id))`).
   - Smooth voxel staircases cleanly with `vtkWindowedSincPolyDataFilter` (`NumberOfIterations=20–26`, `PassBand=0.07–0.10`, `BoundarySmoothingOff`, `FeatureEdgeSmoothingOff`, `NonManifoldSmoothingOn`, `NormalizeCoordinatesOn`), followed by `vtkPolyDataNormals` (`FeatureAngle=60`, `ConsistencyOn`, `AutoOrientNormalsOn`).
   - **Critical VTK Pitfall #1 (`ScalarVisibilityOff`)**: Always call `mapper.ScalarVisibilityOff()` before `prop.SetColor(...)` on binary/label surfaces (especially translucent grey spine/rib context shells); otherwise VTK applies its default blue/rainbow scalar lookup table instead of your chosen mineral color.
   - **3D Centerlines (`vtkTubeFilter`)**: For tubular structures (e.g., 24-rib centerlines), construct a `vtkPolyData` polyline in physical mm, run `vtkTubeFilter` (`radius=2.2–2.5 mm`, `NumberOfSides=14`, `CappingOn()`), and render inside a translucent (`opacity=0.14–0.58`) mineral-grey host shell.
3. **Matte Scientific 3-Point Studio Lighting (Pure `#FFFFFF` Background)**:
   - Configure `vtkRenderWindow` with `SetOffScreenRendering(1)`, `SetMultiSamples(4)`, `SetAlphaBitPlanes(1)`, and `vtkRenderer` with `SetBackground(1, 1, 1)`, `SetUseDepthPeeling(1)`, `AutomaticLightCreationOff()`.
   - Add three camera lights: Key `(-0.55, 0.70, 1.0)` intensity `0.88`; Fill `(0.85, -0.25, 0.65)` intensity `0.45`; Rim `(0.0, 0.95, -0.75)` intensity `0.32`.
   - Material properties: velvety matte bone/tissue (`ambient=0.24–0.28`, `diffuse=0.72–0.76`, `specular=0.14–0.24`, `specular_power=22–28`, `SetInterpolationToPhong()`). Avoid high specular (`>0.30`) that looks like shiny plastic.
4. **Canonical Radiological Camera, Clipping Guard & Exact Physical `mm` Scale Bar**:
   - Anterior radiological view (`RAS+`: `+X` Right appears on viewer Left, `+Z` Superior UP): place camera at `+Y` looking toward `-Y` with `SetViewUp(0, 0, 1)` and `SetParallelProjection(True)`. Rotate `±14–16°` obliquely toward the pathology side to reveal 3D curvature.
   - **Critical VTK Pitfall #2 (`ResetCameraClippingRange`)**: Always call `ren.ResetCameraClippingRange()` immediately after setting `SetFocalPoint`, `SetPosition`, and `SetParallelScale`; without it, VTK's default near/far planes silently slice off front/back rib arcs. For localized vascular/aortic masks (e.g., TotalSegmentator vessels), compute tight bounds from the target vessel polydata (`span * 1.15`) rather than the full spine/pelvis bounds.
   - Exact physical scale bar under parallel projection: if `half_h_mm = cam.GetParallelScale()` and output image height is `H_px`, then a `L_mm` scale bar has exact width `L_mm / (2.0 * half_h_mm) * H_px` pixels. Place it over a subtle opaque white pill inside the frame margin with generous right padding so text never clips the border.
5. **Hero + 2×2 Composition (Never 5 Equal Flat Thumbnails)**:
   - Give the primary multi-instance 3D view (`~44 × 44 mm`) dominant visual weight beside a `2×2` companion grid (`~20 × 20 mm` each: e.g., Axial CT, Zoomed 3D pathology with `mm` scale bar, 3D Spine/Vertebrae, 3D Posterior Muscles).

## 2. Cohesive *Nature* Mineral Palette & Color-Role Exclusivity

| Role | Hex | Strict Usage Rule |
|---|---|---|
| Primary print ink / frames | `#14191F` | High-contrast body ink (zero washed-out grey), `1.15–1.25 pt` solid primary frames, `0°/90°` straight arrows |
| Deep petrol | `#28565B` | Left-edge architectural spine accent stripe, public dev cohorts, primary M1/M2 highlights, old fractures |
| Mineral steel | `#3E6280` / `#537692` | Active modeling stream frames, dev site markers, histograms, postoperative class |
| Muted sage | `#9BB3A5` | Secondary split bars, healing class, alternating ribs/vertebrae |
| Warm sand | `#D6C29D` | 3D muscle groups, alternating ribs |
| **Coral (Exclusive)** | `#C8503E` / `#A63A2A` | **EXCLUSIVELY** acute pathology, 3D fracture instances & fracture saliency |
| **External Violet (Exclusive)** | `#6E5A94` / `#5B4684` | **EXCLUSIVELY** blind external lock (map/bar/spacing diamonds) & hold-out dashed frames |
| Structural framing | `#FFFFFF` fill + solid vs dashed (`--`) | Pure `#FFFFFF` sharp-cornered boxes; bold solid frames (`1.15–1.25 pt`) for included/completed spines; crisp dashed (`--`) frames for exclusions, hold-outs, and prototype/planned modules |

## 3. CADS 11-Column Cohort Characteristics Table 1 Schema

Group rows with subtle section subheaders (`A. Blinded external evaluation` / `B. Internal development — Clinical cohorts` / `C. Internal development — Public collections` / `Total`) using these exact 11 columns:
1. `Data Source` (clickable official URL for public sets; `*` for blind external)
2. `Unique CTs (Rib / +Frac-only)`
3. `Fracture CTs (Lesions)`
4. `Annotated Structures`
5. `Annotation Method`
6. `Centers`
7. `Countries (ISO)` (verified by primary-publication acquisition hospitals; multinational sets at consortium level)
8. `Contrast / Protocol` (disclose `"Unrecorded / clinical routine"` honestly rather than inventing)
9. `Slice Spacing, median [IQR] (mm)` (explicitly NIfTI `pixdim[3]`, distinct from DICOM `SliceThickness`)
10. `Split Role`
11. `Access / License`

## 4. 1:1 Physical Millimeter Editorial Vector Workflow (`0..183 × 0..247 mm`)

For complex end-to-end architecture figures combining flat-vector graphics (radiologists, snowball stacks, U-Net / YOLO pyramids, desktop workstation monitors, minimalist mascot) with embedded real 300-DPI CT/3D/2D images and quantitative mini-plots:
1. Create a full-page master vector axes `ax = fig.add_axes([0, 0, 1, 1])` with `xlim=(0, 183)`, `ylim=(0, 247)`, `aspect="equal"` so circles, arcs, and icons are 100% distortion-free in physical millimeters.
2. Embed real images and mini Matplotlib plots deterministically via `fig.add_axes([x_mm/183, y_mm/247, w_mm/183, h_mm/247], zorder=11)`.
3. Keep all connecting lines strictly `0° / 90°` orthogonal (`solid_joinstyle="miter"`), route band-to-band connectors through open whitespace gaps (never crossing text or legend pills), and verify `min_pt ≥ 6.2 pt`, zero stray strokes, and zero border clipping on the 300-DPI PNG via `read_file`.
