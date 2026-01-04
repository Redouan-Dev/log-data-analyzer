def parse_line(line: str) -> dict | None:
    """
    Parse a single log line into its components.

    Expected format:
    YYYY-MM-DD HH:MM:SS LEVEL message...

    Returns a dict on success, or None if the line is invalid.
    """
    # Remove leading/trailing whitespace
    line = line.strip()
    if not line:
        return None

    parts = line.split(" ", 3)
    if len(parts) < 4:
        return None

    date, time, level, message = parts

    timestamp = f"{date} {time}"

    return {
        "timestamp": timestamp,
        "level": level,
        "message": message,
    }
