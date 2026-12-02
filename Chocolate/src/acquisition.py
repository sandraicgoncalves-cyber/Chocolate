"""Step 1 - Acquisition: load and explore the raw chocolate ratings.

Source: Flavors of Cacao ratings (Kaggle, 2022 version), saved as
data/raw/cacao2.csv. The raw file is never changed.
"""

import pandas as pd

from src.config import RAW_FILE


def load_raw_data(path=RAW_FILE):
    """Read the raw ratings CSV and return it as a DataFrame."""
    return pd.read_csv(path)


def profile_raw_data(df):
    """Return one row per column: data type, missing values and unique values."""
    return pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "missing": df.isna().sum(),
        "unique_values": df.nunique(),
    })


if __name__ == "__main__":
    raw = load_raw_data()
    print("Rows and columns:", raw.shape)
    print(profile_raw_data(raw))
