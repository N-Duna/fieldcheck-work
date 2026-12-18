"""Small, readable research-calculation example for the workshop."""

import math

import numpy as np


def ndvi_value(red, nir, quality):
    # 1) Schema error: only known quality codes are allowed
    if quality not in (0, 1):
        raise ValueError(f"Unknown quality code: {quality}")

    # 2) Usable measurement rules -> otherwise return NaN (excluded)
    if quality == 1:                                  # flagged as excluded
        return float("nan")
    if not (math.isfinite(red) and math.isfinite(nir)):   # missing / inf bands
        return float("nan")
    if not (0 <= red <= 1 and 0 <= nir <= 1):             # bands out of range
        return float("nan")
    if red + nir <= 0:                                    # non-positive sum
        return float("nan")

    # 3) Only then compute the index
    return (nir - red) / (nir + red)
    


def ndvi(red, nir, quality):
    """Supplied wrapper: apply the scalar function to equally shaped 1-D inputs."""
    red = np.asarray(red, dtype=float)
    nir = np.asarray(nir, dtype=float)
    quality = np.asarray(quality)
    if red.ndim != 1 or nir.shape != red.shape or quality.shape != red.shape:
        raise ValueError("red, nir, and quality must be equally shaped 1-D arrays")
    result = []
    for index in range(len(red)):
        result.append(ndvi_value(red[index], nir[index], quality[index]))
    return np.array(result, dtype=float)
    
    

def summarize(values):
    """Lab 2: extract the script's filtering, counting, and mean calculation."""
    values = np.asarray(values, dtype=float)
    if values.ndim != 1:
        raise ValueError("values must be 1-D")
    # Supplied boundary: the extracted loop works with ordinary Python numbers.
    values = values.tolist()
    valid_values = []
    for value in values:
        if math.isfinite(value):
            valid_values.append(value)
   
    n_total = len(values)
    n_valid = len(valid_values)
    # Use None for an empty mean so the supplied CLI can reject that analysis.
    if valid_values:
        mean_ndvi = sum(valid_values) / len(valid_values)
    else:
        mean_ndvi = None
    report =  {'n_total': n_total, 'n_valid': n_valid, 'mean_ndvi': mean_ndvi}
    return report

