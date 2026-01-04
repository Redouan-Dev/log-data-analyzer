from datetime import datetime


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
    }
