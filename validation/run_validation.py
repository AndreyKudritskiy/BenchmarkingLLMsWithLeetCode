"""
Runs every model answer in one response_data/LeetCode90_<model>_<effort>.json through its
validation/validation_scripts/<problem_name>.py script, on two reserved logical CPUs (3 and 7) with a 1 GB memory
limit and no network, and appends one row per answer to validation/validation_runs.jsonl.
The response files are only read, never changed. Setup: see validation/validation_setup.md.

Usage (from the project root, with the project's virtual environment .venv; answers run with
the same interpreter, so they see exactly the packages installed in .venv):
    .venv/bin/python validation/run_validation.py response_data/LeetCode90_claude_low.json
    for f in response_data/LeetCode90_*.json; do .venv/bin/python validation/run_validation.py "$f"; done

Before running, every module the answers import is checked. If one is not installed in .venv,
nothing runs: a missing package would otherwise be recorded as the answer's load_error.

validation_runs.jsonl columns (see harness.py for exactly what is measured):
    task_id, model, model_version, effort, status, tests_passed, tests_total, error,
    validated_at, runtime_ms_runs, peak_memory_kb
    status: passed | failed_tests | timeout | syntax_error | load_error | no_code | memory_limit | crashed
            | no_valid_tests (every test of the problem breaks its constraints; see Validation_builder.py)

An answer that fails is recorded once and skipped afterwards, except a load_error caused by a
module that was missing then and is installed now (an environment fault, not the answer's): that
answer is run again and its new row added. An answer that passed is run again on every call,
adding a new row each time.

Load in pandas:
    df = pd.read_json("validation/validation_runs.jsonl", lines=True)
    runs = df[df.status == "passed"].explode("runtime_ms_runs")   # one row per timing run
"""

import ast
import importlib.metadata
import importlib.util
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
from datetime import datetime

from harness import extract_code  # same folder; the same rule the validation scripts use to find the code

RUNS = 30            # timing runs per answer
TIMEOUT = 10         # seconds allowed per test case
HARD_TIMEOUT = 600   # seconds allowed per answer in total; the process is killed after that
CPU_CORES = [3, 7]   # CPUs the code is pinned to: both threads of one reserved physical core, so answers
                     # that use multi-threading or parallelism can run two threads at once
MEMORY_LIMIT = "1G"  # hard memory limit for the code (swap disabled)

VALIDATION_DIR = os.path.dirname(os.path.abspath(__file__))  # the validation/ folder this script lives in
SCRIPTS_DIR = os.path.join(VALIDATION_DIR, "validation_scripts")
RUNS_PATH = os.path.join(VALIDATION_DIR, "validation_runs.jsonl")
SETTINGS_PATH = os.path.join(VALIDATION_DIR, "validation_settings.json")
VENV_DIR = os.path.join(os.path.dirname(VALIDATION_DIR), ".venv")  # the project's virtual environment

# third-party packages answers may use: the dataset's header imports sortedcontainers, and numpy is
# available in LeetCode's Python 3 environment. Their versions are saved in validation_settings.json.
REQUIRED_PACKAGES = ["numpy", "sortedcontainers"]
# modules answers import that are deliberately NOT installed (e.g. not real packages); answers that
# import them fail as load_error instead of stopping the run. Add a name here only on purpose.
ALLOWED_MISSING_MODULES = set()

ISOLATION = ["systemd-run", "--user", "--scope", "--quiet", "-p", f"MemoryMax={MEMORY_LIMIT}", "-p", "MemorySwapMax=0",
             "unshare", "--net", "--map-root-user",
             "taskset", "--cpu-list", ",".join(map(str, CPU_CORES))]


def run_answer(task_id, answer_path):
    """Run one answer through its validation script; always returns a result dict with a status."""
    command = ISOLATION + [sys.executable, os.path.join(SCRIPTS_DIR, f"{task_id}.py"), answer_path,
                           "--runs", str(RUNS), "--timeout", str(TIMEOUT)]
    try:
        process = subprocess.run(command, capture_output=True, text=True, timeout=HARD_TIMEOUT)
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "error": f"killed after {HARD_TIMEOUT}s total (HARD_TIMEOUT)"}
    try:
        return json.loads(process.stdout.strip().splitlines()[-1])
    except (IndexError, json.JSONDecodeError):  # killed before printing a result
        status = "memory_limit" if process.returncode in (-9, 137) else "crashed"
        return {"status": status, "error": f"exit code {process.returncode} | {process.stderr.strip()[-300:]}"}


def is_installed(module):
    """True if `module` can be imported by this interpreter (the one the answers run with)."""
    return importlib.util.find_spec(module) is not None


def imported_modules(output_text):
    """Top-level modules an answer's code imports. The code is only parsed, never run."""
    code = extract_code(output_text or "")
    try:
        tree = ast.parse(code or "")
    except SyntaxError:
        return set()  # recorded as syntax_error anyway
    modules = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules.add(node.module.split(".")[0])
    return modules


def missing_module(error):
    """The module named in a 'ModuleNotFoundError: No module named ...' error, else None."""
    match = re.match(r"ModuleNotFoundError: No module named '([\w.]+)'", error or "")
    return match.group(1).split(".")[0] if match else None


