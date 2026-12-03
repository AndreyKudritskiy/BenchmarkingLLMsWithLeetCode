"""
Sends every prompt in data/prompts.json to one model and records the API response data.

input:  data/prompts.json (made by Prompt_builder.py)
output: response_data/LeetCode90_<model_name>_<effort>.json

Usage:
    python API_Connector.py --model claude
    python API_Connector.py --model chatgpt --effort high
    python API_Connector.py --model gemini --limit 3

Re-running the same command skips prompts that already succeeded and retries ones that errored.
"""

import argparse
import json
import os
import time
from datetime import datetime

from dotenv import load_dotenv

load_dotenv()

PROMPTS_PATH = "data/prompts.json"
OUTPUT_DIR = "response_data"
MAX_OUTPUT_TOKENS = 10000

MODEL_IDS = {
    "claude": os.getenv("CLAUDE_MODEL", "claude-opus-5-5"),
    "chatgpt": os.getenv("OPENAI_MODEL", "gpt-6.2-astra"),
    "gemini": os.getenv("GEMINI_MODEL", "gemini-4-neon"),
}


def call_claude(prompt: str, effort: str) -> dict:
    import anthropic

    client = anthropic.Anthropic()
    start_time = time.perf_counter()
    response = client.messages.create(
        model=MODEL_IDS["claude"],
        max_tokens=MAX_OUTPUT_TOKENS,
        messages=[{"role": "user", "content": prompt}],
        output_config={"effort": effort},
    )
    elapsed_seconds = time.perf_counter() - start_time

    usage = response.usage
    details = usage.output_tokens_details
    reasoning_tokens = (details.thinking_tokens if details else None) or 0
    stop_reasons = {"end_turn": "complete", "max_tokens": "max_tokens", "refusal": "refusal"}
    return {
        "model_version": response.model,
        "output_text": "".join(block.text for block in response.content if block.type == "text"),
        "stop_reason": stop_reasons.get(response.stop_reason, "other"),
        "input_tokens": usage.input_tokens,
        "output_tokens": usage.output_tokens - reasoning_tokens,
        "reasoning_tokens": reasoning_tokens,
        "cached_input_tokens": usage.cache_read_input_tokens or 0,
        "elapsed_seconds": round(elapsed_seconds, 3),
    }


def call_chatgpt(prompt: str, effort: str) -> dict:
    from openai import OpenAI

    client = OpenAI()
    start_time = time.perf_counter()
    response = client.responses.create(
        model=MODEL_IDS["chatgpt"],
        input=prompt,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        reasoning={"effort": effort},
    )
    elapsed_seconds = time.perf_counter() - start_time

    usage = response.usage
    reasoning_tokens = usage.output_tokens_details.reasoning_tokens or 0
    if response.status == "completed":
        stop_reason = "complete"
    elif response.incomplete_details and response.incomplete_details.reason == "max_output_tokens":
        stop_reason = "max_tokens"
    elif response.incomplete_details and response.incomplete_details.reason == "content_filter":
        stop_reason = "refusal"
    else:
        stop_reason = "other"
    return {
        "model_version": response.model,
        "output_text": response.output_text,
        "stop_reason": stop_reason,
        "input_tokens": usage.input_tokens,
        "output_tokens": usage.output_tokens - reasoning_tokens,
        "reasoning_tokens": reasoning_tokens,
        "cached_input_tokens": usage.input_tokens_details.cached_tokens or 0,
        "elapsed_seconds": round(elapsed_seconds, 3),
    }


def call_gemini(prompt: str, effort: str) -> dict:
    from google import genai

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    start_time = time.perf_counter()
    response = client.models.generate_content(
        model=MODEL_IDS["gemini"],
        contents=prompt,
        config={
            "max_output_tokens": MAX_OUTPUT_TOKENS,
            "thinking_config": {"thinking_level": effort.upper()},
        },
    )
    elapsed_seconds = time.perf_counter() - start_time

    usage = response.usage_metadata
    finish_reason = response.candidates[0].finish_reason.name if response.candidates else None
    stop_reasons = {
        "STOP": "complete",
        "MAX_TOKENS": "max_tokens",
        "SAFETY": "refusal",
        "PROHIBITED_CONTENT": "refusal",
    }
    return {
        "model_version": response.model_version,
        "output_text": response.text,
        "stop_reason": stop_reasons.get(finish_reason, "other"),
        "input_tokens": usage.prompt_token_count,
        "output_tokens": usage.candidates_token_count or 0,
        "reasoning_tokens": usage.thoughts_token_count or 0,
        "cached_input_tokens": usage.cached_content_token_count or 0,
        "elapsed_seconds": round(elapsed_seconds, 3),
    }


CALL_FUNCTIONS = {"claude": call_claude, "chatgpt": call_chatgpt, "gemini": call_gemini}


def load_results(path: str, model_name: str, effort: str) -> dict:
    if not os.path.exists(path):
        return {
            "model_name": model_name,
            "requested_model": MODEL_IDS[model_name],
            "prompts_file": PROMPTS_PATH,
            "settings": {"max_output_tokens": MAX_OUTPUT_TOKENS, "effort": effort},
            "responses": [],
        }
    with open(path, encoding="utf-8") as results_file:
        results = json.load(results_file)
    if results["requested_model"] != MODEL_IDS[model_name]:
        raise SystemExit(
            f"{path} was made with {results['requested_model']}, not {MODEL_IDS[model_name]}. "
            "Rename or move that file first."
        )
    return results


def save_results(path: str, results: dict):
    with open(path, "w", encoding="utf-8") as results_file:
        json.dump(results, results_file, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(description="Collect model responses for every prompt.")
    parser.add_argument("--model", required=True, choices=CALL_FUNCTIONS)
    parser.add_argument("--effort", default="low", choices=["low", "medium", "high"])
    parser.add_argument("--limit", type=int, help="only send the first N prompts (for trial runs)")
    args = parser.parse_args()

    with open(PROMPTS_PATH, encoding="utf-8") as prompts_file:
        prompts = json.load(prompts_file)[: args.limit]

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = f"{OUTPUT_DIR}/LeetCode90_{args.model}_{args.effort}.json"
    results = load_results(output_path, args.model, args.effort)
    completed_task_ids = {r["task_id"] for r in results["responses"] if r["error"] is None}
    call_model = CALL_FUNCTIONS[args.model]

    for prompt_number, prompt in enumerate(prompts, start=1):
        task_id = prompt["task_id"]
        if task_id in completed_task_ids:
            continue

        record = {"task_id": task_id, "timestamp": datetime.now().isoformat(timespec="seconds")}
        try:
            record.update(call_model(prompt["prompt"], args.effort))
            record["error"] = None
            status = f"{record['stop_reason']}, {record['elapsed_seconds']}s"
        except Exception as error:
            record["error"] = f"{type(error).__name__}: {error}"
            status = f"ERROR {record['error'][:120]}"

        # replace any earlier errored record for this task, then save after every call
        results["responses"] = [r for r in results["responses"] if r["task_id"] != task_id]
        results["responses"].append(record)
        save_results(output_path, results)
        print(f"[{prompt_number}/{len(prompts)}] {task_id}: {status}")

    errors = sum(r["error"] is not None for r in results["responses"])
    print(f"Saved {len(results['responses'])} responses ({errors} errors) to {output_path}")


if __name__ == "__main__":
    main()