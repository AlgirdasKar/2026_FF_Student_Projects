"""When do crashes happen? Hour, weekday and season patterns."""
import pandas as pd
from config import PROCESSED_DIR
from plots import bar_with_errors
import numpy as np
from stats import chi2_vs_flat, gaussian, parabola, fit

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

# --- Evening rush-hour peak ---
# The fit only locates the top of the peak. Its true shape is unknown, so the error is how much the peak moves when the shape or the fit window changes.
TRIES = [(gaussian, 14, 21), (gaussian, 15, 20), (gaussian, 13, 22),
         (parabola, 15, 20), (parabola, 16, 19)]

for name, is_group in [("Weekdays", crashes["weekday"] <= 4), ("Weekends", crashes["weekday"] >= 5)]:
    counts = crashes[is_group]["hour"].value_counts().sort_index()
    peaks = []
    for shape, first, last in TRIES:
        window = counts[(counts.index >= first) & (counts.index <= last)]
        x = window.index.values + 0.5        # hour 17 = 17:00-17:59, middle 17.5
        y = window.values
        start = [y.max(), 17.5, 2] if shape == gaussian else [y.max(), 17.5, 1000]
        params, errors, chi2, ndf = fit(shape, x, y, np.sqrt(y), start)
        peaks.append(params[1])
        print(f"  {name} {shape.__name__} {first}-{last} h: peak {params[1]:.2f} h, chi2/ndf = {chi2:.0f}/{ndf}")
    peak = np.mean(peaks)
    spread = (max(peaks) - min(peaks)) / 2
    print(f"{name}: peak at {peak:.2f} ± {spread:.2f} h  (= {int(peak)}:{round(peak % 1 * 60):02d} ± {round(spread * 60)} min)")