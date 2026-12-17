"""Independent synthetic inputs; do not read a participant's expected output."""

import pytest


@pytest.fixture
def tiny_csv(tmp_path):
    source = tmp_path / "tiny.csv"
    source.write_text(
        "id,red,nir,quality\n"
        "a,0.2,0.6,0\n"
        "b,0.6,0.2,0\n"
        "c,0.3,0.3,0\n"
        "d,0.0,0.8,0\n"
        "e,0.0,0.0,0\n"
        "f,nan,0.4,0\n"
        "g,0.2,0.8,1\n"
        "h,1.2,0.4,0\n",
        encoding="utf-8",
    )
    return source
