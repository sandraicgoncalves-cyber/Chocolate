"""Step 2 - Transformation: tidy the raw data and check its quality.

In MySQL we imported the raw file as it is and built the three tables with
SQL (sql/01_build_relational_tables.sql). These Python functions do the
same tidying, so we could check the data before and after the import.
"""

from src.config import CLEAN_DIR

COLUMN_NAMES = {
    "REF": "ref",
    "Company (Manufacturer)": "company_name",
    "Company Location": "company_location",
    "Review Date": "review_year",
    "Country of Bean Origin": "origin_country",
    "Specific Bean Origin or Bar Name": "bar_name",
    "Cocoa Percent": "cocoa_percent",
    "Ingredients": "ingredients",
    "Most Memorable Characteristics": "characteristics",
    "Rating": "rating",
}

TEXT_COLUMNS = ["company_name", "company_location", "origin_country",
                "bar_name", "ingredients", "characteristics"]


def rename_columns(df):
    """Give the columns short snake_case names, the same as in the database."""
    return df.rename(columns=COLUMN_NAMES)


def strip_text_columns(df):
    """Remove extra spaces at the start and end of the text columns."""
    df = df.copy()
    for col in TEXT_COLUMNS:
        df[col] = df[col].str.strip()
    return df


def convert_cocoa_percent(df):
    """Turn '70%' (text) into 70.0 (a number we can calculate with)."""
    df = df.copy()
    df["cocoa_percent"] = df["cocoa_percent"].str.replace("%", "").astype(float)
    return df


def clean_data(raw_df):
    """Run all cleaning steps in order."""
    df = rename_columns(raw_df)
    df = strip_text_columns(df)
    df = convert_cocoa_percent(df)
    return df


def check_quality(df):
    """Simple checks we ran before importing into MySQL."""
    return {
        "rows": len(df),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_ingredients": int(df["ingredients"].isna().sum()),
        "bean_origins": int(df["origin_country"].nunique()),
        "rating_min_max": (float(df["rating"].min()), float(df["rating"].max())),
        "cocoa_min_max": (float(df["cocoa_percent"].min()), float(df["cocoa_percent"].max())),
        "years": (int(df["review_year"].min()), int(df["review_year"].max())),
    }


def save_clean_data(df, folder=CLEAN_DIR):
    """Save the tidy data to data/clean/cacao_clean.csv."""
    folder.mkdir(parents=True, exist_ok=True)
    df.to_csv(folder / "cacao_clean.csv", index=False)


if __name__ == "__main__":
    from src.acquisition import load_raw_data

    clean = clean_data(load_raw_data())
    print(check_quality(clean))
    save_clean_data(clean)
