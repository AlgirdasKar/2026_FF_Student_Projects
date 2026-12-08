"""Clean the raw crash data into one tidy table."""
import pandas as pd

crashes = pd.read_csv("data/raw/characteristics_2019.csv", sep=";", dtype=str)

print(crashes.shape)
