"""Statistics functions"""
import numpy as np
import scipy.stats


def chi2_vs_flat(counts):
    """Chi-squared test of the counts against 'every bin equal'. Returns chi2, ndf, p-value."""
    observed = counts.values
    expected = np.full(len(observed), observed.mean())   # same number in every bin
    chi2 = np.sum((observed - expected) ** 2 / expected)
    ndf = len(observed) - 1                              # degrees of freedom
    p_value = scipy.stats.chi2.sf(chi2, ndf)             # chance of a chi2 this big if all equal
    return chi2, ndf, p_value