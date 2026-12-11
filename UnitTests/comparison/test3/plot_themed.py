from __future__ import annotations

from pathlib import Path

import pandas as pd
import matplotlib as mpl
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
    theme,
    theme_bw,
    scale_y_continuous,
)

# -----------------------------------------------------------------------------
# Typography : THIS NEEDS TO BE UPDATED TO YOUR SYSTEM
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


# -----------------------------------------------------------------------------
# Theme
# -----------------------------------------------------------------------------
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


# -----------------------------------------------------------------------------
# Load CSV files
# -----------------------------------------------------------------------------
morpheus = pd.read_csv(BASE_DIR / testdata / "unit_test3_degr_everywhere_old_scheme.csv")
artistoo = pd.read_csv(BASE_DIR / testdata /  "artistoo-test3b-Orig.csv")
cc3d = pd.read_csv(BASE_DIR /  testdata / "cc3d_alldecay.csv")

morpheus_n = pd.read_csv(BASE_DIR /  testdata / "unit_test3_alldecay_morpheus.csv")
artistoo_n = pd.read_csv(BASE_DIR /  testdata / "artistoo-test3b-Sync.csv")
cc3d_n = pd.read_csv(BASE_DIR /  testdata / "cc3d_alldecay.csv")

# Convert the Orig sources into the common long format expected by plotnine.
concentration = pd.concat(
    [
        pd.DataFrame({"time": morpheus["time"], "value": morpheus["conc"], "implementation": "Morpheus"}),
        pd.DataFrame({"time": artistoo["time"], "value": artistoo["conc"], "implementation": "Artistoo"}),
        pd.DataFrame({"time": cc3d["time"], "value": cc3d["px(80,80)"], "implementation": "CC3D"}),
    ],
    ignore_index=True,
)
mass = pd.concat(
    [
        pd.DataFrame({"time": morpheus["time"], "value": morpheus["mass"], "implementation": "Morpheus"}),
        pd.DataFrame({"time": artistoo["time"], "value": artistoo["mass"], "implementation": "Artistoo"}),
        pd.DataFrame({"time": cc3d["time"], "value": cc3d["mass"], "implementation": "CC3D"}),
    ],
    ignore_index=True,
)
# Convert the New sources into the common long format expected by plotnine.
concentration_n = pd.concat(
    [
        pd.DataFrame({"time": morpheus_n["time"], "value": morpheus_n["conc"], "implementation": "Morpheus"}),
        pd.DataFrame({"time": artistoo_n["time"], "value": artistoo_n["conc"], "implementation": "Artistoo"}),
        pd.DataFrame({"time": cc3d_n["time"], "value": cc3d_n["px(80,80)"], "implementation": "CC3D"}),
    ],
    ignore_index=True,
)


# -----------------------------------------------------------------------------
# Plot 1: Concentration vs MCS
# -----------------------------------------------------------------------------
plot_concentration = (
    ggplot(concentration, aes(x="time", y="value", color="implementation"))
    + geom_line(size=0.5)
    + geom_point(aes(shape="implementation"), size=1.5)
    + scale_color_manual(values=FRAMEWORK_COLORS)
    + scale_y_continuous(
        labels=lambda values: [f"{v * 1e9:g}" for v in values]
    )
    + labs(
        x="MCS",
        y="Concentration(×10⁻⁹)",
        title="Concentration vs MCS",
    )
    + mytheme
)

plot_concentration.save(
    BASE_DIR / "concentration_vs_mcs.svg",
    width=3,
    height=2,
    units="in",
)

# -----------------------------------------------------------------------------
# Plot 1 NEW: Concentration vs MCS
# -----------------------------------------------------------------------------
plot_concentration = (
    ggplot(concentration_n, aes(x="time", y="value", color="implementation"))
    + geom_line(size=0.5)
    + geom_point(aes(shape="implementation"), size=1.5)
    + scale_color_manual(values=FRAMEWORK_COLORS)
    + scale_y_continuous(
        labels=lambda values: [f"{v * 1e9:g}" for v in values]
    )
    + labs(
        x="MCS",
        y="Concentration(×10⁻⁹)",
        title="Concentration vs MCS",
    )
    + mytheme
)

plot_concentration.save(
    BASE_DIR / "concentration_vs_mcs_new.svg",
    width=3,
    height=2,
    units="in",
)


# -----------------------------------------------------------------------------
# Plot 2: Mass vs MCS
# -----------------------------------------------------------------------------
plot_mass = (
    ggplot(mass, aes(x="time", y="value", color="implementation"))
    + geom_line(size=0.5)
    + geom_point(aes(shape="implementation"), size=1.5)
    + scale_color_manual(values=FRAMEWORK_COLORS)
    + labs(
        x="MCS",
        y="Mass",
        title="Mass vs MCS",
    )
    + mytheme
)

plot_mass.save(
    BASE_DIR / "mass_vs_mcs.svg",
    width=3,
    height=2,
    units="in",
)


print(f"Using font: {FONT_FAMILY}")
print(f"Wrote {BASE_DIR / 'concentration_vs_mcs.svg'}")
print(f"Wrote {BASE_DIR / 'mass_vs_mcs.svg'}")
