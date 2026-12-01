#!/usr/bin/env python3
"""Check media-test traces: every result traces to a valid step, and every step to its requirement.

Usage: python3 -I plan/kit/tasks/media-test/trace_check.py work/media-test/*/trace.csv
Exits 1 if any error is found. Standard library only.
"""
import csv
import sys
from collections import defaultdict

# Which requirements each step may serve (README §5).
STEP_REQS = {
    "E1": {"R5", "R6"}, "E2": {"R1"}, "E3": {"R2", "R5"}, "E4": {"R2", "R8"},
    "E5": {"R2", "R3", "R7"}, "E6": {"R4"}, "E7": {"R6"}, "E8": {"R7"}, "E9": {"R8"}, "E10": {"R9"},
}
REQS = [f"R{i}" for i in range(1, 10)]
ITEMS = [f"M{i}" for i in range(1, 12)]
RESULTS = {"Y", "link", "placeholder", "N", "n/a", "bytes", "pass", "fail"}


def check(path):
    errors, warnings, latest = [], [], {}
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for n, row in enumerate(rows, start=2):
        where = f"{path}:{n}"
        req, step, result = row.get("req", ""), row.get("step", ""), row.get("result", "")
        if step not in STEP_REQS:
            errors.append(f"{where}: unknown step {step!r}")
        elif req not in STEP_REQS[step]:
            errors.append(f"{where}: step {step} does not serve {req} (serves {', '.join(sorted(STEP_REQS[step]))})")
        if result not in RESULTS:
            errors.append(f"{where}: result {result!r} is not one of {', '.join(sorted(RESULTS))}")
        if result != "n/a" and not row.get("evidence", "").startswith("inbox/"):
            errors.append(f"{where}: evidence must point into inbox/ (local only)")
        if result == "fail":
            warnings.append(f"{where}: {req} FAILED on {row.get('method')}: {row.get('note', '')}")
        key = (req, step, row.get("item", "-"), row.get("method", "-"))
        if key not in latest or int(row.get("round") or 0) >= int(latest[key].get("round") or 0):
            latest[key] = row

    covered = {k[0] for k in latest}
    errors += [f"{path}: no rows for {r}" for r in REQS if r not in covered]
    by_method = defaultdict(set)
    for req, _step, item, method in latest:
        if req == "R2":
            by_method[method].add(item)
    for method, items in sorted(by_method.items()):
        missing = [i for i in ITEMS if i not in items]
        if missing:
            errors.append(f"{path}: R2 method {method} has no result for {', '.join(missing)}")
    pending = sum(1 for r in latest.values() if r.get("verdict") != "ok")
    return errors, warnings, pending, len(latest)


def main(paths):
    total_errors = 0
    for path in paths:
        errors, warnings, pending, results = check(path)
        total_errors += len(errors)
        print(f"{path}: {results} current results, {pending} not yet reviewed ok, {len(errors)} errors")
        for line in errors + warnings:
            print("  " + line)
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) if len(sys.argv) > 1 else (print(__doc__), 2)[1])
