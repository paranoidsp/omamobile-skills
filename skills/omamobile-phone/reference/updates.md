# Updates, going back, pinning, Waydroid

## Look (read-only)

```bash
omamobile-sm8150-release show 2>/dev/null || true
omamobile-sm8150-release check 2>/dev/null || true
pacman -Q omamobile-shell omamobile-settings squeekboard-omamobile omamobile-skills
grep -E ' (upgraded|downgraded|installed|removed) ' /var/log/pacman.log | tail -30
sudo omamobile-sm8150-update status
sudo omamobile-sm8150-snapshot list
sudo omamobile-sm8150-small-updates check
omamobile-set get updates.small_automatic
omamobile-set get updates.channel
for d in ~/.cache/offers/*/; do [ -d "$d" ] && echo "$d $(cat "$d/state" 2>/dev/null)"; done
pacman-conf IgnorePkg
omamobile-omarchy-patches status
```

## Roll back one package (no reboot)

Only for self-contained userspace packages (such as `squeekboard-omamobile`, `omacam`, `omamobile-shell`,
`omamobile-battery-stats`, `omamobile-earphones`, `omamobile-autorotate`, `omamobile-skills`), and only with user
confirmation above 20 % battery:

```bash
ls ~/.cache/offers/*/old/ /var/cache/pacman/pkg/ 2>/dev/null | grep NAME
pacman -Q NAME                                                   # record current version first
pacman -U --print --print-format '%n %v' /full/path/NAME-OLDVER.pkg.tar.zst
sudo pacman -U --noconfirm /full/path/NAME-OLDVER.pkg.tar.zst
pacman -Q NAME; pacman -Qk NAME; tail -3 /var/log/pacman.log
```

- Never pass `-dd`, `--overwrite`, or `--nodeps`, and never kill a running `pacman`.
- Every pacman transaction creates a snapshot and prunes the oldest: record `snapshot list` before testing rollbacks.
- Restart only the affected program (for the shell, only while unlocked).
- Some packages must move together: `omamobile-settings` + `omamobile-settings-app`, `libcamera*` + `omacam`, `omamobile-shell` + `omamobile-omarchy` + `omarchy`.
- Never downgrade core packages by hand on the phone: kernel (`linux-omamobile-sm8150`), `mesa`, `hyprland`, `aquamarine`, `glibc`, `systemd`, `networkmanager`, `modemmanager`, `omamobile-device-*`, `omamobile-sm8150-*`.

## Pin a package temporarily

Back up `/etc/pacman.conf` first, then add the package name to `IgnorePkg` under `[options]` (keeping existing
entries such as `linux-aarch64`). Verify with `pacman-conf IgnorePkg`, log it in `fixes/LOG.md`, and remove the pin
once a fixed release ships.

## Whole-system rollback

From Power > System > **Boot previous snapshot**, or inspect read-only with `omamobile-boot-previous status`
(never run `omamobile-boot-previous` without `status` from an agent: it initiates rollback and reboot). Rollback
restores `/` while keeping `/home`. Never run `btrfs subvolume` commands by hand.

## Waydroid (Android apps)

Read-only checks: `omamobile-waydroid status` and `omamobile-waydroid check`. User control: `omamobile-waydroid open`
and `omamobile-waydroid close`. Never run `waydroid init`, `omamobile-waydroid init`, or `props`, and never delete
`/var/lib/waydroid` or `~/.local/share/waydroid` (user apps and data live there). Close Waydroid when finished to
free memory.

## Pacman database lock

If pacman reports "unable to lock database", check first before touching anything:

```bash
pgrep -a pacman || true
sudo ls /.snapshots/omamobile-small-updates/running.json 2>/dev/null || true
grep -E 'transaction (started|completed|failed|interrupted)' /var/log/pacman.log | tail -2
```

If pacman is running, `running.json` exists, or the last transaction says `started`, do not remove the lock or
reboot: notify the user and report it. Only if the last transaction clearly completed may the user approve removing
`/var/lib/pacman/db.lck`.

## From v1.6.1

- The update brings `omamobile-backup` and `rclone` as new packages (dependencies of the device package, about 160 MB installed). The backup does nothing until the owner sets it up ([backup](backup.md)).
- `omamobile-power-profile.service` no longer counts as failed at a restart. One failed line from the restart that installs this is from the old unit.

## An update that went back

- `sudo omamobile-sm8150-update status` lists it ("rolled-back", "rollback-booted"). From v1.6.3 the update sheet also says it once on the
  unlocked screen, with the reason, not between 03:30 and 08:00. Only a phone that went back *to* v1.6.3 or newer can say it.
- "changed omamobile-omarchy ... after the patch trial (tried none)": a fault of the update sheet up to v1.6.1. Nothing is lost.
  Restart, then update to the newest release from the sheet. Don't install the package by hand.
