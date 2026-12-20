# -*- coding: utf-8 -*-
"""Reusable Nature / CCF-A journal figure layout & sidecar caption kit."""
from __future__ import annotations

from pathlib import Path
from typing import Callable

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NATURE_EDITORIAL = {
    "prussian": "#1B365D",
    "steel": "#3C5488",
    "cyan": "#4DBBD5",
    "viridian": "#00A087",
    "ochre": "#C89B3C",
    "coral": "#E64B35",
    "plum": "#8E5A82",
    "graphite": "#63707E",
    "petrol": "#28565B",
    "violet": "#6E5A94",
    "ink": "#14191F",
    "grid": "#E2E6EA",
}

# Retained for backward compatibility with existing scripts.
OKABE_ITO = {
    "blue": "#0072B2",
    "vermilion": "#D55E00",
    "teal": "#009E73",
    "purple": "#CC79A7",
    "amber": "#E69F00",
    "sky": "#56B4E9",
    "ink": "#14191F",
    "gray": "#63707E",
    "grid": "#E2E6EA",
}

DOUBLE_COL_WIDTH_IN = 7.205  # 183 mm
SINGLE_COL_WIDTH_IN = 3.504  # 89 mm


def apply_journal_rc(sans_serif: bool = False) -> None:
    """Configure Nature/CCF-A publication typography (2-tier weight), spines, and vector defaults."""
    rc = {
        "axes.unicode_minus": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "text.color": NATURE_EDITORIAL["ink"],
        "axes.labelcolor": NATURE_EDITORIAL["ink"],
        "axes.labelweight": "normal",
        "axes.titleweight": "bold",
        "xtick.color": NATURE_EDITORIAL["ink"],
        "ytick.color": NATURE_EDITORIAL["ink"],
        "axes.edgecolor": NATURE_EDITORIAL["ink"],
        "axes.linewidth": 0.9,
        "xtick.major.width": 0.85,
        "ytick.major.width": 0.85,
        "xtick.major.size": 3.5,
        "ytick.major.size": 3.5,
        "font.size": 8.0,
        "axes.labelsize": 8.0,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
        "legend.fontsize": 7.2,
        "legend.frameon": False,
        "grid.color": NATURE_EDITORIAL["grid"],
        "grid.linewidth": 0.6,
        "grid.linestyle": "--",
    }
    if sans_serif:
        rc["font.family"] = "sans-serif"
        rc["font.sans-serif"] = ["Arial", "Helvetica", "Microsoft YaHei", "DejaVu Sans"]
    else:
        rc["font.family"] = "serif"
        rc["font.serif"] = ["Times New Roman", "SimSun", "Microsoft YaHei", "DejaVu Serif"]
    plt.rcParams.update(rc)


