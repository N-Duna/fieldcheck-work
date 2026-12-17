# Fieldcheck: day-one recovery checkpoint

Use this structured, corrected project to resume at Lab 7. Copy it to a new
working directory and preserve your earlier review notes. The scalar validation
and valid-observation count are repaired; the normal suite has 12 passing tests.

```sh
uv sync --locked
uv run --locked pytest -q
uv run --locked fieldcheck data/tiny.csv --output reports/tiny.json
```

Expect total 8, valid 4, mean NDVI 0.25. The data rules are in `data/README.md`.
Add tests under `tests/` and continue improving the documentation. The original
ad hoc script is preserved under `archive/`; its defects are intentional.
`examples/compare_baseline.py` deliberately fails now that those defects are fixed.

The workbook stages automation scripts in Lab 8 and the review candidate in
Lab 10. They are not yet part of this checkpoint. The final `--min-valid` option
is a Lab 11 feature and is not available here. Do not publish this teaching
package. All data are synthetic.
