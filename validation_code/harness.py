"""
Shared test runner used by every validation_code/<problem_name>.py script (Linux only).

Each problem script calls run_validation(HEADER, ENTRY_POINT, TESTS), which:
  1. pulls the solution code out of the model's output text (```python block)
  2. runs HEADER + solution once                     -> load errors
  3. correctness pass: runs each test on its own      -> tests passed / total
  4. timing pass: runs all tests N times              -> wall time and CPU time per run
  5. memory pass: runs all tests once with tracemalloc -> peak memory allocated
and prints one JSON object to stdout.

Usage (normally called by run_validation.sh):
    python3 validation_code/<problem_name>.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import argparse
import gc
import json
import os
import re
import resource
import signal
import sys
import time
import tracemalloc

CODE_BLOCK = re.compile(r"```(?:python|py|python3)?[ \t]*\n(.*?)```", re.DOTALL)


class TestTimeout(Exception):
    pass


def _raise_timeout(signum, frame):
    raise TestTimeout()


def extract_code(output_text: str):
    blocks = CODE_BLOCK.findall(output_text)
    if blocks:
        return blocks[-1]
    if "class Solution" in output_text:
        return output_text
    return None


def run_all_tests(namespace, entry_point, compiled_tests):
    """Run every test once and ignore results (used by the timing and memory passes)."""
    for test in compiled_tests:
        namespace["candidate"] = eval(entry_point, namespace)
        try:
            exec(test, namespace)
        except Exception:
            pass


def run_validation(header: str, entry_point: str, tests: list):
    parser = argparse.ArgumentParser()
    parser.add_argument("output_text_file")
    parser.add_argument("--runs", type=int, default=20, help="timing runs")
    parser.add_argument("--timeout", type=float, default=10, help="seconds allowed per test")
    args = parser.parse_args()

    result = {
        "status": None,
        "tests_passed": 0,
        "tests_total": len(tests),
        "first_failure": None,
        "runtime_ms_runs": [],
        "cpu_time_ms_runs": [],
        "peak_memory_kb": None,
        "peak_rss_kb": None,
        "error": None,
    }

    # keep anything the solution prints out of our JSON output
    real_stdout = sys.stdout
    sys.stdout = open(os.devnull, "w")
    try:
        validate(header, entry_point, tests, args, result)
    except Exception as error:
        result["status"] = "crashed"
        result["error"] = f"{type(error).__name__}: {error}"[:500]
    finally:
        sys.stdout = real_stdout
        result["peak_rss_kb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        print(json.dumps(result))


def validate(header, entry_point, tests, args, result):
    with open(args.output_text_file, encoding="utf-8") as output_text_file:
        code = extract_code(output_text_file.read())
    if code is None:
        result["status"] = "no_code"
        return

    # 1. load header + solution
    namespace = {"__name__": "solution"}
    try:
        exec(compile(header, "header", "exec"), namespace)
        exec(compile(code, "solution", "exec"), namespace)
        eval(entry_point, namespace)
    except Exception as error:
        result["status"] = "load_error"
        result["error"] = f"{type(error).__name__}: {error}"[:500]
        return
    compiled_tests = [compile(test, f"test_{i}", "exec") for i, test in enumerate(tests)]

    # 2. correctness pass: each test on its own, with a per-test time limit
    signal.signal(signal.SIGALRM, _raise_timeout)
    timed_out = False
    for i, test in enumerate(compiled_tests):
        namespace["candidate"] = eval(entry_point, namespace)  # fresh Solution() per test, like LeetCode
        signal.setitimer(signal.ITIMER_REAL, args.timeout)
        try:
            exec(test, namespace)
            result["tests_passed"] += 1
            failure = None
        except TestTimeout:
            timed_out = True
            failure = "Timeout"
        except AssertionError:
            failure = "WrongAnswer"
        except MemoryError:
            failure = "MemoryError"
        except Exception as error:
            failure = f"{type(error).__name__}: {error}"
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        if failure and result["first_failure"] is None:
            result["first_failure"] = {"test_index": i, "reason": failure[:500]}
        if timed_out:
            break  # remaining tests would likely time out too

    if timed_out:
        result["status"] = "timeout"
        return  # skip timing: a timed-out solution would take runs x timeout
    if result["first_failure"] and result["first_failure"]["reason"] == "MemoryError":
        result["status"] = "memory_limit"
    else:
        result["status"] = "passed" if result["tests_passed"] == len(tests) else "failed"

    # 3. timing pass: all tests, N runs, garbage collector off (like timeit)
    for _ in range(args.runs):
        gc.collect()
        gc.disable()
        wall_start, cpu_start = time.perf_counter_ns(), time.process_time_ns()
        run_all_tests(namespace, entry_point, compiled_tests)
        wall_end, cpu_end = time.perf_counter_ns(), time.process_time_ns()
        gc.enable()
        result["runtime_ms_runs"].append(round((wall_end - wall_start) / 1e6, 4))
        result["cpu_time_ms_runs"].append(round((cpu_end - cpu_start) / 1e6, 4))

    # 4. memory pass: peak bytes allocated while running all tests once
    gc.collect()
    tracemalloc.start()
    run_all_tests(namespace, entry_point, compiled_tests)
    peak_bytes = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    result["peak_memory_kb"] = round(peak_bytes / 1024, 2)
