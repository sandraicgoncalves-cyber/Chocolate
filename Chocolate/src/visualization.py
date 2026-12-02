"""Step 5 - Reporting: the charts of the report, in the presentation's colours.

Caramel = the bar the story is about, light cocoa = the other bars,
grey-brown = the average of all bars. Background = the slides' cream.
"""

import matplotlib.pyplot as plt

from src.config import (AVERAGE, BACKGROUND, HIGHLIGHT, IMAGES_DIR, MAIN,
                        MAP_COLOURS, TEXT, TEXT_SOFT, TRACK)


def set_style():
    """Apply the presentation look to every matplotlib chart."""
    plt.rcParams.update({
        "figure.facecolor": BACKGROUND,
        "axes.facecolor": BACKGROUND,
        "savefig.facecolor": BACKGROUND,
        "font.size": 11,
        "text.color": TEXT,
        "axes.titlesize": 16,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.titlepad": 26,
        "axes.edgecolor": TRACK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "xtick.color": TEXT_SOFT,
        "ytick.color": TEXT,
        "ytick.major.size": 0,
    })


def _finish(fig, ax, subtitle, filename):
    """Add the grey subtitle under the title and save the chart to images/."""
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, color=TEXT_SOFT,
            fontsize=11, va="bottom")
    fig.tight_layout()
    if filename:
        fig.savefig(IMAGES_DIR / filename, dpi=150, bbox_inches="tight")
    return fig


def plot_top_makers(makers, average, top_n=7, highlight="Soma", filename=None):
    """Horizontal bars of the best makers, with the average of all bars at the bottom."""
    data = makers.head(top_n).iloc[::-1]          # best maker at the top
    fig, ax = plt.subplots(figsize=(10, 5))

    # the "Average, all bars" row sits below the makers
    ax.barh(-1, 5, color=TRACK, height=0.55)
    ax.barh(-1, average, color=AVERAGE, height=0.55)
    ax.text(5.08, -1, f"{average:.2f}", va="center", color=TEXT_SOFT)

    for y, row in enumerate(data.itertuples()):
        colour = HIGHLIGHT if row.company_name == highlight else MAIN
        ax.barh(y, 5, color=TRACK, height=0.55)           # pale track = the 1-5 scale
        ax.barh(y, row.avg_rating, color=colour, height=0.55)
        ax.text(5.08, y, f"{row.avg_rating:.2f} · {row.n_bars} bars", va="center")

    ax.set_yticks([-1] + list(range(len(data))),
                  ["Average, all bars"] + list(data["company_name"]))
    ax.set_xlim(0, 5.9)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_title("A small group of makers is consistently excellent")
    return _finish(fig, ax, f"Average rating (1–5) of makers with 5+ bars: top {top_n}", filename)


def plot_premium_share(df, label_col, title, subtitle, highlight, filename=None):
    """Vertical bars with the % of premium bars, one group highlighted (slides 8 and 9)."""
    fig, ax = plt.subplots(figsize=(9, 5))
    colours = [HIGHLIGHT if label == highlight else MAIN for label in df[label_col]]
    bars = ax.bar(df[label_col], df["pct_premium"], color=colours, width=0.6)
    for bar, pct in zip(bars, df["pct_premium"]):
        ax.text(bar.get_x() + bar.get_width() / 2, pct + 1, f"{pct:.0f}%",
                ha="center", fontsize=14, fontweight="bold")
    ax.set_ylim(0, df["pct_premium"].max() * 1.2)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors=TEXT, length=0)
    ax.set_title(title)
    return _finish(fig, ax, subtitle, filename)


def plot_origin_vs_maker(df, filename=None):
    """Three bars: best origin, average of all bars, most reliable maker."""
    data = df.iloc[::-1]
    colours = [HIGHLIGHT, AVERAGE, MAIN]          # maker, average, origin (bottom to top)
    fig, ax = plt.subplots(figsize=(10, 3.6))
    ax.barh(data["label"], data["pct_premium"], color=colours, height=0.55)
    for y, pct in enumerate(data["pct_premium"]):
        ax.text(pct + 1, y, f"{pct:.0f}%", va="center", fontweight="bold")
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_title("The maker matters more than the origin")
    return _finish(fig, ax, "Share of premium bars (rated 3.5+)", filename)


def plot_origin_map(origins):
    """World map of the average rating per bean-origin country (Plotly).

    `origins` needs the columns iso_code, origin_country, avg_rating and n_bars
    (see analysis.add_iso_codes). Run it in Jupyter to get the interactive map.
    """
    import plotly.express as px

    fig = px.choropleth(
        origins,
        locations="iso_code",
        color="avg_rating",
        hover_name="origin_country",
        hover_data={"n_bars": True, "pct_premium": True, "iso_code": False},
        color_continuous_scale=MAP_COLOURS,
        labels={"avg_rating": "Average Rating"},
        title="Average rating per bean origin (countries with 10+ bars)",
    )
    fig.update_layout(paper_bgcolor=BACKGROUND, font_color=TEXT,
                      geo=dict(showframe=False, landcolor="#efefef",
                               showcountries=True, countrycolor="white"))
    return fig
