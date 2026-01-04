# Log & Data Analyzer

A Python command-line tool for parsing log files and generating useful summaries
such as error counts, log level distributions, and structured field extraction.

This project focuses on text parsing, data validation, and building a clear,
testable CLI workflow.

---

## Features

- Parse structured log lines with timestamps, levels, and messages
- Validate log format and ignore invalid lines
- Extract key-value fields from log messages (e.g. `user=admin ip=1.2.3.4`)
- Count log entries by level (INFO, WARN, ERROR, etc.)
- Generate a summary of parsed vs invalid lines
- Optional JSON output for programmatic use

---

## Requirements

- Python 3.10 or higher

This project uses only the Python standard library.

---

## Log Format

The parser expects log lines in the following format:

```text
YYYY-MM-DD HH:MM:SS LEVEL message...
```

Example:
```text
2026-01-04 21:30:10 ERROR Failed login for user=admin ip=1.2.3.4
```

---

## Usage

Run commands from the project root using `python -m`.

### Analyze a log file
```bat
python -m src.cli sample.log
```

### Output results as JSON
```bat
python -m src.cli sample.log --json
```

---

## Example Output

```text
Summary
-------
Total lines  : 4
Parsed lines : 3
Invalid lines: 1

Counts by level
---------------
ERROR    1
INFO     1
WARN     1
```

### JSON output
```json
{
  "total_lines": 4,
  "parsed_lines": 3,
  "invalid_lines": 1,
  "levels": {
    "ERROR": 1,
    "INFO": 1,
    "WARN": 1
  }
}
```

---

## Project Structure

```text
log-data-analyzer/
├── src/
│   ├── __init__.py
│   ├── analyzer.py
│   └── cli.py
├── tests/
│   └── test_analyzer.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## What This Project Demonstrates

- Parsing and validating structured text data
- Defensive programming and error handling
- Writing unit tests with pytest
- Designing a clear CLI interface
- Incremental development with meaningful Git commits

---

## Notes

- Invalid log lines are safely ignored and counted.
- The project is designed to be easily extended with new log formats or outputs.

---

## License

This project is open for educational use.