def check_installed(modules, what):
    missing = sorted(m for m in modules if m not in ALLOWED_MISSING_MODULES and not is_installed(m))
    if missing:
        sys.exit(f"{what} not installed in {sys.prefix}: {', '.join(missing)}\n"
                 f"  Install: .venv/bin/pip install {' '.join(missing)}   (then: .venv/bin/pip freeze > requirements.txt)\n"
                 f"  If a module should stay missing (e.g. it is not a real package), add it to ALLOWED_MISSING_MODULES.")


# answers run with this interpreter, so it must be the project's virtual environment
if os.path.realpath(sys.prefix) != os.path.realpath(VENV_DIR):
    sys.exit(f"Run with the project's virtual environment, not {sys.executable}:\n"
             f"  .venv/bin/python validation/run_validation.py <response file>   (see validation/validation_setup.md)")
check_installed(REQUIRED_PACKAGES, "Required packages")

# the reserved core must really be reserved, or the timings are noisy
with open("/sys/devices/system/cpu/isolated") as f:
    isolated = f.read().strip()
isolated_cpus = {cpu for part in filter(None, isolated.split(","))
                 for cpu in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)}
if not set(CPU_CORES) <= isolated_cpus:
    sys.exit(f"CPUs {CPU_CORES} are not all reserved (isolated CPUs: '{isolated or 'none'}'), see validation/validation_setup.md")

# machine and limits: saved on the first run, every later run must match so all rows are comparable
with open("/proc/cpuinfo") as f:
    cpu_model = next(line.split(":", 1)[1].strip() for line in f if line.startswith("model name"))
settings = {"python": platform.python_version(), "cpu_model": cpu_model, "cpu_cores": CPU_CORES,
            "kernel_isolated_cpus": isolated, "memory_limit": MEMORY_LIMIT, "timing_runs": RUNS,
            "timeout_per_test_s": TIMEOUT, "hard_timeout_s": HARD_TIMEOUT,
            "python_packages": {p: importlib.metadata.version(p) for p in REQUIRED_PACKAGES}}
if not os.path.exists(SETTINGS_PATH):
    with open(SETTINGS_PATH, "w") as f:
        json.dump(settings, f, indent=2)
with open(SETTINGS_PATH) as f:
    saved_settings = json.load(f)
if "python_packages" not in saved_settings and saved_settings == {k: v for k, v in settings.items() if k != "python_packages"}:
    # a settings file from before package versions were recorded (system Python, no numpy):
    # everything else matches, so record the packages once and carry on
    saved_settings["python_packages"] = settings["python_packages"]
    with open(SETTINGS_PATH, "w") as f:
        json.dump(saved_settings, f, indent=2)
    print(f"Recorded python_packages {settings['python_packages']} in {SETTINGS_PATH}")
if saved_settings != settings:
    sys.exit(f"Settings differ from validation_settings.json:\n  saved: {saved_settings}\n  now:   {settings}")

# every answer already recorded: ("passed", None) if it ever passed, else its latest (status, error)
recorded = {}
if os.path.exists(RUNS_PATH):
    with open(RUNS_PATH, encoding="utf-8") as f:
        for row in map(json.loads, filter(str.strip, f)):
            key = (row["task_id"], row["model"], row["model_version"], row["effort"])
            if recorded.get(key, (None,))[0] != "passed":
                recorded[key] = (row["status"], row["error"])

with open(sys.argv[1], encoding="utf-8") as f:
    responses = json.load(f)
model, effort = responses["model_name"], responses["settings"]["effort"]
answers = [r for r in responses["responses"] if r.get("error") is None]  # API errors have no answer to test

# every module the answers import must be installed, or its answers would fail for the environment's sake
check_installed(set().union(*(imported_modules(r.get("output_text")) for r in answers)), "Modules imported by the answers")

with tempfile.TemporaryDirectory() as work_dir:
    for i, response in enumerate(answers, 1):
        task_id = response["task_id"]
        model_version = response.get("model_version") or responses.get("requested_model")
        key = (task_id, model, model_version, effort)
        prefix = f"[{i}/{len(answers)}] {task_id}:"

        previous_status, previous_error = recorded.get(key, (None, None))
        module = missing_module(previous_error) if previous_status == "load_error" else None
        if module and is_installed(module):
            print(prefix, f"running again: recorded as load_error because {module} was missing, now installed")
        elif previous_status not in (None, "passed"):
            print(prefix, f"skipped, already recorded as {previous_status}")
            continue

        answer_path = os.path.join(work_dir, f"{task_id}.txt")
        with open(answer_path, "w", encoding="utf-8") as f:
            f.write(response.get("output_text") or "")
        result = run_answer(task_id, answer_path)
        status = result["status"]
        print(prefix, status, f"{result.get('tests_passed', '?')}/{result.get('tests_total', '?')}",
              result.get("error") or "")

        if previous_status == "passed" and status != "passed":
            print(prefix, "WARNING: passed before but not this time; this run was not saved")
            continue
        with open(RUNS_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps({
                "task_id": task_id, "model": model, "model_version": model_version, "effort": effort,
                "status": status, "tests_passed": result.get("tests_passed"),
                "tests_total": result.get("tests_total"), "error": result.get("error"),
                "validated_at": datetime.now().isoformat(timespec="seconds"),
                "runtime_ms_runs": result.get("runtime_ms_runs"), "peak_memory_kb": result.get("peak_memory_kb"),
            }, ensure_ascii=False) + "\n")
        recorded[key] = ("passed", None) if previous_status == "passed" else (status, result.get("error"))

print(f"Saved to {RUNS_PATH}")
