"""Run the Python steps of the project in order.

    python run_pipeline.py

1. Acquisition: load the raw CSV and profile it
2. Transformation: tidy the data, check its quality, save data/clean/cacao_clean.csv

Loading and analysis happen in MySQL (sql/ folder). The report is
notebooks/chocolate_report.ipynb.
"""

from src.acquisition import load_raw_data, profile_raw_data
from src.cleaning import check_quality, clean_data, save_clean_data


def run_pipeline():
    """Acquire -> profile -> clean -> check -> save."""
    raw = load_raw_data()
    print("Raw data:", raw.shape[0], "rows,", raw.shape[1], "columns")
    print(profile_raw_data(raw))

    clean = clean_data(raw)
    print("Quality checks:", check_quality(clean))
    save_clean_data(clean)
    print("Saved data/clean/cacao_clean.csv")


if __name__ == "__main__":
    run_pipeline()
