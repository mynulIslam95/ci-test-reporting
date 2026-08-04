# CI Test Reporting

Python tooling to analyze failed automated test runs and print simple statistics.

Matches day-to-day test automation work:
run pytest, collect JUnit XML, summarize failures, keep a small CI pipeline green.

## Features
- Sample pytest suite (pass + intentional failure demo mode)
- `scripts/analyze_junit.py` parses JUnit XML and prints:
  - total / passed / failed / skipped
  - failure rate
  - failed test names and messages
- GitHub Actions CI workflow

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# normal green run
pytest -q --junitxml=reports/junit.xml
python scripts/analyze_junit.py reports/junit.xml

# demo with a forced failure for analysis practice
DEMO_FAIL=1 pytest -q --junitxml=reports/junit_fail.xml || true
python scripts/analyze_junit.py reports/junit_fail.xml
```

## Why this project
Test automation teams do not only write tests. They also maintain CI, read failure output, and track flaky or broken cases with clear stats.
