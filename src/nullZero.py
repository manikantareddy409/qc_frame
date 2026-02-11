
from pyspark.sql import functions as F

def NullZero(df):
    nullZero = []
    for c in df.columns:
        count = df.filter(F.col(c).isNull()).count()

        if count > 0:

            nullZero.append(f"{c} -> {count} null values")

        zero = df.filter((F.col(c) == 0)).count()
        if zero > 0:

            nullZero.append(f"{c} -> {zero} zero values ")
    return nullZero
