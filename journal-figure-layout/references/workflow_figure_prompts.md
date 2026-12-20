# Hybrid *Nature* Workflow Figure Prompt Templates

Use these verified templates when scaffolding a publication-grade *Nature* / *Nature Medicine* study-overview or workflow figure (`Fig. 1`) that combines **100% real local data rendering** with **Nano Banana flat editorial action icons**.

---

## 1. Master Prompt Template (Chinese, Copy-Paste Ready)

```markdown
请为我们的研究【填入研究主题，例如：多中心胸部 CT 椎体骨密度与椎旁肌对肋骨骨折负荷影响】设计并生成一张符合 *Nature* / *Nature Medicine* 投稿标准的 `Fig. 1` 科研总流程图（横跨双栏 `183 × 247 mm`，300 DPI PNG + Type-42 PDF + 可编辑矢量 SVG + 中英双语精炼图注）。

### 核心原则（真实数据红线 + 形象动作组件）
1. **严格禁止 AI 捏造医学影像与数据**：所有影像切片、分割标签叠加、3D 内缩轮廓、双窗分布、直方图、病例对比均必须用 Python 从本地真实数据确定性渲染，不得用文生图伪造医学影像或假曲线。
   - 数据路径与关键样本：【填入真实数据路径/代表病例 ID，如 `RibFrac493` vs `RibFrac575`，或先由你从本地筛选高/低表型典型公开病例与我确认】
   - 方向与物理校验：必须按仿射矩阵统一转为标准放射学方位（`RAS+`），在代码中加入方位断言校验，标注真实物理比例尺（如 `20 mm / 30 mm / 50 mm`），对比病例保持完全一致的窗宽窗位和视野（FOV）。
   - 矢状面/3D ROI 校验：展示内缩后的 3D 核心 ROI 时，直接叠加真实三维核心轮廓并标注最大核心轴位层面，避免画横穿邻近解剖结构的误导性边界线。
2. **用 Nano Banana (`image-generator`) 生成非数据动作小图标**：
   - 仅用于非数据动作/流程概念（如多中心医院、公开影像数据库、CT 扫描仪、去重漏斗、质控盾牌等），统一 *Nature* 矿物低饱和扁平学术插画风，纯白背景，**禁止任何文字、阴影、无关解剖器官**（如胸科研究严禁出现脑部切片）。
   - 生成后必须逐张 `read_file` 目视检查，采用**边界泛洪透明抠图（flood-fill alpha matting，保护图标内部白色）**并紧裁白边，再用 `OffsetImage` / `AnnotationBbox` 等比嵌入 Matplotlib 画布，绝不拉伸变形。
3. **画布简洁清晰、零晦涩灰字与统计行话**：
   - 禁止在图上放浅灰色看不清的辅助标签、灰色方块方向标注（`A/P/S/Up/Mid/Low`）或晦涩缩写（如 `NB2`、`BH-FDR`、`LOCO`、`HC3`、`OOF`、`FOV`、`CSA`、`M1/M2`）。
   - 所有可读文字使用深墨蓝/深炭黑与简洁英文大白话（如 `Muscle fat`、`Muscle area`、`Nonlinear bone–fracture curve`），影像上的 `R / L` 与比例尺使用纯白配极细深色描边（`patheffects.withStroke`），确保在深黑空气与高亮骨骼上都清晰可读。
   - 严禁图上总标题（`fig.suptitle`）和长段落散文框，仅用粗体小写字母 `a–f` 编号，全图最小字号 `≥ 5.0 pt`。

### 推荐自上而下 4 层版式（按需增减）
- **第 1 层（Panel a）**：多中心队列来源、最薄层去重、质控流转与对照臂（Nano Banana 图标 + 简洁大白话卡片，只写核心人数，不剧透统计结果）。
- **第 2 层（Panels b–d）**：核心真实标签/定量方法演示（真实局部切片 + 真实三维内缩核心轮廓/双窗分类 + 真实体素分布直方图/三维 MIP 叠加，绝不画假示意图）。
- **第 3 层（Panel e）**：2 例高/低表型真实公开病例左右对照（同层厚、同窗宽窗位、同视野，下方紧贴真实定量指标对比条）。
- **第 4 层（Panel f）**：下游统计与验证路线图（3–4 张精简卡片指向 `Figs. 2–4`，配迷你趋势小图，用大白话写清每一步在检验什么，不剧透最终数值）。

### 交付与审查要求
1. 细节不确定的地方（如代表病例选择、标签对应颜色、队列命名口径）**先和我对齐确认**，再动手出图。
2. 输出可复现的纯 Python 脚本 + `PNG / Type-42 PDF / SVG` + 中英双语图注（EN 在上、ZH 在下，总长 `< 3,200` 字符）。
3. 完成后逐项目视检查 + 经 Codex ARIS 严格审图与 `pytest -p no:dash -W error::UserWarning` 全通后再交付。
```

---

## 2. Nano Banana Action Icon Prompt Template (English)

Use with `image-generator` for each non-data workflow concept (keeping all icons style-locked in one palette):

```text
Minimalist flat scientific editorial vector icon for a Nature Medicine journal workflow diagram,
depicting [CONCEPT, e.g., a clean modern medical CT scanner gantry / a sleek laboratory funnel
filtering stacked geometric scan plates into one highlight plate / a thoracic vertebral segment
with a small teal verification checkmark shield].
Style: clean crisp 2D flat editorial illustration with refined Prussian navy (#1B365D),
steel blue (#3C5488), botanical teal (#00A087), and subtle glacier cyan (#4DBBD5) accents.
Pure solid flat white background (#FFFFFF).
Strictly NO text, NO letters, NO numbers, NO labels, NO drop shadows, NO gradients, NO borders,
NO frame, NO brain, NO skull, NO unrelated organs. Centered with generous white margin.
```

---

## 3. Border Flood-Fill Alpha-Matting & `OffsetImage` Recipe (Python)

Always remove only **exterior** white background via BFS flood-fill from image borders (so white interiors inside hospitals, CT bores, or checkmarks remain crisp opaque white):

```python
from collections import deque
import numpy as np
from PIL import Image
from matplotlib.offsetbox import AnnotationBbox, OffsetImage

def floodfill_alpha_trim(src_path, dst_path, thresh=244, pad=4):
    im = Image.open(src_path).convert("RGBA")
    arr = np.array(im)
    h, w, _ = arr.shape
    is_bg = (arr[..., 0] >= thresh) & (arr[..., 1] >= thresh) & (arr[..., 2] >= thresh)
    visited = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if is_bg[y, x] and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if is_bg[y, x] and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_bg[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))
    arr[visited, 3] = 0
    ys, xs = np.where(arr[..., 3] > 0)
    y0, y1 = max(0, ys.min() - pad), min(h, ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(w, xs.max() + pad + 1)
    Image.fromarray(arr[y0:y1, x0:x1]).save(dst_path)

def place_icon(ax, png_path, cx, cy, target_h_px=72.0, zorder=7):
    arr = np.asarray(Image.open(png_path).convert("RGBA"))
    zoom = float(target_h_px) / float(arr.shape[0]) * (72.0 / 300.0)
    ab = AnnotationBbox(
        OffsetImage(arr, zoom=zoom, interpolation="lanczos"),
        (cx, cy), frameon=False, pad=0.0, zorder=zorder,
    )
    ax.add_artist(ab)
```
