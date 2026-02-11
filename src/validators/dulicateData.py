import pandas as pd
def duplicate(df, key_col):

    if isinstance(key_col, str):
        key_col = [key_col]

    dup_df = df[df.duplicated(subset=key_col, keep=False)]

    if dup_df.empty:
        return pd.DataFrame()

    result = (
        dup_df.groupby(key_col)
        .filter(lambda x: x.drop_duplicates().shape[0] == 1)
        [key_col]
        .drop_duplicates()
    )

    result["duplicate_type"] = "EXACT_DUPLICATE"

    return result
