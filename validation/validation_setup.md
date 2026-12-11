# Validation environment (Linux)

All model answers were validated by `run_validation.py` on two reserved logical CPUs (3 and 7,
the two hyperthreads of one physical core), with a 1 GB memory limit and no network access. This section describes how that environment was
prepared. The exact machine and limit values used are recorded in `validation_settings.json`.

Machine preparation

1. **System packages.** The required system packages were installed with pacman. `systemd-run`
   is part of systemd; `taskset` and `unshare` are part of util-linux.

   ```bash
   sudo pacman -S --needed python cpupower util-linux
   ```
2. **Python environment.** Answers run with the interpreter of the project's virtual environment
   `.venv`, so they see exactly the packages installed there. Answers may use two third-party
   packages: `sortedcontainers`, which the dataset's header imports, and `numpy`, which is
   available on LeetCode. Both are installed in `.venv` and listed in `requirements.txt`:

   ```bash
   python -m venv .venv                     # once, from the project root
   .venv/bin/pip install -r requirements.txt
   ```

   `run_validation.py` refuses to start in two cases:

   - it was not started with `.venv/bin/python`
   - a module that any answer imports is not installed in `.venv`

   Before this check existed, validation ran on the system Python, where numpy was not installed. Four answers that
   imported numpy were recorded as `load_error: ModuleNotFoundError`. `run_validation.py` runs such
   answers again once the missing module is installed. The newest row for an answer is the one that counts.
3. **Core selection.** The CPU layout was inspected with `lscpu -e`. CPU 3 was chosen as the
   measurement core: CPU 0 was avoided because it handles most system interrupts. Its
   hyperthread sibling was identified from the kernel topology:

   ```bash
   cat /sys/devices/system/cpu/cpu3/topology/thread_siblings_list   # -> 3,7
   ```

   Both logical CPUs of that physical core (3 and 7) were reserved, so no other work could
   share the core with the code being measured. The code ran on both of them
   (`CPU_CORES = [3, 7]` in `run_validation.py`), so answers that use multi-threading,
   parallelism or similar optimizations could actually run two threads at once and benefit from
   that choice. The two threads still share one physical core, so the speed-up from parallel code
   is smaller than it would be on two separate cores.
4. **Core isolation.** The physical core was removed from general scheduling at boot by
   adding the following parameters to the kernel command line:

   ```
   isolcpus=3,7 nohz_full=3,7 rcu_nocbs=3,7
   ```

   After a reboot, the isolation was confirmed:

   ```bash
   cat /sys/devices/system/cpu/isolated   # -> 3,7
   ```
5. **Memory limits.** The user's systemd instance was confirmed to have the cgroup `memory`
   controller available, which is required to enforce the per-answer memory limit:

   ```bash
   cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers
   ```

## Session preparation

Before each validation session, the following settings were applied. They reset on reboot.

```bash
sudo cpupower frequency-set -g performance                        # fixed clock-speed policy
echo 1 | sudo tee /sys/devices/system/cpu/intel_pstate/no_turbo   # turbo boost disabled (Intel CPU)
rfkill block wifi                                                 # Wi-Fi interrupts kept off the reserved core
```

Browsers and other heavy programs were closed, and the laptop stayed on mains power for the
whole session.

## Restoring normal operation

After a session, the session settings were reverted (a reboot also resets them):

```bash
sudo cpupower frequency-set -g powersave                          # default policy with intel_pstate
echo 0 | sudo tee /sys/devices/system/cpu/intel_pstate/no_turbo   # turbo boost re-enabled
rfkill unblock wifi                                               # Wi-Fi back on
```

The reserved core stays out of general use until the isolation is removed. To return CPUs 3
and 7 to normal scheduling, delete `isolcpus=3,7 nohz_full=3,7 rcu_nocbs=3,7` from the kernel
command line (in the bootloader configuration) and reboot, then confirm:

```bash
cat /sys/devices/system/cpu/isolated   # -> empty
```

## Validation runs

The per-problem validation scripts were generated from the dataset into
`validation/validation_scripts/`, and every response file was then validated. Both commands
were run from the project root:

```bash
.venv/bin/python Validation_builder.py
for f in response_data/LeetCode90_*.json; do .venv/bin/python validation/run_validation.py "$f"; done
```

Each answer ran in its own process under these limits:

- pinned to CPUs 3 and 7 with `taskset`
- a 1 GB memory cap with swap disabled, enforced through `systemd-run`
- no network access, through `unshare --net`

Timing runs, per-test timeout and the total time limit per answer were fixed as constants in
`run_validation.py` and saved to `validation_settings.json` on the first run. Later runs
refused to start if any of these values, the machine details or the versions of numpy and
sortedcontainers (`python_packages`) differed, so every recorded
result was produced under identical conditions.
