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
