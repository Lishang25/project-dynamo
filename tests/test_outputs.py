import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists_and_valid_json():
    """1. The summary report is written as a valid JSON file to the absolute path `/app/report.json`."""
    assert REPORT_PATH.exists(), f"report not found at {REPORT_PATH}"
    try:
        with open(REPORT_PATH) as f:
            json.load(f)
    except json.JSONDecodeError:
        assert False, "report is not valid JSON"


def test_total_requests():
    """2. The JSON report contains a `total_requests` key showing the total number of request entries in `/app/access.log` (integer)."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert (
        data.get("total_requests") == 6
    ), f"expected total_requests to be 6, got {data.get('total_requests')}"


def test_unique_ips():
    """3. The JSON report contains a `unique_ips` key showing the count of unique client IP addresses (integer)."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert (
        data.get("unique_ips") == 3
    ), f"expected unique_ips to be 3, got {data.get('unique_ips')}"


def test_top_path():
    """4. The JSON report contains a `top_path` key showing the most frequently requested path (string)."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert (
        data.get("top_path") == "/index.html"
    ), f"expected top_path to be '/index.html', got {data.get('top_path')}"

