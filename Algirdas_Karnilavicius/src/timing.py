"""When do crashes happen - hour, weekday and season"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from config import PROCESSED_DIR, FIGURES_DIR

crashes = pd.read_csv(PROCESSED_DIR / "crashes.csv")
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# --- Crashes per hour of the day ---
counts = crashes["hour"].value_counts().sort_index()   # crashes in hour 0, 1, ... 23
errors = np.sqrt(counts.values)                         # ±√n counting error

plt.bar(counts.index, counts.values, yerr=errors, capsize=2)
plt.xticks(range(0, 24, 2))
plt.xlabel("Hour of day")
plt.ylabel("Number of crashes, 2019–2025")
plt.title("Crashes peak in the evening rush hour")
plt.savefig(FIGURES_DIR / "crashes_per_hour.png", dpi=150)
plt.close()

print("Busiest hour:", counts.idxmax(), "with", counts.max(), "crashes")
print("Quietest hour:", counts.idxmin(), "with", counts.min(), "crashes")