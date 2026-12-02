import pandas as pd


def transform_data(df):
    """Clean and transform the extracted Netflix titles DataFrame.

    Steps:
        1. Remove duplicate records.
        2. Strip unnecessary spaces from text columns.
        3. Convert date_added to a proper datetime.
        4. Extract numerical duration and its unit into separate columns.
        5. Keep missing values where information is genuinely unavailable.
        6. Return the cleaned DataFrame.

    Args:
        df (pd.DataFrame): Raw DataFrame from extract_data.

    Returns:
        pd.DataFrame: Cleaned DataFrame with new duration/duration_unit
                      columns and a parsed date_added column.
    """
    # 1. Remove duplicate records
    df = df.drop_duplicates()

    # 2. Remove unnecessary spaces from text columns
    text_columns = [
        "show_id", "type", "title", "director", "cast",
        "country", "date_added", "rating", "duration", "listed_in", "description"
    ]
    for col in text_columns:
        df[col] = df[col].astype(str).str.strip()
        # Replace the literal string "nan" back with NaN for missing values
        df[col] = df[col].replace("nan", pd.NA)

    # 3. Convert date_added into a proper datetime
    df["date_added"] = pd.to_datetime(
        df["date_added"].str.strip(),
        format="%B %d, %Y",
        errors="coerce"
    )

    # 4. Extract numerical duration and its unit
    duration_extracted = df["duration"].str.extract(r"(\d+)\s*(\w+)")
    df["duration_value"] = pd.to_numeric(duration_extracted[0], errors="coerce")
    df["duration_unit"] = duration_extracted[1]

    # 5. Missing values are kept as-is (NaN/NaT) where info is unavailable
    #    - director, cast, country remain optional; no rows are dropped for them

    return df
