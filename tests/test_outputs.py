import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def load_report():
    return json.loads(REPORT_PATH.read_text())

def test_report_exists():
    """Criterion 1: the report exists and is valid JSON."""
    assert REPORT_PATH.exists(), "Report file does not exist"
    assert isinstance(load_report(), dict)

def test_total_requests():
    """Criterion 2: total request count matches the report file."""
    assert load_report()["total_requests"] == 6

def test_unique_ips():
    """Criterion 3: unique IP addresses matches the report file."""
    assert load_report()["unique_ips"] == 3

def test_top_path():
    """Criterion 4: most requested path matches the report file."""
    assert load_report()["top_path"] == "/index.html"
