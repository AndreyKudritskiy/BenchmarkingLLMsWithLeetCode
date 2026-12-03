"""
This script generates json prompts that will be used by API_Connector.py

input: data/LeetCode_Sample_Data.csv
output: data/prompts.json, one prompt per problem/row
"""

import ast
import csv
import json

CSV_PATH = "data/LeetCode_Sample_Data.csv"
OUTPUT_PATH = "data/prompts.json"

PROMPT_TEMPLATE = """Solve the following LeetCode problem in Python 3.

Problem:
{problem_description}

Complete this starter code:
```python
{starter_code}
```

Your must return a solution that is as fast as possible, uses the least memmory and runs passes all test cases.
Return only the complete solution in a single ```python code block, with no explanation, otherwise you will fail validation over syntax errors."""


def build_prompt(row: dict) -> dict:
    prompt_text = PROMPT_TEMPLATE.format(
        problem_description=row["problem_description"].strip(),
        starter_code=row["starter_code"].rstrip(),
    )
    return {
        "task_id": row["task_id"],
        "question_id": int(row["question_id"]),
        "difficulty": row["difficulty"],
        "tags": ast.literal_eval(row["tags"]),
        "estimated_date": row["estimated_date"],
        "prompt": prompt_text,
    }


def build_all_prompts() -> list:
    with open(CSV_PATH, encoding="utf-8", newline="") as csv_file:
        return [build_prompt(row) for row in csv.DictReader(csv_file)]


if __name__ == "__main__":
    prompts = build_all_prompts()
    with open(OUTPUT_PATH, "w", encoding="utf-8") as output_file:
        json.dump(prompts, output_file, indent=2, ensure_ascii=False)
    print(f"Saved {len(prompts)} prompts to {OUTPUT_PATH}")
