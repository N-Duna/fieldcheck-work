"""Small command-line interface for the independent runtime-report example."""

import argparse

from runtime_report import report_from_file


def main(argv=None):
    """Read job durations and write their count and mean to a JSON report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="one duration in seconds per line")
    parser.add_argument("output", help="destination JSON report")
    args = parser.parse_args(argv)
    return report_from_file(args.source, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
