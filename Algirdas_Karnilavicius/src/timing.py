"""When do crashes happen? Hour, weekday and season patterns."""
import pandas as pd
from config import PROCESSED_DIR
from plots import bar_with_errors
from stats import chi2_vs_flat

crashes = pd.read_csv(PROCESSED_DIR / "crashes.csv")

# --- Crashes per hour of the day ---
hours = crashes["hour"].value_counts().sort_index()
bar_with_errors(hours, "Hour of day", "Crashes peak in the evening rush hour",
                "crashes_per_hour.png")
print("Busiest hour:", hours.idxmax(), "with", hours.max(), "crashes")

# --- Crashes per day of the week (0 = Monday) ---
weekdays = crashes["weekday"].value_counts().sort_index()
bar_with_errors(weekdays, "Day of the week", "Friday has the most crashes, Sunday the fewest",
                "crashes_per_weekday.png", labels=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
print(weekdays)

# --- Check if the pattern is by chance or real ---
for name, counts in [("hour", hours), ("weekday", weekdays)]:
    chi2, ndf, p = chi2_vs_flat(counts)
    print(f"{name}: chi2/ndf = {chi2:.0f}/{ndf}, p = {p:.3g}")