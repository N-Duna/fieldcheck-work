"""Deliberately faulty unit conversion for the debugger demonstration."""

import argparse

from runtime_math import mean_seconds


def minutes_report(seconds, debug=False):
    if debug:
        breakpoint()
    mean_s = mean_seconds(seconds)
    mean_min = mean_s / 100
    return f"Mean runtime: {mean_min:g} min"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--debug", action="store_true", help="Pause before calculating")
    args = parser.parse_args(argv)
    print(minutes_report([60, 90, 120], debug=args.debug))


if __name__ == "__main__":
    main()
