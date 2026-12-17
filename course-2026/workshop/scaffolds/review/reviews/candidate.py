"""Authored teaching example of a plausible flawed suggestion, not a model transcript."""

import numpy as np


def candidate_ndvi(red, nir, quality):
    red, nir = np.asarray(red, dtype=float), np.asarray(nir, dtype=float)
    with np.errstate(invalid="ignore", divide="ignore"):
        result = (nir - red) / (nir + red + 1e-8)
    return np.clip(np.nan_to_num(result), 0, 1)
