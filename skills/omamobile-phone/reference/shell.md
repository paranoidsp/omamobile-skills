# Shell: bar, home, quick settings, notifications, bubble, auto-rotate

The desktop runs as one program: `quickshell -n -p /usr/share/omarchy/shell` (Omarchy's shell with Omamobile patches
and plugins in `/usr/share/omamobile/shell/plugins/omamobile.*`, linked from `~/.config/omarchy/plugins`). It also
hosts the lock screen.

## Look

```bash
omarchy-shell shell ping; omarchy-shell lock isLocked
omarchy-shell shell listPlugins | head -60
journalctl --user -b -t omarchy-shell --since '-15 min' --no-pager | tail -40
hyprctl layers | grep -oE 'namespace: [^,]*' | sort | uniq -c
hyprctl clients -j | jq -r '.[] | "\(.class) \(.workspace.name) \(.size)"'   # omit titles (may be private)
ls ~/.config/omamobile
omamobile-omarchy-patches status
```

## Restart safely

Only while unlocked:

```bash
[ "$(omarchy-shell lock isLocked)" = false ] && omarchy-restart-shell
```

Open apps stay running; notifications in the list may clear; 5 to 15 s without a bar is normal. Never run
`pkill quickshell`, `hyprctl reload`, or exit Hyprland to refresh the shell.

## Changing shell configuration

- Tiles, home layout, and bubble settings can be changed by touch or by editing `~/.config/omamobile/*.json` (copy first, then restart the shell while unlocked).
- Bar and widgets: use the `omarchy` skill.
- Avoid editing critical plugins (`omamobile.bar`, `.home`, `.keyboard`, `.back`, `.call`, `.launcher`, or Omarchy's `lock` and `notifications`) directly on a daily phone: a single QML error can block typing, unlocking, or calls/alarms.
- If testing a non-critical plugin change with user confirmation, back it up first, restart only while unlocked, and immediately check `omarchy-shell shell ping` and `journalctl --user -b -t omarchy-shell`. Restore the backup and restart immediately on any QML error.

## Useful features and settings

- **Night light:** `display.nightlight`, `.warmth`, `.dim`, `.schedule`, `.from`, `.to`.
- **Status bar:** `omamobile-set list | grep '^bar'` (watts under battery percentage, network speed beside clock when traffic is above threshold, 24 h clock, battery style).
- **Wi-Fi, mobile and battery signs** (from v1.6.3): `bar.signs` is `two` (two icons), `one` (one sign for Wi-Fi and mobile) or `all` (that sign inside the battery's ring, at the far right, the percentage and the watts left of it). In `all`, a tap on the ring opens Wi-Fi and mobile data, a tap on the figures the battery. Its size: Settings > Display > Status bar > "All in one: size".
- **Notification history:** `notifications.history`, `.history_days` (never read `~/.local/state/omamobile/notification-history`).
- **Stay awake:** tapping the stay-awake indicator in the bar adjusts the remaining time or ends it.
- **Folders on home:** hold an app and drop it onto another, or use `omamobile-home` with user confirmation. Backups are saved as `home.json.before-*`.
- **Font size:** `accessibility.text_size` (9 to 18, default 12) and `accessibility.terminal_size` (`same`, or 7 to 20 pt). Open terminals keep their old size; newly opened ones use the new size.
- **Receiving files:** `sharing.receive` (off by default).

## Common faults

| Symptom | Likely cause | What to do |
|---|---|---|
| Quick-settings tile jumps back or ignores first tap | Sheet still animating, or stale state arrived | Tap again; if reproducible later, report the tile name |
| Pill missing at bottom while touches still work | Old shell state | Check package version, restart shell while unlocked |
| Notification or alarm card stays stuck | Card outlived its sender | Swipe away, or `omarchy-shell notifications dismiss "TITLE"`; shell restart last |
| No notification banners | Do not disturb or night schedule active | See [sound](sound.md) |
| App opens twice or fails to launch | Launch/runtime error | Check `journalctl --user --since '-5 min'` around launch time |
| Window clipped or tiny | Missing window rule | Check `hyprctl clients`, add a rule via the `omarchy` skill |
| Whole desktop sluggish | Memory pressure | Check `free -h`; close Android/Waydroid or heavy browser tabs first |

## Auto-rotate

`omamobile-autorotate.service` rotates the display from the motion sensor while lit and unlocked (lock screen stays upright).

```bash
pacman -Q omamobile-autorotate
systemctl --user is-active omamobile-autorotate
systemctl is-active iio-sensor-proxy omamobile-sm8150-sensors
omamobile-set get display.autorotate --live
ls ~/.local/state/omamobile/rotation-lock 2>/dev/null || true
hyprctl monitors -j | jq -c '.[] | {name, transform}'
```

Stuck sideways: toggle the rotation-lock tile, or run `systemctl --user restart omamobile-autorotate`. If sensors do
not respond, inspect `sudo journalctl -b -u iio-sensor-proxy` and file an issue rather than restarting low-level
sensor daemons.

## The desktop does not start, or keeps ending (from v1.6.1)

`omamobile-sddm-guard.service`: five session ends within five minutes stop SDDM and the screen says so; one more try after 10 minutes, then none until a restart.

```bash
systemctl status omamobile-sddm-guard sddm; sudo journalctl -b -t omamobile-sddm-guard
sudo journalctl -b -t uwsm -t uwsm_hyprland.desktop -n 40     # why the session ended
```

Do not stop the guard to get past it: mend what ends the session, then restart the phone.
