def count_record(df, standard_cnt):
    """
    df            : pandas DataFrame
    standard_cnt  : int (previous day / expected count)
    """
    current_cnt = len(df)

    if current_cnt > standard_cnt:
        return (
            f"This file has more volume ({current_cnt}) "
            f"than the previous days standard ({standard_cnt})."
        )
    else:
        return (
            f"This file volume ({current_cnt}) "
            f"is within the previous days standard ({standard_cnt})."
        )
