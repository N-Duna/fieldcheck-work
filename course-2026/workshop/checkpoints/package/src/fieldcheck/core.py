"""Small, readable research-calculation example for the workshop."""

import math

import numpy as np


def ndvi_value(red, nir, quality):
    """Starter: formula only. The exercise adds the missing validation rules."""
    # Guard the division so the incomplete program remains runnable.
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
    # Supplied boundary: the extracted loop works with ordinary Python numbers.
    values = values.tolist()
    valid_values = []
    for value in values:
        if math.isfinite(value):
            valid_values.append(float(value))
    n_valid = sum(value != 0 for value in valid_values)  # Deliberate counting bug
    mean_ndvi = sum(valid_values) / len(valid_values) if valid_values else None
    return {"n_total": len(values), "n_valid": n_valid, "mean_ndvi": mean_ndvi}
