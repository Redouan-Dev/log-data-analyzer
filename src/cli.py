import argparse
import json
import os
import sys

from src.analyzer import analyze_file


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Log & Data Analyzer")
    parser.add_argument("path", help="Path to the log file")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output the summary as JSON",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    path = args.path

    if not os.path.isfile(path):
        print(f"Error: file not found: {path}")
        return 1

    summary = analyze_file(path)

    if args.json:
        print(json.dumps(summary, indent=2))
        return 0

    # Human-readable output
    print("Summary")
    print("-------")
    print(f"Total lines  : {summary['total_lines']}")
    print(f"Parsed lines : {summary['parsed_lines']}")
    print(f"Invalid lines: {summary['invalid_lines']}")
    print()

    print("Counts by level")
    print("---------------")
    for level in sorted(summary["levels"]):
        print(f"{level:8} {summary['levels'][level]}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
