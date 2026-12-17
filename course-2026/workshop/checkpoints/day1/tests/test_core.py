import numpy as np
import pytest

from fieldcheck import ndvi, summarize


@pytest.mark.parametrize(
    "red,nir,expected", [(0.2, 0.6, 0.5), (0.6, 0.2, -0.5), (0.3, 0.3, 0), (0, 0.8, 1)]
)
def test_known_values(red, nir, expected):
    assert ndvi([red], [nir], [0])[0] == pytest.approx(expected, abs=1e-12)


@pytest.mark.parametrize(
    "red,nir,q",
    [
        (0, 0, 0),
        (np.nan, 0.4, 0),
        (0.2, 0.8, 1),
        (1.2, 0.4, 0),
        (-0.1, 0.4, 0),
        (0.2, np.inf, 0),
        (1e308, 1e308, 0),
    ],
)
def test_invalid_measurements_are_missing(red, nir, q):
    assert np.isnan(ndvi([red], [nir], [q])[0])


def test_zero_is_a_valid_observation():
    assert summarize([0.0])["n_valid"] == 1
