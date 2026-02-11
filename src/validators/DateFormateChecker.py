import pandas as pd

def date_format_invalid(df, column):
    """
    df      : pandas DataFrame
    column  : column name containing date values

    returns : DataFrame with invalid date rows only
    """

    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%m-%d-%Y",
        "%Y-%d-%m"
    ]

    def parse_date(value):
        if pd.isna(value):
            return None

        for fmt in formats:
            try:
                return pd.to_datetime(value, format=fmt)
            except Exception:
                continue
        return None  # invalid date

    parsed_dates = df[column].apply(parse_date)

    # rows where date could not be parsed
    invalid_df = df[parsed_dates.isna()].copy()

    return invalid_df
