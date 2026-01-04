from datetime import datetime


def extract_fields(message: str) -> dict[str, str]:
    """
    Extract key=value fields from a message string.
    Example: "user=admin ip=1.2.3.4" -> {"user": "admin", "ip": "1.2.3.4"}
    """
    fields: dict[str, str] = {}

    for token in message.split():
        if "=" not in token:
            continue

        key, value = token.split("=", 1)
        if not key or not value:
            continue

        fields[key] = value

    return fields


def parse_line(line: str) -> dict | None:
    """
    Parse a single log line into its components.

    Expected format:
    YYYY-MM-DD HH:MM:SS LEVEL message...

    Returns a dict on success, or None if the line is invalid.
    """
    line = line.strip()
    if not line:
        return None

    parts = line.split(" ", 3)
    if len(parts) < 4:
        return None

    date, time, level, message = parts
    timestamp = f"{date} {time}"

    # Validate timestamp (reject impossible dates/times)
    try:
        datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None

    allowed_levels = {"DEBUG", "INFO", "WARN", "WARNING", "ERROR", "CRITICAL"}
    if level not in allowed_levels:
        return None

    return {
        "timestamp": timestamp,
        "level": level,
        "message": message,
        "fields": extract_fields(message),
    }
def analyze_file(path: str) -> dict:
    """
    Analyze a log file and return summary statistics.
    """
    total_lines = 0
    parsed_lines = 0
    invalid_lines = 0
    levels: dict[str, int] = {}

    with open(path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.rstrip("\n")
            total_lines += 1

            parsed = parse_line(line)
            if parsed is None:
                invalid_lines += 1
                continue

            parsed_lines += 1
            level = parsed["level"]
            levels[level] = levels.get(level, 0) + 1

    return {
        "total_lines": total_lines,
        "parsed_lines": parsed_lines,
        "invalid_lines": invalid_lines,
        "levels": levels,
    }
