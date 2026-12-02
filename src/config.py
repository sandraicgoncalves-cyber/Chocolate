"""Project paths, the premium rule and the presentation colours."""

from pathlib import Path

# Folder layout -------------------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT_DIR / "data" / "raw" / "cacao2.csv"
CLEAN_DIR = ROOT_DIR / "data" / "clean"
RESULTS_DIR = ROOT_DIR / "data" / "results"
IMAGES_DIR = ROOT_DIR / "images"

# Our definition of premium: rating 3.5 or higher (out of 5),
# the reviewer's own "Highly Recommended" level.
PREMIUM_RATING = 3.5

# Colours - the same palette as the presentation ----------------------------
BACKGROUND = "#f7f1ea"   # cream slide background
HIGHLIGHT = "#a8652a"    # caramel: the bar the story is about
MAIN = "#c9b49b"         # light cocoa: all other bars
TRACK = "#e2d3c0"        # pale track behind bars
AVERAGE = "#7d695c"      # grey-brown: the "average, all bars" bar
TEXT = "#2b1a14"         # dark chocolate: titles and values
TEXT_SOFT = "#7d695c"    # subtitles, labels
MAP_COLOURS = "YlOrBr"   # Plotly colour scale used for the origin map
