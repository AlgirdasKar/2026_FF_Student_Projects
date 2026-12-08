"""Clean the raw crash data into one tidy table."""
import pandas as pd
from config import YEARS

# setup dictionary for renaming the french data to english later, to work with it easier

ENGLISH_NAMES = {
    "Num_Acc": "crash_id",
    "Accident_Id": "crash_id",   # 2022 uses this name instead of Num_Acc
    "jour": "day",
    "mois": "month",
    "an": "year",
    "hrmn": "time",
    "lum": "lighting",
    "dep": "department",
    "com": "town_code",
    "agg": "in_town",
    "int": "junction",
    "atm": "weather",
    "col": "collision",
    "adr": "address",
    "lat": "latitude",
    "long": "longitude",
}

tables = []     # empty list, one table per year goes in here
for year in YEARS:
    df = pd.read_csv(f"data/raw/characteristics_{year}.csv", sep=";", dtype=str)
    df = df.rename(columns=ENGLISH_NAMES)   # french to english and also there was one file which used a different column name - fixes that
    print(year, len(df), "All crashes are unique:", df["crash_id"].is_unique)          # print year, how many crashse during it and if they are all unique
    tables.append(df)

crashes = pd.concat(tables, ignore_index=True)   # stack all years into one table

print(crashes.shape)
print(crashes.head())
