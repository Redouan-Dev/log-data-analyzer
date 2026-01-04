# Log & Data Analyzer

A small Python CLI tool for parsing log files and summarizing key patterns
(e.g., error counts, frequent messages, time windows).

## Planned Features
- Parse common log formats (start with a simple format, then extend)
- Filter by level (INFO/WARN/ERROR)
- Summaries (counts, top messages, time ranges)
- Export results to CSV/JSON

## Usage

Create or point to a log file, then run:

```bat
python -m src.cli path\to\your.log

