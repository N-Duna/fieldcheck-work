"""Keep runtime-report JSON separate from configurable diagnostic messages."""

import argparse
import json
import logging

from runtime_math import mean_seconds

logger = logging.getLogger(__name__)


def make_report(seconds):
    logger.debug("Input seconds: %s", seconds)
    report = {"jobs": len(seconds), "mean_seconds": mean_seconds(seconds)}
    logger.info("Summarized %d jobs", len(seconds))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true", help="Include DEBUG events")
    parser.add_argument("--log-file", help="Append diagnostics here instead of stderr")
    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s",
        filename=args.log_file,
        encoding="utf-8",
    )
    print(json.dumps(make_report([60, 90, 120])))


if __name__ == "__main__":
    main()
