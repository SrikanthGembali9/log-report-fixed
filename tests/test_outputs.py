import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_json_exists():
    """Success criterion 1: report.json exists."""
    assert REPORT.exists(), "report.json was not created at /app/report.json"


def test_report_json_is_valid_json():
    """Success criterion 2: report.json is valid JSON."""
    json.loads(REPORT.read_text())


def test_total_requests_is_correct():
    """Success criterion 3: total_requests equals the number of log entries."""
    data = json.loads(REPORT.read_text())
    assert data.get("total_requests") == 6


def test_unique_ips_is_correct():
    """Success criterion 4: unique_ips equals the number of distinct client IP addresses."""
    data = json.loads(REPORT.read_text())
    assert data.get("unique_ips") == 3


def test_top_path_is_correct():
    """Success criterion 5: top_path is the most frequently requested URL path."""
    data = json.loads(REPORT.read_text())
    assert data.get("top_path") == "/index.html"

