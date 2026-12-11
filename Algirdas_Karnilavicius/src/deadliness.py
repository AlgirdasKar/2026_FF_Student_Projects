"""When are crashes most deadly? Fatal share by lighting and road surface."""
import pandas as pd
from config import PROCESSED_DIR, RESULTS_DIR
from plots import bars
from stats import share_with_error

crashes = pd.read_csv(PROCESSED_DIR / "crashes.csv")
results = []      # every result line goes in here, saved to results/deadliness.txt at the end

# --- Fatal share by lighting ---
# lighting codes: 1 daylight, 2 dusk or dawn, 3 night without street lights,
#                 4 night with street lights off, 5 night with street lights on
LIGHT_GROUPS = [("Daylight", [1]), ("Dusk/dawn", [2]), ("Night, lit", [5]), ("Night, unlit", [3, 4])]

names, shares, errors = [], [], []
for name, codes in LIGHT_GROUPS:
    group = crashes[crashes["lighting"].isin(codes)]
    share, error = share_with_error(group["fatal"].sum(), len(group))
    names.append(name)
    shares.append(100 * share)            # in percent
    errors.append(100 * error)
    line = f"Fatal share, {name}: {100 * share:.2f} ± {100 * error:.2f} % of {len(group)} crashes"
    print(line)
    results.append(line)

bars(names, shares, errors, "Crashes that killed someone (%)",
     "Unlit roads at night are the deadliest", "fatal_share_lighting.png")

# --- Save every result line to a text file ---
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
with open(RESULTS_DIR / "deadliness.txt", "w", encoding="utf-8") as f:
    for line in results:
        f.write(line + "\n")
print("Saved", len(results), "results to", RESULTS_DIR / "deadliness.txt")