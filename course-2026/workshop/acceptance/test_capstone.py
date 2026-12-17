"""Lab 11: the threshold feature must reach both acceptance boundaries."""

import json

import pytest
from fieldcheck.cli import main


@pytest.mark.parametrize("minimum,status", [(1, 0), (4, 0), (5, 2)])
def test_threshold_boundary(tiny_csv, tmp_path, minimum, status):
    output = tmp_path / "report.json"
    assert (
        main(
            [
                str(tiny_csv),
                "--output",
                str(output),
                "--min-valid",
                str(minimum),
            ]
        )
        == status
    )
    assert output.exists() == (status == 0)
    if status == 0:
        report = json.loads(output.read_text(encoding="utf-8"))
        assert report["parameters"]["min_valid"] == minimum
        assert report["n_valid"] == 4


@pytest.mark.parametrize("minimum", ["0", "-1", "1.5"])
def test_invalid_threshold(tiny_csv, tmp_path, minimum):
    output = tmp_path / "report.json"
    with pytest.raises(SystemExit) as error:
        main([str(tiny_csv), "--output", str(output), "--min-valid", minimum])
    assert error.value.code == 2
    assert not output.exists()


def test_rejected_threshold_preserves_old_report(tiny_csv, tmp_path):
    output = tmp_path / "report.json"
    output.write_text("previous report\n", encoding="utf-8")
    assert main([str(tiny_csv), "--output", str(output), "--min-valid", "5"]) == 2
    assert output.read_text(encoding="utf-8") == "previous report\n"
