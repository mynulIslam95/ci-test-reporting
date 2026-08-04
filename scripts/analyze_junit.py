#!/usr/bin/env python3
"""Analyze pytest JUnit XML and print failure statistics."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def analyze(path: Path) -> int:
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 2

    root = ET.parse(path).getroot()
    # pytest may emit <testsuites> or <testsuite>
    suites = root.findall("testsuite")
    if root.tag == "testsuite":
        suites = [root]

    total = passed = failed = skipped = errors = 0
    failures: list[tuple[str, str]] = []

    for suite in suites:
        total += int(suite.attrib.get("tests", 0))
        failed += int(suite.attrib.get("failures", 0))
        errors += int(suite.attrib.get("errors", 0))
        skipped += int(suite.attrib.get("skipped", 0))
        for case in suite.findall("testcase"):
            name = f"{case.attrib.get('classname', '')}::{case.attrib.get('name', '')}"
            fail_node = case.find("failure")
            err_node = case.find("error")
            if fail_node is not None:
                msg = (fail_node.attrib.get("message") or fail_node.text or "").strip()
                failures.append((name, msg[:200]))
            elif err_node is not None:
                msg = (err_node.attrib.get("message") or err_node.text or "").strip()
                failures.append((name, msg[:200]))

    passed = total - failed - errors - skipped
    denom = max(total, 1)
    fail_rate = (failed + errors) / denom * 100

    print("=== Test Run Statistics ===")
    print(f"file:     {path}")
    print(f"total:    {total}")
    print(f"passed:   {passed}")
    print(f"failed:   {failed}")
    print(f"errors:   {errors}")
    print(f"skipped:  {skipped}")
    print(f"fail_rate:{fail_rate:.1f}%")
    if failures:
        print("\n=== Failed / Error Cases ===")
        for name, msg in failures:
            print(f"- {name}")
            if msg:
                print(f"  {msg}")
    else:
        print("\nNo failures detected.")
    return 0 if (failed + errors) == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze JUnit XML test reports")
    parser.add_argument("junit_xml", type=Path, help="Path to junit.xml")
    args = parser.parse_args()
    return analyze(args.junit_xml)


if __name__ == "__main__":
    raise SystemExit(main())
