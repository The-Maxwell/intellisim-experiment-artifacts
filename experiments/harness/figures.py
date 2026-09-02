"""Article figure rendering (harness spec §8).

The figure inventory (numbering, content, target sections) lives in
article/00-article-outline.md §4 — one function per data figure is added here
per experiment during Phases 2–4. This module currently provides the shared
article-grade style and the deterministic-rebuild entry point.
"""

from __future__ import annotations

import argparse
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# Okabe–Ito colorblind-safe palette with FIXED semantic assignments (spec §8):
COLOR_INTELLISIM = "#0072B2"  # blue
COLOR_NETLOGO = "#E69F00"     # orange
COLOR_REFERENCE = "#000000"   # analytic/hand-calc: black (dashed)
COLOR_BAND = "#DDDDDD"        # pass-bands: light shaded regions

MM = 1 / 25.4
SINGLE_COL_W = 90 * MM
DOUBLE_COL_W = 190 * MM


def style() -> None:
    """Apply the shared article-grade matplotlib style (call before plotting)."""
    plt.rcParams.update({
        "figure.dpi": 100,
        "savefig.dpi": 300,
        "pdf.fonttype": 42,  # embed fonts (TrueType) in PDFs
        "ps.fonttype": 42,
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.titlesize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.constrained_layout.use": True,
    })


def save(fig, out_dir, basename: str) -> None:
    """Save PDF (submission) + 300-dpi PNG (draft) with the same basename."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_dir / f"{basename}.pdf")
    fig.savefig(out_dir / f"{basename}.png")
    plt.close(fig)


# Figure functions (fig_m1_..., fig_m2_expa_timing, ...) are added per
# experiment in Phases 2–4; each takes tidy CSVs from results/<exp>/raw/ and
# writes to results/<exp>/figures/ deterministically (fixed rng seed for any
# jitter). `--all` rebuilds every registered figure from disk (Phase-4 gate).
FIGURES: dict[str, callable] = {}


def main() -> int:
    ap = argparse.ArgumentParser(description="Rebuild article figures from raw data")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("names", nargs="*")
    args = ap.parse_args()
    names = list(FIGURES) if args.all else args.names
    if not names:
        print("no figures registered yet (added per experiment in Phases 2-4)")
        return 0
    style()
    for n in names:
        FIGURES[n]()
        print(f"rendered {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
