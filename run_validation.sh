#!/usr/bin/env bash
# =============================================================================
# run_validation.sh
# Runs every model answer in one response_data/LeetCode90_<model>_<effort>.json
# against its .validation_code/<problem_name>.py script, on one reserved CPU core
# with a 1 GB memory limit and no network, then writes the results back into
# that JSON file as a "validation" block on each record.
# =============================================================================
#
# ONE-TIME SETUP (Arch Linux)
# -----------------------------------------------------------------------------
# 1. Install packages (systemd-run comes with systemd; taskset/unshare with util-linux):
#      sudo pacman -S --needed python python-sortedcontainers cpupower util-linux
#
# 2. Pick the core to reserve and find its hyperthread twin:
#      lscpu -e
#        - on hybrid CPUs (performance + efficiency cores) pick a performance core (highest MAXMHZ)
#        - avoid CPU 0, it handles most system interrupts
#      cat /sys/devices/system/cpu/cpu3/topology/thread_siblings_list
#        - prints e.g. "2-3": CPU 2 is the twin of CPU 3 (both share one physical core)
#    The examples below reserve physical core "2-3" and run the code on CPU 3.
#
# 3. Reserve that physical core at boot, so Linux schedules nothing else on it:
#      GRUB:         edit /etc/default/grub, add to GRUB_CMDLINE_LINUX_DEFAULT:
#                        isolcpus=2,3 nohz_full=2,3 rcu_nocbs=2,3
#                    then run: sudo grub-mkconfig -o /boot/grub/grub.cfg
#      systemd-boot: add the same three settings to the "options" line in
#                    /boot/loader/entries/<your-entry>.conf
#    Reboot, then check:
#      cat /sys/devices/system/cpu/isolated          # should print 2-3
#
# 4. Check that your user can set memory limits (enabled by default on Arch):
#      cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers
#        - the list should include "memory"
#
# BEFORE EACH SESSION (these reset on reboot)
# -----------------------------------------------------------------------------
#   sudo cpupower frequency-set -g performance                        # fixed clock speed policy
#   echo 1 | sudo tee /sys/devices/system/cpu/intel_pstate/no_turbo   # Intel CPU: turbo off
#   echo 0 | sudo tee /sys/devices/system/cpu/cpufreq/boost           # AMD CPU:   turbo off
#   Close browsers and other heavy programs; keep a laptop plugged in.
#
# USAGE
# -----------------------------------------------------------------------------
#   chmod +x run_validation.sh                                         # once
#   ./run_validation.sh response_data/LeetCode90_claude_low.json
#   RUNS=50 ./run_validation.sh response_data/LeetCode90_gemini_high.json
#   CPU_CORE=5 ./run_validation.sh response_data/LeetCode90_chatgpt_medium.json
#   for f in response_data/LeetCode90_*.json; do ./run_validation.sh "$f"; done
#
#   ISOLATE=0 ./run_validation.sh ...    # no core/memory/network limits: quick checks only, not for measurements
#
#   Run one problem by hand (answer.txt holds a model's output text):
#     python3 .validation_code/<problem_name>.py answer.txt --runs 5
#
# SETTINGS (environment variables, defaults shown)
# -----------------------------------------------------------------------------
#   RUNS=20          timing runs per answer
#   TIMEOUT=10       seconds allowed per test case
#   CPU_CORE=3       CPU the code is pinned to (must be one of the reserved CPUs)
#   MEMORY_LIMIT=1G  hard memory limit for the code (swap disabled)
#   PYTHON=python3   Python interpreter (keep the same version for every run)
#   ISOLATE=1        1 = run with the limits above, 0 = run without them
# =============================================================================

set -euo pipefail

RESPONSES_FILE=${1:?usage: ./run_validation.sh response_data/LeetCode90_<model>_<effort>.json}
RUNS=${RUNS:-20}
TIMEOUT=${TIMEOUT:-10}
CPU_CORE=${CPU_CORE:-3}
MEMORY_LIMIT=${MEMORY_LIMIT:-1G}
PYTHON=${PYTHON:-python3}
ISOLATE=${ISOLATE:-1}

VALIDATION_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/.validation_code"
WORK_DIR=$(mktemp -d)
trap 'rm -rf "$WORK_DIR"' EXIT

if [[ $ISOLATE == 1 ]]; then
    # memory limit (systemd scope) -> no network (unshare) -> pinned to one CPU (taskset)
    ISOLATION=(systemd-run --user --scope --quiet -p MemoryMax="$MEMORY_LIMIT" -p MemorySwapMax=0
               unshare --net --map-root-user
               taskset --cpu-list "$CPU_CORE")
