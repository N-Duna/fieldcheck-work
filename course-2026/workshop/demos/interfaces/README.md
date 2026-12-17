# Dictionaries and command-line interfaces

These separate runtime examples teach the syntax used by the course. They do
not implement Fieldcheck's summary or its `--min-valid` feature.

From `fieldcheck-work`, with `course-2026` beside it, use the existing locked
workshop environment:

```sh
uv run --locked python ../course-2026/workshop/demos/interfaces/dictionary_demo.py
uv run --locked python ../course-2026/workshop/demos/interfaces/cli_options.py
uv run --locked python ../course-2026/workshop/demos/interfaces/cli_options.py --digits 2
uv run --locked python -m pytest ../course-2026/workshop/demos/interfaces -q
```

The dictionary demonstration prints `{'name': 'thermal', 'hours': 1.5}` and then
`1.5`. A dictionary maps each key to a value: braces contain comma-separated
`key: value` pairs, and `record["hours"]` looks up one value by key.

The CLI prints `90.3` with its default of one decimal place and `90.33` with
`--digits 2`. Both commands exit `0`. The four tests pass. The example rounds
only the displayed mean; it does not change the input durations.

`ArgumentParser()` creates an argument parser. `add_argument` declares an option;
`type=int` converts its string value to an integer and `default=1` supplies the
omitted value. `parse_args` receives a list of strings, such as
`["--digits", "2"]`, and returns an object with the named attribute `args.digits`.
The list omits the program's name. `[]` represents no options.

Run the rejection separately:

```sh
uv run --locked python ../course-2026/workshop/demos/interfaces/cli_options.py --digits many
```

It prints a usage/error message to stderr and exits `2`. In a direct Python
call, parsing raises `SystemExit(2)`: it does not return a status from `main`.
`pytest.raises(SystemExit)` captures that exception; `error.value.code` is `2`.
An unknown option also follows this error path, so success/default checks are
needed to establish that an option actually works.

By contrast, the direct call `main([], [])` parses successfully and returns `2`
because the input data are empty. It prints no result. That validation comes
before the output operation; the same ordering principle applies before writing
a report file. The command-line wrapper uses `raise SystemExit(main(...))` to
turn the returned status into a process exit code. `sys.argv[1:]` supplies the
shell arguments without the script name; learners do not need to edit this
wrapper for the capstone.

The `capsys` fixture in the complete tests captures stdout and stderr so the
demo can verify both the status and printed output. The slides focus on the
two distinct failure mechanisms; writing Fieldcheck's tests remains the lab task.

References: [Python dictionaries](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries)
and [argparse](https://docs.python.org/3.12/library/argparse.html).
