---
name: omamobile-phone
description: Inspect and troubleshoot an Omamobile phone (Arch Linux ARM with Omarchy's shell on Hyprland and omamobile packages) safely. Use when something is broken, slow, draining or misbehaving in the shell, keyboard, lock screen, sound, alarms, battery, camera, network, backup, or updates. Reads first, keeps changes small and reversible, and points to omamobile-settings for settings changes and mobile-os-feedback for bug reports.
---

# Troubleshooting an Omamobile phone

Omamobile runs Arch Linux ARM (`pacman`) with Omarchy's Quickshell desktop on Hyprland, extended with touch-friendly
`omamobile-*` packages. The user may be typing on a phone screen: keep answers short and ask at most one question
at a time.

- **How do I ...?** The owner's manual answers it: read only its chapter, and answer in its words.
  `grep '^## ' /usr/share/omamobile/manual/MANUAL.md` lists the chapters, `sed -n '/^## Updates/,/^## /p'` on it prints one.
- Changing a **setting**: use the `omamobile-settings` skill (`omamobile-set`).
- Reporting a **bug or idea**: use the `mobile-os-feedback` skill.
- Themes, bar layout, keybindings, window rules: use the `omarchy` skill.

## Workflow

1. Pick the area below and read only its reference file.
2. Look first, read-only. Ask when the problem happened and check logs around that minute.
3. Explain what you found and what you want to change. Wait for confirmation before making changes; reading needs none.
4. Make one small, reversible change with a backup of any file you edit, then test it and verify it survives a restart of the service or app.
5. If it is a bug in a packaged component, report it using `mobile-os-feedback` so the next update does not overwrite a local workaround.

## Rules for settings and package files

- Change **settings only with `omamobile-set`**, never by editing config JSON files, calling `gsettings`, or running `omarchy-toggle` directly: the next login or reapply restores the recorded value. Check `omamobile-set list | grep 'changed outside'` for drift.
- Never assume a patched file under `/usr` will survive updates: the next package upgrade overwrites it.

## Look first (read-only)

```bash
omamobile-sm8150-release show 2>/dev/null || true     # release and drift (if installed)
omamobile-sm8150-release check 2>/dev/null || true    # which packages differ from the release
pacman -Q | grep -E 'omamobile|squeekboard|omacam|omatel'
grep -E 'upgraded|installed' /var/log/pacman.log | tail -20
omamobile-set history -n 10
systemctl --failed --plain; systemctl --user --failed --plain
journalctl --user -u UNIT --since '14:00' --until '14:10' --no-pager   # add -b -1 for previous boot
sudo journalctl -b -p warning --since '-10 min' --no-pager
coredumpctl list --since today --no-pager
ps -o lstart=,cmd= -C PROGRAM       # started before its last package upgrade? Old binary still runs
pacman -Qo /path/to/file
pacman -Qkk PACKAGE 2>&1 | grep -v ' 0 altered'
```

Logs may contain private messages, phone numbers, and network names: quote only the lines needed to explain the
problem, never dump whole logs into files or issues.

From SSH or a non-desktop shell, load the user session environment before running desktop or D-Bus commands:

```bash
export XDG_RUNTIME_DIR="/run/user/$(id -u)"
set -a; eval "$(systemctl --user show-environment)"; set +a
```

## Areas

| Symptom | Read |
|---|---|
| bar, home screen, folders, app drawer, quick settings, night light, stay awake, notifications, bubble, back gesture, font size, auto-rotate | [shell](reference/shell.md) |
| keyboard missing, too low, taps ignored, wrong autocorrect, learned word, swipe typing, terminal keys | [keyboard](reference/keyboard.md) |
| cannot unlock, pattern refused, lock clock stuck, black screen after power key | [lock](reference/lock.md) |
| no sound, volume, alarm, timer, do not disturb, vibration, earphones, voice typing | [sound](reference/sound.md) |
| battery draining fast, warm phone, slow charging, battery saver, weak battery warning | [battery](reference/battery.md) |
| camera black, dark, blurred, flash or video light, video choppy | [camera](reference/camera.md) |
| no internet, Wi-Fi, mobile data, captive portal, DNS, calls, SMS, Tailscale, location | [network](reference/network.md) |
| backup does not run, bring a file or the settings back, a new phone from a backup | [backup](reference/backup.md) |
| broke after an update, downgrade a package, pin a version, snapshot rollback, Waydroid | [updates](reference/updates.md) |

## Never on the phone

- **Partitions and bootloader:** never touch calibration or radio partitions (`modemst1`, `modemst2`, `fsg`, `fsc`, `persist`, RPMB), inactive slots, or bootloader partitions. No `dd`, `fastboot`, `mkfs`, `qbootctl -s`, or bootloader lock/unlock.
- **Kernel and boot image:** do not run boot-update tools or `mkinitcpio` by hand.
- **Manual btrfs rollback:** never run `btrfs subvolume set-default` or `btrfs subvolume delete` by hand; use the documented update/rollback tools.
- **Power state:** never restart, power off, suspend, or enable automatic sleep without explicit confirmation from the user.
- **Locked shell:** never restart the shell, Hyprland, or SDDM while locked (`omarchy-shell lock isLocked` must return `false`).
- **Remote access:** never stop, sign out, or reconfigure Tailscale, `sshd`, `ufw`, or `~/.ssh`.
- **Lock and auth files:** never edit `/etc/pam.d/*`, `/etc/omamobile/lock-pattern*`, or sudoers; never ask for, type, read, or log passwords, PINs, patterns, or tokens.
- **User data:** never delete Waydroid data, messages, call logs, learned keyboard words, or photos without a verified copy.
- **Media capture:** never take photos, video, audio recordings, or screenshots without explicit user permission for that capture. Never read private messages, notes, or typed text.
- **Partial upgrades:** never run `pacman -Syu`, `pacman -Sy PACKAGE`, `pacman -Rdd`, or full desktop updaters directly unless the release instructions call for it.

## Small reversible fixes

Prefer the lowest-risk layer that solves the issue:

1. **Setting:** `omamobile-set set ID VALUE --actor agent --reason "..."` (persists across updates).
2. **User service drop-in:** `systemctl --user edit UNIT` (stored in `~/.config/systemd/user/`, persists across updates).
3. **File in `/etc`:** back up first; package upgrades preserve edits and write `.pacnew`.
4. **File in `/usr`:** last resort only; back up first (next package upgrade silently overwrites it).
5. **File in `/usr/share/omarchy`:** do not edit directly; `omamobile-omarchy-patches` manages patched Omarchy files.

Before editing any file, save a backup outside directories read by services:

```bash
F=/path/to/file
d="$HOME/.local/state/omamobile/fixes/$(date +%Y%m%d-%H%M)"
mkdir -p "$d" && cp -a "$F" "$d/"
```

Record the date, package version, problem, diff, test result, exact undo command, and issue/PR link in
`~/.local/state/omamobile/fixes/LOG.md`. Check that `systemctl --user --failed --plain` is clean afterwards.
