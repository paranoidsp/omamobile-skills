# Keyboard

Omamobile uses `squeekboard-omamobile` (`1.43.1-N`). `squeekboard` is started by `omamobile-osk` in Hyprland's
autostart and supervised by `omamobile-osk-guard.service`. Release notes for installed builds live in
`/usr/share/omamobile/keyboard-changelog.md`.

Settings live under `keyboard.*`, `haptics.keypress.*` (key presses only), and `haptics.touch.*` (Back, held icons,
lock pattern). Holding the comma key (or `/` / `@` in URL/email fields) opens quick options for height, one-handed
mode, number row, swipe typing, and Settings.

`keyboard.hold-ms` (from v1.6.3) is how long a letter is held before its number or symbol shows: `200` to `420`, 420 as shipped.
Symbols where letters were meant: a longer time. It counts at the next press, no restart.

## Look

```bash
pgrep -a squeekboard
systemctl --user is-active omamobile-osk-guard
omamobile-osk which
busctl --user get-property sm.puri.OSK0 /sm/puri/OSK0 sm.puri.OSK0 Visible
gsettings get org.gnome.desktop.a11y.applications screen-keyboard-enabled
omamobile-set list | grep '^keyboard'
ls -l ~/.local/share/squeekboard
```

Privacy: `habits.txt`, `personal-words.txt`, and `thumb.txt` contain the user's typing data. Never print them. To
check whether a specific word is saved without printing the list:
`grep -cix 'WORD' ~/.local/share/squeekboard/personal-words.txt`.

## Restart safely

Only while unlocked (`omarchy-shell lock isLocked` returns `false`):

```bash
pkill -x squeekboard
```

`omamobile-osk-guard` restarts it within about 2 s. If it does not reappear after 5 s, run
`omamobile-osk-guard --revive-once`. Learned words are preserved.

## Common faults

| Symptom | Likely cause | What to do |
|---|---|---|
| No keyboard in any app | Process stopped or `screen-keyboard-enabled` is false | Restart keyboard above; set `org.gnome.desktop.a11y.applications screen-keyboard-enabled true` |
| No keyboard in one app | App does not signal text input | Use the keyboard button in the bottom strip or double-tap the pill; report the app name |
| Typo is never autocorrected | Learned as a personal word | Hold the suggestion and tap **Forget**, or remove that line from a backup of `personal-words.txt` and restart keyboard |
| Correct word gets changed | Unknown word | Tapping Backspace immediately after autocorrection teaches the word |
| Correction lands in wrong box | Focus/timing bug | Report immediately with app and exact steps |
| SMS code not offered | `omamobile-sms-code.service` stopped or suggestions disabled | Check `systemctl --user status omamobile-sms-code` (never print the code) |
| Keyboard stuck low after rotation | Wrong orientation state or old version | Check `hyprctl layers` and package version; restart keyboard while upright |
| Language-specific layout broken | Custom layout override | Check `~/.local/share/squeekboard/keyboards/` |
| Higher memory after first swipe | Swipe dictionary stays loaded once used | Expected |

## Terminal row and gestures

Terminal layouts include a row above the letters (`Esc Tab Ctrl Alt : / { | up down`) with sideways-slide extras:

```text
:  -> $ * % ^          /  -> ? \ ~ `        {  -> } [ ]        |  -> = < >
Tab -> Shift+Tab       Ctrl -> ^C ^R ^D ^U ^W ^Z
```

Slide on the space bar to move the cursor (`keyboard.space-moves-cursor`). Double-tap Ctrl or Alt to lock it.
Hold a key and slide up slightly to repeat.

`keyboard.forget-learned` clears learned words at the next text field: only ever set it when the user explicitly
asks, and back up `~/.local/share/squeekboard` first.

## Way back

Single-package rollback is described in [updates](updates.md). Restart the keyboard after changing versions.
