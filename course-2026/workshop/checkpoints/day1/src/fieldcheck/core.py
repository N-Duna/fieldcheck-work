"""Small, readable research-calculation example for the workshop."""

import math

import numpy as np


def ndvi_value(red, nir, quality):
    """Return one index, or NaN for an excluded/invalid measurement.

    Bands are already-scaled, dimensionless reflectances in [0, 1].
    Quality is 0 (clear) or 1 (excluded); other codes raise ValueError.
    Negative and zero NDVI values remain valid.
    """
    if quality not in (0, 1):
        raise ValueError("quality must contain only 0 or 1")
    if quality == 1:
        return float("nan")
    if not math.isfinite(red) or not math.isfinite(nir):
        return float("nan")
    if not 0 <= red <= 1 or not 0 <= nir <= 1:
        return float("nan")
    if red + nir == 0:
        return float("nan")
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
    """Count finite observations and average them; return None if none remain."""
    values = np.asarray(values, dtype=float)
    if values.ndim != 1:
        raise ValueError("values must be 1-D")
    valid_values = []
    for value in values:
        if math.isfinite(value):
            valid_values.append(float(value))
    n_valid = len(valid_values)
    mean_ndvi = sum(valid_values) / n_valid if n_valid else None
    return {"n_total": len(values), "n_valid": n_valid, "mean_ndvi": mean_ndvi}
