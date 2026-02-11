import pandas as pd
import re

regex_rules = [
    {"type": "INTEGER", "regex": r"^-?\d+$"},
    {"type": "DOUBLE", "regex": r"^-?\d+(\.\d+)?$"},
    {"type": "BOOLEAN", "regex": r"^(true|false|0|1)$"},
    {"type": "TIMESTAMP", "regex": r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$"},
    {"type": "DATE_YYYY_MM_DD", "regex": r"^\d{4}-\d{2}-\d{2}$"},
    {"type": "DATE_DD_MM_YYYY", "regex": r"^\d{2}-\d{2}-\d{4}$"}
]



def detect_column_type_regex(series, threshold=0.8, sample_size=1000):
    sample = series.dropna().astype(str).head(sample_size)
    total = len(sample)

    if total == 0:
        return "STRING"

    for rule in regex_rules:
        matches = sample.str.match(rule["regex"], na=False).sum()
        if matches / total >= threshold:
            return rule["type"]

    return "STRING"
def schema_detect(df: pd.DataFrame):
    detected_schema = {}
    original_types = {}

    # Detect schema
    for col in df.columns:
        original_types[col] = detect_column_type_regex(df[col])
        detected_schema[col] = original_types[col]

    new_df = df.copy()

    # Cast columns
    for col, dtype in detected_schema.items():
        try:
            if dtype == "INTEGER":
                new_df[col] = pd.to_numeric(new_df[col], errors="coerce").astype("Int64")

            elif dtype == "DOUBLE":
                new_df[col] = pd.to_numeric(new_df[col], errors="coerce")

            elif dtype == "BOOLEAN":
                new_df[col] = new_df[col].astype(str).str.lower().map(
                    {"true": True, "false": False, "1": True, "0": False}
                )

            elif dtype == "DATE_YYYY_MM_DD":
                new_df[col] = pd.to_datetime(
                    new_df[col], format="%Y-%m-%d", errors="coerce"
                )

            elif dtype == "DATE_DD_MM_YYYY":
                new_df[col] = pd.to_datetime(
                    new_df[col], format="%d-%m-%Y", errors="coerce"
                )

            elif dtype == "TIMESTAMP":
                new_df[col] = pd.to_datetime(
                    new_df[col], format="%Y-%m-%d %H:%M:%S", errors="coerce"
                )

        except Exception:
            pass

    # Compare schema
    issues = []
    for col in df.columns:
        new_type = detect_column_type_regex(new_df[col])
        if original_types[col] != new_type:
            issues.append(
                f"{col} data type changed from {original_types[col]} to {new_type}"
            )

    return  issues
