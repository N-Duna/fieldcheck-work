# Fieldcheck: package extraction checkpoint

Recovery point after Lab 2, before Git, debugging, and testing labs. The code
from the ad hoc script is now separated into `ndvi_value` and `summarize` in
`src/fieldcheck/core.py`. The CSV reader, array wrapper, CLI, and project metadata
are supplied supports. The original script is in `archive/analysis.py`.

Copy this directory to a new working folder, preserve your review notes, then:

```sh
uv sync --locked
uv run --locked python examples/compare_baseline.py
uv run --locked pytest -q
uv run --locked fieldcheck data/tiny.csv --output reports/baseline.json
```

Expect total 8, valid 5, mean about 0.183333. The independent rules require
4 valid values and mean 0.25. Extraction has preserved the original numerical
bugs; the smoke test only covers one ordinary observation. Labs 4-5 repair them.
The supplied summary additionally handles empty input; the CLI rejects it.

Continue with Lab 3 in the course workbook. Add the automation and review
supports only when Labs 8 and 10 ask for them. This is a recovery copy, not the
Lab 1 starting program or the completed solution. All data are synthetic.