def style_axes(ax, grid_axis: str = "both") -> None:
    """Hide top/right spines and apply subtle grid with regular-weight tick labels."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, axis=grid_axis, alpha=0.65, zorder=0)
    for lbl in ax.get_xticklabels() + ax.get_yticklabels():
        lbl.set_fontweight("normal")


def add_panel_letter(ax, letter: str, x: float = -0.11, y: float = 1.03, va: str = "bottom") -> None:
    """Add bold lowercase panel label (a, b, c, d) with no subplot title text."""
    ax.text(
        x, y, letter, transform=ax.transAxes,
        fontsize=10.5, fontweight="bold", ha="left", va=va,
        color=NATURE_EDITORIAL["ink"], zorder=10,
    )


def write_caption_sidecar(
    caption_path: Path,
    lead_en: str,
    body_en: str,
    lead_zh: str = "",
    body_zh: str = "",
) -> Path:
    """Write a concise bilingual (EN-above-ZH) *_caption.txt sidecar for caption-free artwork."""
    caption_path = Path(caption_path)
    caption_path.parent.mkdir(parents=True, exist_ok=True)
    blocks = [f"{lead_en.strip()}\n{body_en.strip()}"]
    if lead_zh.strip() or body_zh.strip():
        blocks.append(f"{lead_zh.strip()}\n{body_zh.strip()}".strip())
    caption_path.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")
    return caption_path


def annotate_column_values(
    ax,
    items_list: list[tuple],
    y_lo_ax: float,
    y_hi_ax: float,
    color_of: Callable[[str], str],
    fmt_label: Callable[[tuple], str] | None = None,
) -> None:
    """Place 1..3 colored numeric labels at one x-column without overlapping markers, error bars, or peers.

    Each item is (series_key, x_val, mean_val, is_live, ep_max, is_locked, sd_val).
    """
    span = max(1e-6, y_hi_ax - y_lo_ax)
    items_asc = sorted(items_list, key=lambda t: t[2])
    n_it = len(items_asc)
    placements: list[tuple[tuple, float, str, bool]] = []
    if n_it == 1:
        it = items_asc[0]
        placements.append((it, it[2] + it[6] + 0.046 * span, "bottom", False))
    elif n_it == 2:
        lo_it, hi_it = items_asc[0], items_asc[1]
        placements.append((lo_it, lo_it[2] - lo_it[6] - 0.046 * span, "top", False))
        placements.append((hi_it, hi_it[2] + hi_it[6] + 0.046 * span, "bottom", False))
    else:
        lo_it, mid_it, hi_it = items_asc[0], items_asc[1], items_asc[2]
        y_lo_lbl = lo_it[2] - lo_it[6] - 0.046 * span
        y_mid_lbl = max(mid_it[2] + mid_it[6] + 0.042 * span, hi_it[2] + hi_it[6] + 0.038 * span)
        y_hi_lbl = y_mid_lbl + 0.078 * span
        placements.append((lo_it, y_lo_lbl, "top", False))
        placements.append((mid_it, y_mid_lbl, "bottom", True))
        placements.append((hi_it, y_hi_lbl, "bottom", True))

    for it, y_txt, va, use_arrow in placements:
        key, xv, mv, is_lv, ep_max, is_lk, _sd = it
        col = color_of(key)
        if fmt_label is not None:
            txt = fmt_label(it)
        else:
            txt = f"{mv:.4f} (r{ep_max})" if is_lv else (f"{mv:.4f}*" if is_lk else f"{mv:.4f}")
        ax.annotate(
            txt, xy=(xv, mv), xytext=(xv, y_txt), textcoords="data",
            ha="center", va=va, fontsize=6.2, fontweight="normal", color=col,
            bbox=dict(boxstyle="round,pad=0.10", fc="#FFFFFF", ec=(col if is_lk else "none"),
                      lw=(0.65 if is_lk else 0.0), alpha=0.90),
            arrowprops=(dict(arrowstyle="-", color=col, lw=0.45, alpha=0.65) if use_arrow else None),
            zorder=8,
        )


def _wrap_to_pixel_width(
    fig,
    renderer,
    text: str,
    max_px: float,
    fontsize: float,
    fontweight: str = "normal",
) -> list[str]:
    """Greedily wrap proportional-font text to exact rendered pixel width."""
    words = text.strip().split()
    if not words:
        return []
    lines: list[str] = []
    cur = words[0]
    probe = fig.text(0.0, 0.0, "", fontsize=fontsize, fontweight=fontweight, alpha=0.0)
    try:
        for w in words[1:]:
            cand = f"{cur} {w}"
            probe.set_text(cand)
            if probe.get_window_extent(renderer=renderer).width <= max_px:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    finally:
        probe.remove()
    return lines


def draw_width_matched_caption(
    fig,
    lead_in: str,
    body: str,
    caption_path: Path | None = None,
    x_left: float = 0.032,
    x_right: float = 0.975,
    y_top: float = 0.175,
    lead_fs: float = 6.6,
    body_fs: float = 6.0,
) -> None:
    """Legacy helper for on-canvas captions; prefer caption-free artwork + write_caption_sidecar()."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w_px, fig_h_px = fig.get_size_inches() * fig.dpi
    max_px = max(100.0, (x_right - x_left) * fig_w_px)

    lead_lines = _wrap_to_pixel_width(fig, renderer, lead_in, max_px, lead_fs, fontweight="bold")
    body_lines = _wrap_to_pixel_width(fig, renderer, body, max_px, body_fs, fontweight="normal")

    t_lead = fig.text(
        x_left, y_top, "\n".join(lead_lines),
        ha="left", va="top", fontsize=lead_fs, fontweight="bold",
        color=NATURE_EDITORIAL["ink"], linespacing=1.24,
    )
    fig.canvas.draw()
    lead_h_frac = t_lead.get_window_extent(renderer=renderer).height / max(1.0, fig_h_px)
    gap_frac = 0.0055
    fig.text(
        x_left, y_top - lead_h_frac - gap_frac, "\n".join(body_lines),
        ha="left", va="top", fontsize=body_fs, fontweight="normal",
        color=NATURE_EDITORIAL["ink"], linespacing=1.26,
    )

    if caption_path is not None:
        try:
            write_caption_sidecar(caption_path, lead_in, body)
        except OSError:
            pass
