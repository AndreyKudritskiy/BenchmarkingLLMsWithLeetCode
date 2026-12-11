"""
This script generates one validation script per LeetCode problem, used by validation/run_validation.py

input:  data/LeetCode_Sample_Data.csv
output: validation/validation_scripts/<problem_name>.py (one per row; shared logic lives in validation/harness.py)
        validation/dropped_tests.csv (one row per test case left out, and why)

Test cases whose input breaks the problem's stated constraints are left out (checks in Constraint_checks.py):
the models were told such inputs cannot happen, so an answer should not pass or fail because of them.
Kept tests keep their index from the CSV "test" column, so "test 17" in a result is always the CSV's test 17.
"""

import ast
import csv
import os

from Constraint_checks import broken_constraints

CSV_PATH = "data/LeetCode_Sample_Data.csv"
OUTPUT_DIR = "validation/validation_scripts"
DROPPED_PATH = "validation/dropped_tests.csv"

# The CSV header does `from operator import *` and `from math import *`, which replace the
# built-in pow with a 2-argument version, so a correct pow(base, exp, mod) would crash.
# The models never saw this header (prompts only show the starter code), so restore the built-in.
HEADER_FIXES = "\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

SCRIPT_TEMPLATE = '''"""
Validation for LeetCode problem: {task_id} (question {question_id}, {difficulty})

Usage:
    python3 {task_id}.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = {entry_point!r}

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = {header!r}

# {test_count} of the CSV's {csv_test_count} test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): {dropped}
TESTS = {{
{tests}
}}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
'''


def split_tests(test_code: str) -> list:
    """Turn `def check(candidate): assert ...; assert ...` into a list of single assert statements."""
    check_function = ast.parse(test_code).body[0]
    return check_function.body


def test_inputs(test: ast.Assert) -> dict:
    """The keyword arguments of `assert candidate(a=..., b=...) == expected`."""
    return {keyword.arg: ast.literal_eval(keyword.value) for keyword in test.test.left.keywords}


def build_script(row: dict, dropped_rows: list) -> str:
    tests = split_tests(row["test"])
    kept, dropped = {}, []
    for index, test in enumerate(tests):
        broken = broken_constraints(row["task_id"], test_inputs(test))
        if broken:
            dropped.append(index)
            dropped_rows.append({"task_id": row["task_id"], "test_index": index, "reason": "; ".join(broken)})
        else:
            kept[index] = ast.unparse(test)
    return SCRIPT_TEMPLATE.format(
        task_id=row["task_id"],
        question_id=row["question_id"],
        difficulty=row["difficulty"],
        entry_point=row["entry_point"],
        header=row["prompt"] + HEADER_FIXES,
        test_count=len(kept),
        csv_test_count=len(tests),
        dropped=dropped or "none",
        tests="\n".join(f"    {index}: {test!r}," for index, test in kept.items()),
    )


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(CSV_PATH, encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))
    dropped_rows = []
    for row in rows:
        with open(f"{OUTPUT_DIR}/{row['task_id']}.py", "w", encoding="utf-8", newline="\n") as script_file:
            script_file.write(build_script(row, dropped_rows))
    with open(DROPPED_PATH, "w", encoding="utf-8", newline="") as dropped_file:
        writer = csv.DictWriter(dropped_file, fieldnames=["task_id", "test_index", "reason"])
        writer.writeheader()
        writer.writerows(dropped_rows)

    print(f"Saved {len(rows)} validation scripts to {OUTPUT_DIR}/")
    print(f"Left out {len(dropped_rows)} test cases that break their problem's constraints, "
          f"in {len({r['task_id'] for r in dropped_rows})} problems (list: {DROPPED_PATH})")
