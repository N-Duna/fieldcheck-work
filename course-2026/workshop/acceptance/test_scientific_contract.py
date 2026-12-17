"""Acceptance cases derived from the workbook, separate from learner tests."""

import hashlib
import json
import math

import numpy as np
import pytest
from fieldcheck import ndvi, ndvi_value, summarize
from fieldcheck.cli import main


@pytest.mark.parametrize(
    "red,nir,expected",
    [(0.2, 0.6, 0.5), (0.6, 0.2, -0.5), (0.3, 0.3, 0.0), (0.0, 0.8, 1.0)],
)
def test_hand_calculated_values(red, nir, expected):
    assert ndvi_value(red, nir, 0) == pytest.approx(expected, abs=1e-12)


@pytest.mark.parametrize(
    "red,nir,quality",
    [
        (0.2, 0.8, 1),
        (0.0, 0.0, 0),
        (math.nan, 0.4, 0),
        (0.2, math.nan, 0),
        (math.inf, 0.4, 0),
        (0.2, math.inf, 0),
        (-0.1, 0.4, 0),
        (0.2, -0.1, 0),
        (1.2, 0.4, 0),
        (0.2, 1.2, 0),
    ],
)
def test_invalid_measurements_stay_missing(red, nir, quality):
    assert math.isnan(ndvi_value(red, nir, quality))


@pytest.mark.parametrize("quality", [-1, 2, 0.5, math.nan])
def test_unknown_quality_is_an_error(quality):
    with pytest.raises(ValueError):
        ndvi_value(0.2, 0.6, quality)


def test_zero_and_negative_values_are_counted():
    assert summarize([0.5, -0.5, 0.0, 1.0, math.nan]) == {
        "n_total": 5,
        "n_valid": 4,
        "mean_ndvi": 0.25,
    }


@pytest.mark.parametrize("values", [[], [math.nan, math.inf]])
def test_no_valid_values_has_no_mean(values):
    assert summarize(values) == {
        "n_total": len(values),
        "n_valid": 0,
        "mean_ndvi": None,
    }


def test_array_wrapper_preserves_rows_and_inputs():
    red = np.array([0.2, 0.6, 0.3, 0.2])
    nir = np.array([0.6, 0.2, 0.3, 0.8])
    quality = np.array([0, 0, 0, 1])
    before = [values.copy() for values in (red, nir, quality)]
    actual = ndvi(red, nir, quality)
    np.testing.assert_allclose(actual, [0.5, -0.5, 0.0, np.nan], atol=1e-12)
    for values, original in zip((red, nir, quality), before, strict=True):
        np.testing.assert_array_equal(values, original)


def test_shape_mismatch_is_not_broadcast():
    with pytest.raises(ValueError):
        ndvi([0.2], [0.6, 0.7], [0])


def test_tiny_report_and_provenance(tiny_csv, tmp_path):
    output = tmp_path / "nested" / "report.json"
    assert main([str(tiny_csv), "--output", str(output)]) == 0
    report = json.loads(output.read_text(encoding="utf-8"))
    assert report["n_total"] == 8
    assert report["n_valid"] == 4
    assert report["mean_ndvi"] == pytest.approx(0.25, abs=1e-12)
    assert report["input_sha256"] == hashlib.sha256(tiny_csv.read_bytes()).hexdigest()
    assert {"python", "numpy", "fieldcheck"} <= report["versions"].keys()


@pytest.mark.parametrize("existing_report", [False, True])
def test_all_invalid_input_does_not_write_a_report(tmp_path, existing_report):
    source = tmp_path / "invalid.csv"
    source.write_text("id,red,nir,quality\na,0.2,0.8,1\n", encoding="utf-8")
    output = tmp_path / "report.json"
    if existing_report:
        output.write_text("previous report\n", encoding="utf-8")
    assert main([str(source), "--output", str(output)]) == 2
    if existing_report:
        assert output.read_text(encoding="utf-8") == "previous report\n"
    else:
        assert not output.exists()


def test_input_file_is_not_overwritten(tiny_csv):
    before = tiny_csv.read_bytes()
    with pytest.raises(SystemExit) as error:
        main([str(tiny_csv), "--output", str(tiny_csv)])
    assert error.value.code == 2
    assert tiny_csv.read_bytes() == before
