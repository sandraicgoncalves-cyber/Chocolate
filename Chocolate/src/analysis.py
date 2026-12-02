"""Step 4 - Analysis: read the SQL results and prepare them for the charts.

The queries are in sql/queries.sql. We ran them in MySQL Workbench and
exported each result to data/results/<query name>.csv.
"""

import pandas as pd

from src.config import RESULTS_DIR

# ISO country codes, so Plotly can place each bean origin on the world map
ORIGIN_ISO_CODES = {
    "Belize": "BLZ", "Bolivia": "BOL", "Brazil": "BRA", "Colombia": "COL",
    "Congo": "COG", "Costa Rica": "CRI", "Cuba": "CUB",
    "Dominican Republic": "DOM", "Ecuador": "ECU", "Fiji": "FJI",
    "Ghana": "GHA", "Grenada": "GRD", "Guatemala": "GTM", "Haiti": "HTI",
    "Honduras": "HND", "India": "IND", "Indonesia": "IDN", "Jamaica": "JAM",
    "Madagascar": "MDG", "Mexico": "MEX", "Nicaragua": "NIC",
    "Papua New Guinea": "PNG", "Peru": "PER", "Philippines": "PHL",
    "Sao Tome": "STP", "Solomon Islands": "SLB", "St. Lucia": "LCA",
    "Tanzania": "TZA", "Trinidad": "TTO", "U.S.A.": "USA", "Uganda": "UGA",
    "Vanuatu": "VUT", "Venezuela": "VEN", "Vietnam": "VNM",
}


def load_results(folder=RESULTS_DIR):
    """Read every saved query result as {query name: DataFrame}."""
    return {path.stem: pd.read_csv(path) for path in sorted(folder.glob("*.csv"))}


def add_iso_codes(origins):
    """Add the ISO code of each origin country and drop 'Blend' (no single country)."""
    origins = origins[origins["origin_country"] != "Blend"].copy()
    origins["iso_code"] = origins["origin_country"].map(ORIGIN_ISO_CODES)
    return origins


def origin_vs_maker(origins, makers, overview, maker="Soma"):
    """Share of premium bars: best origin vs. all bars vs. our most reliable maker."""
    best_origin = origins.sort_values("pct_premium", ascending=False).iloc[0]
    soma = makers[makers["company_name"] == maker].iloc[0]
    return pd.DataFrame({
        "label": [f"Best origin ({best_origin['origin_country']})",
                  f"Average, all {overview['n_bars'][0]:,} bars",
                  f"Most reliable maker ({maker})"],
        "pct_premium": [best_origin["pct_premium"],
                        overview["pct_premium"][0],
                        round(100 * soma["premium_bars"] / soma["n_bars"], 1)],
    })
