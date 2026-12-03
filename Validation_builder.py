"""
This script generates one validation script per LeetCode problem, used by run_validation.sh

input:  data/LeetCode_Sample_Data.csv
output: .validation_code/<problem_name>.py (one per row; shared logic lives in .validation_code/_harness.py)
"""

import ast
import csv
import os

CSV_PATH = "data/LeetCode_Sample_Data.csv"
OUTPUT_DIR = ".validation_code"

SCRIPT_TEMPLATE = '''"""
Validation for LeetCode problem: {task_id} (question {question_id}, {difficulty})

Usage:
    python3 {task_id}.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

from _harness import run_validation

ENTRY_POINT = {entry_point!r}

# imports and helpers the solution runs with (from the CSV "prompt" column)
HEADER = {header!r}

# {test_count} test cases, one assert each (from the CSV "test" column)
TESTS = [
{tests}
]

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
'''


def split_tests(test_code: str) -> list:
    """Turn `def check(candidate): assert ...; assert ...` into a list of single asserts."""
    check_function = ast.parse(test_code).body[0]
    return [ast.unparse(statement) for statement in check_function.body]


def build_script(row: dict) -> str:
    tests = split_tests(row["test"])
    return SCRIPT_TEMPLATE.format(
        task_id=row["task_id"],
        question_id=row["question_id"],
        difficulty=row["difficulty"],
        entry_point=row["entry_point"],
        header=row["prompt"],
        test_count=len(tests),
        tests="\n".join(f"    {test!r}," for test in tests),
    )


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(CSV_PATH, encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))
    for row in rows:
        with open(f"{OUTPUT_DIR}/{row['task_id']}.py", "w", encoding="utf-8", newline="\n") as script_file:
            script_file.write(build_script(row))
    print(f"Saved {len(rows)} validation scripts to {OUTPUT_DIR}/")
