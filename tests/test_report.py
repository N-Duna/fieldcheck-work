from fieldcheck import cli
import json
import pytest

def test_call_with_strings(tmp_path):
    input_file = "data/tiny.csv"
    output = tmp_path / "report.json"         
    cli.main([str(input_file), "--output", str(output)])   
    result = json.loads(output.read_text())          
    assert result["n_total"] == 8                     
    assert result["n_valid"] == 4
    assert result["mean_ndvi"] == pytest.approx(0.25)

def _status(argv):
    try:
        s = cli.main(argv)
    except SystemExit as e:
        return 0 if e.code in (None, 0) else int(e.code)
    return 0 if s is None else int(s)


def test_all_invalid_rejected(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("id,red,nir,quality\ng1,0.2,0.8,1\n")   # only row excluded -> 0 valid
    output = tmp_path / "report.json"                       # must NOT be created

    status = _status([str(bad), "--output", str(output)])

    assert status == 2
    assert not output.exists()