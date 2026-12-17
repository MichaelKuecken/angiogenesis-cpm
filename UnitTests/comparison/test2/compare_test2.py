from __future__ import annotations

import json
from pathlib import Path

import matplotlib as mpl
import numpy as np
import pandas as pd
from matplotlib import font_manager

from plotnine import (
    aes,
    element_blank,
    element_line,
    element_rect,
    element_text,
    geom_line,
    ggplot,
    labs,
    scale_color_manual,
    scale_y_log10,
    theme,
    theme_bw,
)


BASE_DIR = Path(__file__).resolve().parent

JSON_FILE = BASE_DIR / "test2-comparison.json"
OUTPUT_FILE = BASE_DIR / "panel2.svg"

# The original figure does not include this implementation.
EXCLUDED_IMPLEMENTATIONS = {"Artistoo (Moore)"}


def load_inputs(json_file: Path):
    """Load the comparison JSON and all referenced CSV files."""
    with json_file.open("r", encoding="utf-8") as f:
        config = json.load(f)

    base_dir = json_file.parent
    frames: list[pd.DataFrame] = []
    colors: dict[str, str] = {}

    for item in config["data"]:
        name = item["name"]
        colors[name] = item["color"]

        csv_path = Path(item["file"])
        if not csv_path.is_absolute():
            csv_path = base_dir / csv_path

        # The original project keeps files under testdata/. For a portable
        # standalone copy, also accept the same CSV beside the JSON/script.
        if not csv_path.exists():
            fallback = base_dir / csv_path.name
            if fallback.exists():
                csv_path = fallback
            else:
                raise FileNotFoundError(
                    f"Could not find CSV referenced by JSON: {item['file']} "
                    f"(also tried {fallback})"
                )

        df = pd.read_csv(csv_path)
        df["implementation"] = name
        frames.append(df)

    return config, frames, colors


def iter_tracks(df: pd.DataFrame):
    """Yield tracks sorted by time, grouped by replicate ID."""
    for _, track in df.groupby("rep", sort=False):
        yield track.sort_values("time").reset_index(drop=True)


def median_time_step(df: pd.DataFrame) -> float:
    """Equivalent to celltrackR::timeStep(), using the median interval."""
    intervals: list[np.ndarray] = []

    for track in iter_tracks(df):
        if len(track) >= 2:
            intervals.append(np.diff(track["time"].to_numpy(dtype=float)))

    if not intervals:
        return np.nan

    return float(np.median(np.concatenate(intervals)))


def mean_squared_displacement(df: pd.DataFrame) -> pd.DataFrame:
    """
    Equivalent to celltrackR::aggregate(tracks, squareDisplacement).

    For each lag, calculate squared endpoint displacement for every
    overlapping subtrack, then average across all tracks.
    """
    tracks = list(iter_tracks(df))
    max_lag = max((len(track) - 1 for track in tracks), default=0)
    step = median_time_step(df)

    rows = []
    for lag in range(1, max_lag + 1):
        sq_displacements: list[np.ndarray] = []

        for track in tracks:
            if len(track) <= lag:
                continue

            x = track["com_1"].to_numpy(dtype=float)
            y = track["com_2"].to_numpy(dtype=float)
            dx = x[lag:] - x[:-lag]
            dy = y[lag:] - y[:-lag]
            sq_displacements.append(dx * dx + dy * dy)

        if sq_displacements:
            rows.append(
                {
                    "dt": lag * step,
                    "value": float(np.mean(np.concatenate(sq_displacements))),
                }
            )

    return pd.DataFrame(rows)


# Match the publication theme used in the R/ggplot figures.
TEXT_SIZE = 8
TICK_SIZE = 6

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

# Keep text as text in SVG output so it remains editable.
mpl.rcParams["font.family"] = [FONT_FAMILY]
mpl.rcParams["svg.fonttype"] = "none"
# Useful if this script is later changed to export PDF/PS as well.
mpl.rcParams["pdf.fonttype"] = 42
mpl.rcParams["ps.fonttype"] = 42

mytheme = (
    theme_bw(base_size=TEXT_SIZE, base_family=FONT_FAMILY)
    + theme(
        panel_grid=element_blank(),
        text=element_text(
            family=FONT_FAMILY,
            size=TEXT_SIZE,
            color="black",
        ),
        axis_title_x=element_text(
            family=FONT_FAMILY,
            size=TEXT_SIZE,
            color="black",
        ),
        axis_title_y=element_text(
            family=FONT_FAMILY,
            size=TEXT_SIZE,
            color="black",
        ),
        axis_text_x=element_text(
            family=FONT_FAMILY,
            size=TICK_SIZE,
            color="black",
        ),
        axis_text_y=element_text(
            family=FONT_FAMILY,
            size=TICK_SIZE,
            color="black",
        ),
        plot_title=element_text(
            family=FONT_FAMILY,
            size=TEXT_SIZE,
            color="black",
        ),
        plot_background=element_rect(fill="none", color="none"),
        panel_background=element_rect(fill="white", color="none"),
        panel_border=element_rect(
            color="black",
            fill="none",
            size=0.2,
        ),
        axis_ticks=element_line(
            color="black",
            size=0.2,
        ),
        legend_text=element_text(
            family=FONT_FAMILY,
            size=TEXT_SIZE,
        ),
        legend_title=element_text(
            family=FONT_FAMILY,
            size=TEXT_SIZE,
        ),
        # Approximate the previous Matplotlib lower-right legend placement.
        legend_position=(0.97, 0.05),
        legend_justification=(1, 0),
    )
)


def main():
    config, dlist, colors = load_inputs(JSON_FILE)

    # Exclude implementations that should not appear in the comparison.
    filtered = [
        (item, df)
        for item, df in zip(config["data"], dlist)
        if item["name"] not in EXCLUDED_IMPLEMENTATIONS
    ]
    implementations = [item["name"] for item, _ in filtered]
    dlist = [df for _, df in filtered]
    colors = {name: color for name, color in colors.items() if name in implementations}

    msd_parts = []
    for item, df in filtered:
        name = item["name"]
        msd = mean_squared_displacement(df)
        msd["implementation"] = name
        msd_parts.append(msd)

    msd_data = pd.concat(msd_parts, ignore_index=True)

    # Plot only the MSD comparison using plotnine, so the same theme can be
    # reused consistently across figures.
    plot_data = msd_data[msd_data["value"] > 0].copy()
    plot_data["implementation"] = pd.Categorical(
        plot_data["implementation"],
        categories=implementations,
        ordered=True,
    )

    p = (
        ggplot(
            plot_data,
            aes(x="dt", y="value", color="implementation"),
        )
        + geom_line(size=0.5)
        + scale_color_manual(values=colors)
        + scale_y_log10()
        + labs(
            x=r"$\Delta t$ (MCS)",
            y=r"MSD (pix$^2$)",
            color=None,
        )
        + mytheme
    )

    p.save(
        OUTPUT_FILE,
        width=3,
        height=2,
        units="in",
        verbose=False,
    )
    print(f"Wrote {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
