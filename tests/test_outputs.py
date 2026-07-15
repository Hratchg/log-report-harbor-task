import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground truth for the shipped /app/access.log (6 request lines):
#   paths:      /index.html x3, /about.html x2, /api/login x1
#   client IPs: 192.168.0.1, 192.168.0.2, 10.0.0.5
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def load_report():
    """Read and JSON-parse /app/report.json (shared by the criterion tests)."""
    with REPORT.open() as f:
        return json.load(f)


def test_report_exists_and_is_json_object():
    """Criterion 1: /app/report.json exists and parses as a JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    assert isinstance(load_report(), dict), "report is not a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty request lines."""
    assert load_report().get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    assert load_report().get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 4: top_path equals the single most-requested path."""
    assert load_report().get("top_path") == EXPECTED_TOP_PATH
