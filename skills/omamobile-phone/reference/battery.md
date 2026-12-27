# Battery: inspect, save power, diagnose slow charging

## Rules first

- **Safe to inspect:** battery recorder output, sysfs power files, per-service CPU time, packet counters.
- **Ask first:** changes the user will notice (brightness, animations, disabling features).
- **Propose via issue only:** kernel, boot, modem, Wi-Fi power save, Bluetooth, Tailscale, automatic sleep/suspend, charge-limit policy, persistent root changes, package updates.
- **Never stop, pause, or restart for battery tests:** shell, Hyprland, `omamobile-sleepd`, `omamobile-doubletap`, `mobile-os-inhibitd`, `mobile-os-msgstore`, `omatel-agent`, ModemManager, `omamobile-sms-code`, PipeWire, feedbackd, keyboard, D-Bus, NetworkManager, Tailscale, or SSH.
- **Never:** take photos/recordings/screenshots, hold wakelocks or `systemd-inhibit`, read private messages/notifications, or disable alarms/calls/SMS/find-my-phone/remote access.

## Look (read-only)

```bash
omamobile-battery -H 6                   # summary: dark/lit drain, components, apps
omamobile-battery now                    # level, current, screen state
omamobile-battery sessions -H 48         # recent charges and battery runtime
omamobile-battery power | python3 -m json.tool | head -40
omamobile-battery status                 # recorder health
omamobile-set history -n 10              # recent setting changes
cat /sys/class/power_supply/qcom-battery/current_now   # microampere, negative while discharging
cat /sys/class/backlight/*/bl_power                    # 0 lit, 4 dark
for u in $(systemctl --user list-units --type=service --state=running --no-legend --plain | awk '{print $1}'); do
  echo "$(( $(systemctl --user show -p CPUUsageNSec --value "$u") / 1000000000 )) s $u"
done | sort -rn | head -15
```

- Do not dump per-app battery/network histories into public issues.
- Do not read `/sys/kernel/debug/clk/clk_summary` during power measurements (reading wakes clocks).
- Active terminals with spinning animations or frequent SSH polling distort power measurements significantly.

## Battery saver

Managed via Settings > Power & Battery (`saver.*`), the quick-settings tile, or:

```bash
omamobile-saver status
```

`saver.apps` (freezing background apps while screen is off) defaults to off; enabling it can delay notifications
until the screen wakes. If an app appears stuck after freezing, run `omamobile-saver thaw` and inspect
`journalctl --user -u omamobile-saver`.

## Weak battery warning

If `omamobile-sm8150-battery-weak` warns that the battery is weaker than shown, voltage sagged sharply while
discharging. Advise charging soon regardless of displayed percentage. Do not drain the battery to test it.

```bash
systemctl --user status omamobile-sm8150-battery-weak
```

## Slow charging or minus watts on cable

Check the charge-limit and heat-guard state files first (read-only; never disable the heat guard):

```bash
cat /run/omamobile-charge-limit/state.json 2>/dev/null || true
cat /run/omamobile-charge-heat/state.json 2>/dev/null || true
cat /sys/class/power_supply/pm8150b-charger/current_max 2>/dev/null || true
```

- `holding` in `omamobile-charge-limit/state.json` means charging paused intentionally at the configured `battery.charge_limit` until hysteresis resumes it.
- On a computer USB port, or when battery temperature is high/low or untrusted, the heat guard intentionally caps or stops charging.
- If a wall charger stays capped at 500 mA with normal temperature, inspect `journalctl -u 'omamobile-*-charge-heat'` and file an issue.
- If the phone draws more than the charger supplies while the screen is bright and busy, dimming or locking the screen helps most.
