import argparse
import os
import sys

from src.analyzer import analyze_file


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Log & Data Analyzer")
    parser.add_argument("path", help="Path to the log file")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    path = args.path

    if not os.path.isfile(path):
        print(f"Error: file not found: {path}")
        return 1

    summary = analyze_file(path)

    print("Summary")
    print("-------")
    print(f"Total lines  : {summary['total_lines']}")
    print(f"Parsed lines : {summary['parsed_lines']}")
    print(f"Invalid lines: {summary['invalid_lines']}")
    print()

    print("Counts by level")
    print("---------------")
    levels = summary["levels"]
    for level in sorted(levels):
        print(f"{level:8} {levels[level]}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
