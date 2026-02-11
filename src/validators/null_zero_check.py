import pandas as pd


def check_null_zero(df):
    result = []

    for col in df.columns:
        null_count = df[col].isna().sum()
        zero_count = (df[col] == 0).sum() if pd.api.types.is_numeric_dtype(df[col]) else 0

        result.append({
            "column": col,
            "nulls": int(null_count),
            "zeros": int(zero_count)
        })

    return result