# Validation environment setup (Linux)

Follow these steps to set up the environment that `run_validation.py` needs. When finished,
each answer runs on two reserved logical CPUs (3 and 7, the two hyperthreads of one physical
core), with a 1 GB memory limit and no network access. On the first run, the machine details
and limits are saved to `validation_settings.json`.

## One-time machine setup

### 1. Install system packages

```bash
sudo pacman -S --needed python cpupower util-linux
```

`systemd-run` comes with systemd. `taskset` and `unshare` come with util-linux.

### 2. Create the Python environment

Run from the project root:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

This installs `sortedcontainers` and `numpy`, the two third-party packages answers may import.
`run_validation.py` will not start unless it is launched with `.venv/bin/python` and every
module that answers import is installed in `.venv`.

### 3. Choose the measurement core

Show the CPU layout:

```bash
lscpu -e
```

Pick a core other than CPU 0, which handles most system interrupts. This guide uses CPU 3. Find
its hyperthread sibling:

```bash
cat /sys/devices/system/cpu/cpu3/topology/thread_siblings_list   # -> 3,7
```

Reserve both logical CPUs of that physical core. If your values differ from 3 and 7, change
`CPU_CORES` in `run_validation.py` and use your values in the steps below.

### 4. Isolate the core

> [!CAUTION]
> This step edits bootloader configuration. A mistake in these files can stop the system from
> booting. Before editing, back up the file you are about to change:
>
> ```bash
> sudo cp /etc/default/grub /etc/default/grub.bak                                   # GRUB
> sudo cp /boot/loader/entries/arch.conf /boot/loader/entries/arch.conf.bak         # systemd-boot
> ```
>
> Only add or remove the three parameters. Leave everything else on the line unchanged, keep
> the quotes in the GRUB line, and separate parameters with single spaces. With GRUB, always
> run `grub-mkconfig` after saving, and do not reboot if it prints errors. Have a live USB
> ready so you can restore the backup if the system does not boot.

Add these parameters to the kernel command line:

```
isolcpus=3,7 nohz_full=3,7 rcu_nocbs=3,7
```

Check which bootloader you use:

```bash
bootctl status 2>/dev/null | head -n 5   # shows systemd-boot if it is in use
```

**GRUB:** open `/etc/default/grub`, add the parameters inside the
`GRUB_CMDLINE_LINUX_DEFAULT="..."` line, then regenerate the configuration:

```bash
sudo nano /etc/default/grub
sudo grub-mkconfig -o /boot/grub/grub.cfg
```

**systemd-boot:** add the parameters to the end of the `options` line of your boot entry:

```bash
sudo nano /boot/loader/entries/arch.conf
```

Reboot, then confirm the isolation:

```bash
cat /sys/devices/system/cpu/isolated   # -> 3,7
```

### 5. Check the memory controller

The per-answer memory limit needs the cgroup `memory` controller. Confirm that `memory` appears
in the output:

```bash
cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers
```

## Before each validation session

Apply these settings. They reset on reboot.

```bash
sudo cpupower frequency-set -g performance                        # fixed clock-speed policy
echo 1 | sudo tee /sys/devices/system/cpu/intel_pstate/no_turbo   # disable turbo boost (Intel CPU)
```

Close browsers and other heavy programs, and keep the laptop on mains power for the whole
session.

## Run the validation

From the project root, generate the per-problem validation scripts into
`validation/validation_scripts/`, then validate every response file:

```bash
.venv/bin/python Validation_builder.py
for f in response_data/LeetCode90_*.json; do .venv/bin/python validation/run_validation.py "$f"; done
```

Each answer runs in its own process:

- pinned to CPUs 3 and 7 with `taskset`
- capped at 1 GB of memory with swap disabled, through `systemd-run`
- without network access, through `unshare --net`

The timing runs, per-test timeout and total time limit per answer are constants in
`run_validation.py`. Do not change them, the machine setup, or the numpy and sortedcontainers
versions after the first run: `run_validation.py` refuses to start if any of them differ from
`validation_settings.json`.

## After a session

Restore the default settings (a reboot also does this):

```bash
sudo cpupower frequency-set -g powersave                          # default policy with intel_pstate
echo 0 | sudo tee /sys/devices/system/cpu/intel_pstate/no_turbo   # re-enable turbo boost
```

## Unlock the reserved CPU cores

CPUs 3 and 7 stay reserved until you remove the isolation. Delete
`isolcpus=3,7 nohz_full=3,7 rcu_nocbs=3,7` from the kernel command line.

> [!CAUTION]
> This edits bootloader configuration again. Follow the same precautions as in step 4: back up
> the file first, remove only the three parameters, and with GRUB check that `grub-mkconfig`
> finishes without errors before rebooting.

**GRUB:** remove the parameters from the `GRUB_CMDLINE_LINUX_DEFAULT="..."` line, then
regenerate the configuration:

```bash
sudo nano /etc/default/grub
sudo grub-mkconfig -o /boot/grub/grub.cfg
```

**systemd-boot:** remove the parameters from the `options` line of your boot entry:

```bash
sudo nano /boot/loader/entries/arch.conf
```

Reboot, then confirm the cores are back in general use:

```bash
cat /proc/cmdline                      # isolcpus, nohz_full and rcu_nocbs no longer listed
cat /sys/devices/system/cpu/isolated   # -> empty
```
