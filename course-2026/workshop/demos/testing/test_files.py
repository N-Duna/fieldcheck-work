"""Check real JSON output and a controlled reader failure."""

import json
from unittest.mock import MagicMock

import runtime_report as report


def test_json_report(tmp_path):
    output = tmp_path / "report.json"
    report.write_report([60, 90, 120], output)
    text = output.read_text()
    result = json.loads(text)
    assert result == {"jobs": 3, "mean_seconds": 90.0}


def test_read_failure(monkeypatch, tmp_path):
    read = MagicMock(side_effect=OSError("offline"))
    monkeypatch.setattr(report, "read_seconds", read)
    output = tmp_path / "out.json"
    assert report.report_from_file("jobs.txt", output) == 2
    assert not output.exists()
    read.assert_called_once_with("jobs.txt")


def test_real_input(tmp_path):
    source = tmp_path / "jobs.txt"
    source.write_text("60\n90\n120\n")
    output = tmp_path / "report.json"
    assert report.report_from_file(source, output) == 0
    assert json.loads(output.read_text()) == {"jobs": 3, "mean_seconds": 90.0}