else
    ISOLATION=()
fi

# 1. Write each answer's output_text to $WORK_DIR/<task_id>.txt (records with an API error are skipped)
"$PYTHON" - "$RESPONSES_FILE" "$WORK_DIR" <<'EOF'
import json, sys
responses_path, work_dir = sys.argv[1:]
with open(responses_path, encoding="utf-8") as responses_file:
    results = json.load(responses_file)
for record in results["responses"]:
    if record.get("error") is None:
        with open(f"{work_dir}/{record['task_id']}.txt", "w", encoding="utf-8") as answer_file:
            answer_file.write(record.get("output_text") or "")
EOF

# 2. Run each answer through its problem's validation script, one at a time
answer_files=("$WORK_DIR"/*.txt)
for i in "${!answer_files[@]}"; do
    answer_file=${answer_files[$i]}
    task_id=$(basename "$answer_file" .txt)
    result_file="$WORK_DIR/$task_id.json"

    set +e
    "${ISOLATION[@]}" "$PYTHON" "$VALIDATION_DIR/$task_id.py" "$answer_file" \
        --runs "$RUNS" --timeout "$TIMEOUT" > "$result_file" 2> "$WORK_DIR/$task_id.err"
    exit_code=$?
    set -e

    if [[ ! -s $result_file ]]; then
        # the process was killed before it could report (137 = killed for going over the memory limit)
        status=crashed
        [[ $exit_code -eq 137 ]] && status=memory_limit
        echo "{\"status\": \"$status\", \"error\": \"process exited with code $exit_code\"}" > "$result_file"
    fi
    status=$(grep -o '"status": "[a-z_]*"' "$result_file" | cut -d'"' -f4 || true)
    echo "[$((i + 1))/${#answer_files[@]}] $task_id: $status"
done

# 3. Write the results into the responses file
"$PYTHON" - "$RESPONSES_FILE" "$WORK_DIR" "$RUNS" "$TIMEOUT" "$CPU_CORE" "$MEMORY_LIMIT" "$ISOLATE" <<'EOF'
import json, os, platform, sys
from datetime import datetime

responses_path, work_dir, runs, timeout, cpu_core, memory_limit, isolate = sys.argv[1:]
EMPTY_RESULT = {
    "status": None, "tests_passed": None, "tests_total": None, "first_failure": None,
    "runtime_ms_runs": [], "cpu_time_ms_runs": [], "peak_memory_kb": None, "peak_rss_kb": None,
    "error": None,
}

with open(responses_path, encoding="utf-8") as responses_file:
    results = json.load(responses_file)

for record in results["responses"]:
    result_path = f"{work_dir}/{record['task_id']}.json"
    if not os.path.exists(result_path):
        continue
    with open(result_path, encoding="utf-8") as result_file:
        validation = {**EMPTY_RESULT, **json.load(result_file)}
    if validation["status"] in ("crashed", "memory_limit") and validation["tests_passed"] is None:
        with open(f"{work_dir}/{record['task_id']}.err", encoding="utf-8", errors="replace") as error_file:
            stderr_tail = error_file.read()[-500:].strip()
        if stderr_tail:
            validation["error"] += f" | {stderr_tail}"
    record["validation"] = validation

with open("/proc/cpuinfo") as cpuinfo:
    cpu_model = next((line.split(":", 1)[1].strip() for line in cpuinfo if line.startswith("model name")), None)
with open("/sys/devices/system/cpu/isolated") as isolated_file:
    isolated_cpus = isolated_file.read().strip()

validation_settings = {
    "validated_at": datetime.now().isoformat(timespec="seconds"),
    "python": platform.python_version(),
    "cpu_model": cpu_model,
    "isolated": isolate == "1",
    "cpu_core": int(cpu_core) if isolate == "1" else None,
    "kernel_isolated_cpus": isolated_cpus or None,
    "memory_limit": memory_limit if isolate == "1" else None,
    "timing_runs": int(runs),
    "timeout_per_test_s": float(timeout),
}

# keep validation_settings next to the other settings, above the responses list
responses = results.pop("responses")
results.pop("validation_settings", None)
results["validation_settings"] = validation_settings
results["responses"] = responses

with open(responses_path, "w", encoding="utf-8") as responses_file:
    json.dump(results, responses_file, indent=2, ensure_ascii=False)
print(f"Saved validation results to {responses_path}")
EOF
