from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
import pandas as pd
from matplotlib import font_manager
from plotnine import (
    aes,
    element_blank,
    element_line,
    element_rect,
    element_text,
    geom_line,
    geom_point,
    ggplot,
    labs,
    scale_color_manual,
    scale_shape_manual,
    theme,
    theme_bw,
)
# -----------------------------------------------------------------------------
# Typography
# -----------------------------------------------------------------------------
# Register Roboto with Matplotlib; this requires installation if missing in windows
roboto = Path(
    r"C:\Users\Michael Getz\AppData\Local\Microsoft\Windows\Fonts"
    r"\Roboto-VariableFont_wdth,wght.ttf"
)
font_manager.fontManager.addfont(str(roboto))

FONT_FAMILY = "Roboto"

mpl.rcParams.update({
    "font.family": FONT_FAMILY,
    "font.size": 8,
    "svg.fonttype": "none",  # Keep SVG text as text
    "pdf.fonttype": 42,      # TrueType text in PDF
    "ps.fonttype": 42,
})

# -----------------------------------------------------------------------------
# Figure palette
# -----------------------------------------------------------------------------
# Canonical framework colors from the project:
#   CC3D      = light purple
#   Morpheus  = dark purple
#   Artistoo  = light blue
FRAMEWORK_COLORS = {
    "cc3d": "#E4C1F9",
    "CC3D": "#E4C1F9",
    "Morpheus": "#360568",
    "Artistoo": "#84B8E0",
}

# Preserve the marker identities used by the original script.
FRAMEWORK_SHAPES = {
    "Morpheus": "o",
    "Artistoo": "s",
    "CC3D": "*",
}

TEXT_SIZE = 8
TICK_SIZE = 6

mytheme = (
    theme_bw()
    + theme(
        panel_grid=element_blank(),
        text=element_text(family=FONT_FAMILY, size=TEXT_SIZE, color="black"),
        axis_title_x=element_text(family=FONT_FAMILY, size=TEXT_SIZE, color="black"),
        axis_title_y=element_text(family=FONT_FAMILY, size=TEXT_SIZE, color="black"),
        axis_text_x=element_text(family=FONT_FAMILY, size=TICK_SIZE, color="black"),
        axis_text_y=element_text(family=FONT_FAMILY, size=TICK_SIZE, color="black"),
        plot_title=element_text(family=FONT_FAMILY, size=TEXT_SIZE, color="black"),
        plot_background=element_rect(fill="none", color="none"),
        panel_background=element_rect(fill="white", color="none"),
        panel_border=element_rect(color="black", fill="none", size=0.2),
        axis_ticks=element_line(color="black", size=0.2),
        legend_text=element_text(family=FONT_FAMILY, size=TICK_SIZE, color="black"),
        legend_title=element_text(family=FONT_FAMILY, size=TEXT_SIZE, color="black"),
    )
)

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "concentration_vs_mcs_test4.svg"

# Load CSV files.
morpheus = pd.read_csv(BASE_DIR / testdata / "artistoo-test4-Morpheus.csv")
artistoo = pd.read_csv(BASE_DIR / testdata / "artistoo-test4-Orig.csv")
cc3d = pd.read_csv(BASE_DIR / testdata / "cc3d-test4.csv")

concentration = pd.concat(
    [
        pd.DataFrame({"time": morpheus["time"], "value": morpheus["conc"], "implementation": "Morpheus"}),
        pd.DataFrame({"time": artistoo["time"], "value": artistoo["conc"], "implementation": "Artistoo"}),
        pd.DataFrame({"time": cc3d["time"], "value": cc3d["conc"], "implementation": "CC3D"}),
    ],
    ignore_index=True,
)

plot_concentration = (
    ggplot(concentration, aes(x="time", y="value", color="implementation"))
    + geom_line(size=0.5)
    + geom_point(aes(shape="implementation"), size=1.5)
    + scale_color_manual(values=FRAMEWORK_COLORS)
    + scale_shape_manual(values=FRAMEWORK_SHAPES)
    + labs(x="MCS", y="Concentration", title="Concentration vs MCS", color=None, shape=None)
    + mytheme
)

plot_concentration.save(
    OUTPUT_FILE,
    width=3,
    height=2,
    units="in",
)

print(f"Using font: {FONT_FAMILY}")
print(f"Wrote {OUTPUT_FILE}")
