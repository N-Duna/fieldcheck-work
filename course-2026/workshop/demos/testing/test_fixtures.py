"""Fixtures create inputs and release resources after a test."""

import pytest
from runtime_report import mean_seconds


@pytest.fixture
def job_times():
    return [60, 90, 120]


def test_mean(job_times):
    assert mean_seconds(job_times) == pytest.approx(90)


@pytest.fixture
def open_report(tmp_path):
    with (tmp_path / "run.txt").open("w") as handle:
        yield handle
    assert handle.closed


def test_write(open_report):
    assert not open_report.closed
    assert open_report.write("done\n") == 5
