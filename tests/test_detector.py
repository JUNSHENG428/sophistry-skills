from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from sophistry_skills.detector import SophistryDetector


def test_detector_finds_multiple_patterns() -> None:
    detector = SophistryDetector()
    report = detector.analyze("你懂什么？领导都发话了，大家都这么做。")

    assert report.match_count >= 3
    matched_types = {finding.sophistry_type for finding in report.findings}
    assert "假虎张威（滥用权威）" in matched_types
    assert "恶言泼语（人身攻击）" in matched_types


def test_detector_returns_empty_report_for_plain_statement() -> None:
    detector = SophistryDetector()
    report = detector.analyze("这个结论需要更多数据，我们先核对样本和定义。")

    assert report.match_count == 0
    assert "未发现明显的高置信诡辩模式" in report.to_text()


def test_cli_json_output() -> None:
    command = [
        sys.executable,
        str(PROJECT_ROOT / "tools" / "sophistry_detector.py"),
        "--json",
        "--pretty",
        "你懂什么？领导都发话了。",
    ]
    completed = subprocess.run(
        command,
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )

    payload = json.loads(completed.stdout)
    assert payload["match_count"] >= 2
    assert any(item["type"] == "假虎张威（滥用权威）" for item in payload["matches"])


def test_cli_file_batch_mode(tmp_path: Path) -> None:
    input_file = tmp_path / "samples.txt"
    input_file.write_text(
        "# comment line\n你懂什么？\n大家都这么做。\n\n为什么你不承认？\n",
        encoding="utf-8",
    )

    command = [
        sys.executable,
        str(PROJECT_ROOT / "tools" / "sophistry_detector.py"),
        "--json",
        "--pretty",
        "--file",
        str(input_file),
    ]
    completed = subprocess.run(
        command,
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )

    payload = json.loads(completed.stdout)
    assert isinstance(payload, list)
    assert len(payload) == 3
