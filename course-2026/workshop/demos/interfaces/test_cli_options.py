"""Observe successful output, parser rejection and returned application failure."""

import pytest
from cli_options import main


def test_default(capsys):
    assert main([], [60, 91, 120]) == 0
    assert capsys.readouterr().out == "90.3\n"


def test_selected_digits(capsys):
    assert main(["--digits", "2"], [60, 91, 120]) == 0
    assert capsys.readouterr().out == "90.33\n"


def test_bad_argument(capsys):
    with pytest.raises(SystemExit) as error:
        main(["--digits", "many"], [1])
    assert error.value.code == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "invalid int value" in captured.err


def test_empty_data(capsys):
    assert main([], []) == 2
    assert capsys.readouterr().out == ""
