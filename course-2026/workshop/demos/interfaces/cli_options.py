"""A separate option-parsing example: choose displayed decimal places."""

import argparse
import sys


def make_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument("--digits", type=int, default=1)
    return parser


def main(argv, seconds):
    parser = make_parser()
    args = parser.parse_args(argv)
    if not seconds:
        return 2
    mean_s = sum(seconds) / len(seconds)
    print(round(mean_s, args.digits))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:], [60, 91, 120]))
