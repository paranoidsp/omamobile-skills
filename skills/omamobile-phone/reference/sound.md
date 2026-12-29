# Sound, alarms, do not disturb, vibration, earphones, voice typing

Never record audio to test. Ask before playing any sound aloud.

## Sound (PipeWire and WirePlumber)

```bash
omamobile-volume list --json
omamobile-set get sound.mode                 # ring | vibrate | silent (side slider)
wpctl status | sed -n '/Audio/,/Video/p'     # * marks default sink; missing "Built-in Audio" means card failed to load
pactl list short sink-inputs
pactl list short source-outputs              # should be empty when idle
systemctl --user --failed --plain
journalctl --user -b -u wireplumber -u pipewire --since '-10 min' --no-pager | tail
```

- Wrong output device: `wpctl set-default ID`. Single silent app: check its stream volume in `wpctl status`.
- No sound anywhere while the sound card is present: `systemctl --user restart wireplumber pipewire pipewire-pulse` (never during a call or ringing alarm).
- Sound card missing completely: requires a phone reboot (with user confirmation) and a bug report.
- Never change audio routing during an active call.

## Alarms

Alarms live in `~/.config/mobile-os/alarms/` with systemd user timers that wake the system. Never delete, disable, or
edit an alarm without the user, never stop `mobile-os` units, and never run `systemctl --user daemon-reload` while
an alarm is ringing. Note that alarm labels may be private.

```bash
mobile-os alarm list
systemctl --user list-timers --all --no-pager | grep -i alarm
omamobile-alarm-ring --how                   # loud, vibrate, or off right now
omamobile-set list | grep -E 'sound.alarms|dnd'
omamobile-volume get alarm
journalctl --user --since today --no-pager | grep -iE 'alarm' | tail -20
```

Only the physical ring/vibrate/silent slider controls alarms: ring and vibrate sound out loud, silent keeps them
off. Do not disturb does not silence alarms. If an alarm failed to ring, note the slider position, DND state,
`--how`, alarm volume, and log lines from that minute, then report it via `mobile-os-feedback`.

To change or recover an alarm with user confirmation: `mobile-os alarm edit ID --when 07:30`, `mobile-os alarm undo`,
or `mobile-os alarm test ID` (plays aloud).

## Do not disturb and vibration

- DND: `omamobile-set get notifications.dnd --live`, night schedule `notifications.dnd.schedule`, `.from`, `.to`, timer `omamobile-dnd-schedule.timer`.
- Haptics: `haptics.keypress.*` (keyboard keys), `haptics.touch.*` (Back, held icons, lock pattern), and `haptics.max`. State lives in `~/.local/state/omamobile/haptics.json`.
- If vibration stops completely for notifications and calls (feedbackd stuck thinking the motor is busy), restart it only when no call or alarm is active: `systemctl --user restart 'dbus-:*-org.sigxcpu.Feedback@*.service'` and file a report.

## Earphones

```bash
bluetoothctl devices Connected               # MAC addresses are private
omamobile-earphones status
systemctl --user status omamobile-earphones
```

Audio still on phone speaker while connected: `wpctl set-default`. Bluetooth unresponsive after airplane mode or
reboot: toggle Bluetooth off for 10 s and back on; if still dead, check `sudo journalctl -b -u bluetooth` (reboot
may be required; do not unload drivers).

## Voice typing and agent bubble

```bash
systemctl --user status voxtype
cat "$XDG_RUNTIME_DIR/voxtype/state" 2>/dev/null || true
omamobile-voice toggle|cancel|snapshot
```

- Never run `voxtype history` or `voxtype -v`: that can expose dictated speech.
- If listening accidentally: `omamobile-voice cancel`.
- If nothing gets typed: verify a text field is focused and check `systemctl --user status voxtype`.
- If on-demand voice typing is enabled on the phone, `voxtype` showing `inactive` while idle is expected.
- Agent bubble settings/state: `agent.bubble`, `omamobile-bubble`, `~/.config/omamobile/bubble.json`.
- Audio button (one Claude Code session, off until the owner switches it on): `agent.audio_button`, `omamobile-agent status`. Never type into
  that session or answer its questions; it is the owner's conversation.
- A recording without speech types nothing; that is on purpose.
