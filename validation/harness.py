"""
Shared test runner used by every validation/validation_scripts/<problem_name>.py script (Linux only).
Lives in validation/; the generated scripts add that folder (one up from them) to sys.path to import it.

Each problem script calls run_validation(HEADER, ENTRY_POINT, TESTS), which:
  1. pulls the solution code out of the model's output text (```python block)
  2. runs HEADER + solution once                       -> syntax / load errors
  3. correctness pass: runs each test on its own        -> tests passed / total
     (stops here unless every test passed)
  4. timing pass: runs all tests N times                -> runtime per run
  5. memory pass: runs all tests once with tracemalloc  -> worst-case memory of one call
and prints one JSON object to stdout.

Only the solution's own work is measured. The solution method is wrapped so the clock
and the memory tracker cover just the calls to it, not loading the code, creating
Solution(), building the test inputs or checking the answer.

Every test, in every pass, runs in its own freshly loaded copy of HEADER + solution,
which is thrown away afterwards: caches and global state can't carry over between
tests or runs (no warm-cache speedups), and only one copy is in memory at a time.

Output fields:
  status           passed | failed_tests | timeout | syntax_error | load_error | no_code | crashed
                   | no_valid_tests
                   (timeout = a test ran over --timeout; failed_tests = wrong answers or errors;
                   no_valid_tests = every test of the problem breaks its constraints, so the
                   answer is not judged: see Validation_builder.py)
  tests_passed     tests passed, out of tests_total
  error            first failure, e.g. "test 4: WrongAnswer" (4 = the test's index in the
                   CSV "test" column; tests dropped by Validation_builder.py keep the gaps);
                   null if passed
  runtime_ms_runs  one value per timing run: total time spent inside the solution's
                   calls over all tests, in milliseconds (passed answers only)
  peak_memory_kb   largest extra memory a single call allocated at its peak, on top of
                   what was in use before the call (inputs excluded), over all tests;
                   the worst case (passed answers only)

Usage (normally called by run_validation.py):
    python3 validation/validation_scripts/<problem_name>.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import argparse
import gc
import json
import os
import re
import signal
import sys
import time
import tracemalloc

CODE_BLOCK = re.compile(r"```(?:python|py|python3)?[ \t]*\n(.*?)```", re.DOTALL)


class TestTimeout(BaseException):
    """BaseException, not Exception, so a solution's own `except Exception` can't swallow it."""


def _raise_timeout(signum, frame):
    raise TestTimeout()


def extract_code(output_text: str):
    blocks = CODE_BLOCK.findall(output_text)
    if blocks:
        return blocks[-1]
    if "class Solution" in output_text:
        return output_text
    return None


def load(compiled_header, compiled_code):
    """A fresh namespace with HEADER + solution loaded, sharing nothing with earlier loads."""
    namespace = {"__name__": "solution"}
    exec(compiled_header, namespace)
    exec(compiled_code, namespace)
    return namespace


def run_test(compiled_header, compiled_code, entry_point, test, candidate_wrapper=None):
    """Load a fresh copy of the code, run one test against it, then let the copy go."""
    namespace = load(compiled_header, compiled_code)
    solution_method = eval(entry_point, namespace)
    namespace["candidate"] = candidate_wrapper(solution_method) if candidate_wrapper else solution_method
    exec(test, namespace)


class Timer:
    """Wraps the solution method and adds up the time spent inside its calls."""

    def __init__(self):
        self.total_ns = 0

    def __call__(self, solution_method):
        def timed(*args, **kwargs):
            start = time.perf_counter_ns()
            try:
                return solution_method(*args, **kwargs)
            finally:
                self.total_ns += time.perf_counter_ns() - start
        return timed


class MemoryTracker:
    """Wraps the solution method and keeps the largest extra memory any one call allocated.
    tracemalloc must be running."""

    def __init__(self):
        self.worst_bytes = 0

    def __call__(self, solution_method):
        def tracked(*args, **kwargs):
            in_use_before = tracemalloc.get_traced_memory()[0]
            tracemalloc.reset_peak()
            try:
                return solution_method(*args, **kwargs)
            finally:
                peak = tracemalloc.get_traced_memory()[1]
                self.worst_bytes = max(self.worst_bytes, peak - in_use_before)
        return tracked


def run_validation(header: str, entry_point: str, tests: dict):
    """tests: {index of the test in the CSV "test" column: one assert statement}"""
    parser = argparse.ArgumentParser()
    parser.add_argument("output_text_file")
    parser.add_argument("--runs", type=int, default=30, help="timing runs")
    parser.add_argument("--timeout", type=float, default=10, help="seconds allowed per test")
    args = parser.parse_args()

    result = {
        "status": None,
        "tests_passed": 0,
        "tests_total": len(tests),
        "error": None,
        "runtime_ms_runs": None,
        "peak_memory_kb": None,
    }

    # keep anything the solution prints out of our JSON output
    real_stdout = sys.stdout
    sys.stdout = open(os.devnull, "w")
    try:
        validate(header, entry_point, tests, args, result)
    except BaseException as error:
        result["status"] = "crashed"
        result["error"] = f"{type(error).__name__}: {error}"[:500]
    finally:
        sys.stdout = real_stdout
        print(json.dumps(result))


def validate(header, entry_point, tests, args, result):
    if not tests:
        result["status"] = "no_valid_tests"  # every test breaks the constraints: nothing to judge the answer on
        return
    with open(args.output_text_file, encoding="utf-8") as output_text_file:
        code = extract_code(output_text_file.read())
    if code is None:
        result["status"] = "no_code"
        return

    # 1. load header + solution once, to catch syntax / load errors
    compiled_header = compile(header, "header", "exec")
    try:
        compiled_code = compile(code, "solution", "exec")
        eval(entry_point, load(compiled_header, compiled_code))
    except SyntaxError as error:
        result["status"] = "syntax_error"
        result["error"] = f"{type(error).__name__}: {error}"[:500]
        return
    except Exception as error:
        result["status"] = "load_error"
        result["error"] = f"{type(error).__name__}: {error}"[:500]
        return
    compiled_tests = {i: compile(test, f"test_{i}", "exec") for i, test in tests.items()}

    # 2. correctness pass: each test on its own, in a fresh namespace, with a per-test time limit
    signal.signal(signal.SIGALRM, _raise_timeout)
    timed_out = False
    for i, test in compiled_tests.items():
        failure = None
        try:
            signal.setitimer(signal.ITIMER_REAL, args.timeout)
            run_test(compiled_header, compiled_code, entry_point, test)
        except TestTimeout:
            failure = f"Timeout after {args.timeout:g}s (remaining tests skipped)"
            timed_out = True
        except AssertionError:
            failure = "WrongAnswer"
        except Exception as error:
            failure = f"{type(error).__name__}: {error}"
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        if failure is None:
            result["tests_passed"] += 1
        elif result["error"] is None:
            result["error"] = f"test {i}: {failure}"[:500]
        if timed_out:
            break  # remaining tests would likely time out too

    if result["tests_passed"] < len(tests):
        result["status"] = "timeout" if timed_out else "failed_tests"
        return  # failed answers are not timed or measured
    result["status"] = "passed"

    # 3. timing pass: all tests, N runs; only time inside the solution's calls is counted.
    #    The garbage collector stays on (unlike timeit) so garbage from one solution can't
    #    pile up and hit the memory limit; it is cleared before each run so every run starts alike.
    result["runtime_ms_runs"] = []
    for _ in range(args.runs):
        gc.collect()
        timer = Timer()
        for test in compiled_tests.values():
            run_test(compiled_header, compiled_code, entry_point, test, timer)
        result["runtime_ms_runs"].append(round(timer.total_ns / 1e6, 4))

    # 4. memory pass: all tests once, worst-case extra memory of a single call
    gc.collect()
    memory = MemoryTracker()
    tracemalloc.start()
    try:
        for test in compiled_tests.values():
            run_test(compiled_header, compiled_code, entry_point, test, memory)
    finally:
        tracemalloc.stop()
    result["peak_memory_kb"] = round(memory.worst_bytes / 1024, 2)
