from src.analyzer import parse_line


def test_parse_valid_log_line():
    line = "2026-01-04 21:30:10 ERROR Failed login for user=admin ip=1.2.3.4"

    result = parse_line(line)

    assert result is not None
    assert result["timestamp"] == "2026-01-04 21:30:10"
    assert result["level"] == "ERROR"
    assert "Failed login" in result["message"]


def test_parse_invalid_log_line_returns_none():
    invalid_lines = [
        "",
        "just some random text",
        "2026-01-04 ERROR missing time",
        "2026-01-04 21:30:10 Missing level",
        "2026-13-40 99:99:99 ERROR impossible date",
        "2026-01-04 21:30:10 RANDOMLEVEL message",
    ]

    for line in invalid_lines:
        assert parse_line(line) is None


def test_parse_extracts_key_value_fields():
    line = "2026-01-04 21:30:10 ERROR Failed login for user=admin ip=1.2.3.4"

    result = parse_line(line)

    assert result is not None
    assert result["fields"]["user"] == "admin"
    assert result["fields"]["ip"] == "1.2.3.4"
