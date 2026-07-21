# from pathlib import Path


# def test_report_exists():
#     """The agent produced a report file."""
#     assert Path("/app/report.json").exists(), "no report.json found"


# def test_report_nonempty():
#     """The report file is not empty."""
#     assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


# import json
# from pathlib import Path

# def test_report():
#     report = json.loads(Path("/app/report.json").read_text())

#     assert report["total_requests"] == EXPECTED_TOTAL
#     assert report["unique_ips"] == EXPECTED_UNIQUE
#     assert report["top_path"] == EXPECTED_TOP_PATH

import json
from pathlib import Path

REPORT = Path("/app/report.json")

def test_report_exists():
    assert REPORT.exists(), "report.json not found"

def test_report_contents():
    data = json.loads(REPORT.read_text())

    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"