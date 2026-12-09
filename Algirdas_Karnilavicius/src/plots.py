"""Plots formatting, to save time"""
import numpy as np
import matplotlib.pyplot as plt
from config import FIGURES_DIR


def bar_with_errors(counts, xlabel, title, filename, labels=None):
    """Bar chart of crash counts with ±√n error bars, saved into results/figures."""
    errors = np.sqrt(counts.values)
    plt.bar(counts.index, counts.values, yerr=errors, capsize=2)
    if labels is not None:
        plt.xticks(counts.index, labels)     # replace 0, 1, 2 ... with names
    plt.xlabel(xlabel)
    plt.ylabel("Number of crashes, 2019–2025")
    plt.title(title)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(FIGURES_DIR / filename, dpi=150)
    plt.close()
