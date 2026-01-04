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
    
def test_analyze_file_counts_levels(tmp_path):
    log_text = "\n".join([
        "2026-01-04 21:30:10 ERROR Failed login for user=admin ip=1.2.3.4",
        "2026-01-04 21:30:11 INFO User logged out user=admin",
        "this is not a valid log line",
        "2026-01-04 21:30:12 WARN Slow request path=/api",
    ])

    log_file = tmp_path / "sample.log"
    log_file.write_text(log_text, encoding="utf-8")

    from src.analyzer import analyze_file

    summary = analyze_file(str(log_file))

    assert summary["total_lines"] == 4
    assert summary["parsed_lines"] == 3
    assert summary["invalid_lines"] == 1
    assert summary["levels"]["ERROR"] == 1
    assert summary["levels"]["INFO"] == 1
    assert summary["levels"]["WARN"] == 1
