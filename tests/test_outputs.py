import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open() as report_file:
        return json.load(report_file)


def test_report_schema():
    """Criterion 1: /app/report.json exists and has exactly the required JSON fields and types."""
    assert REPORT_PATH.exists(), "no report.json found"
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty access log lines."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    assert load_report()["top_path"] == "/index.html"
