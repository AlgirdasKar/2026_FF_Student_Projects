"""Clean the raw crash data into one tidy table."""
import pandas as pd
from config import YEARS, RAW_DIR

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
    df = pd.read_csv(RAW_DIR / f"characteristics_{year}.csv", sep=";", dtype=str)
    df = df.rename(columns=ENGLISH_NAMES)   # french to english and also there was one file which used a different column name - fixes that
    print(year, len(df), "All crashes are unique:", df["crash_id"].is_unique)          # print year, how many crashse during it and if they are all unique
    tables.append(df)

crashes = pd.concat(tables, ignore_index=True)   # stack all years into one table

# --- Date and time ---
# glue the text together into "2019-11-30 01:30", then turn it into a real date and time
crashes["datetime"] = pd.to_datetime(
    crashes["year"] + "-" + crashes["month"] + "-" + crashes["day"] + " " + crashes["time"], #write the year-month-day hour:minutes
    format="%Y-%m-%d %H:%M",
)

#overwrite the text into numbers in the columns
crashes["year"] = crashes["datetime"].dt.year          # 2019 
crashes["month"] = crashes["datetime"].dt.month        # 1-12
#add new columns for hours and weekdays
crashes["hour"] = crashes["datetime"].dt.hour          # 0-23
crashes["weekday"] = crashes["datetime"].dt.day_of_week  # 0 = Monday ... 6 = Sunday

print(crashes.shape)

print(crashes[["crash_id", "datetime", "year", "month", "hour", "weekday"]].head())
