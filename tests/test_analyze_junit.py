from pathlib import Path

from scripts.analyze_junit import analyze


SAMPLE_XML = """<?xml version="1.0" encoding="utf-8"?>
<testsuite name="pytest" tests="3" failures="1" errors="0" skipped="0">
  <testcase classname="tests.test_a" name="test_ok" time="0.01"/>
  <testcase classname="tests.test_a" name="test_bad" time="0.01">
    <failure message="assert False">assert False</failure>
  </testcase>
  <testcase classname="tests.test_a" name="test_ok2" time="0.01"/>
</testsuite>
"""


def test_analyze_counts(tmp_path, capsys):
    report = tmp_path / "junit.xml"
    report.write_text(SAMPLE_XML, encoding="utf-8")
    code = analyze(report)
    out = capsys.readouterr().out
    assert code == 1
    assert "total:    3" in out
    assert "failed:   1" in out
    assert "test_bad" in out
