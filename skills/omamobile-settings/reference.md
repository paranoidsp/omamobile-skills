# omamobile-settings reference

## Layers (later wins; a profile-locked id takes the profile's value)

```
schema default  <  settings/common.toml  <  settings/profiles/<active>.toml  <  settings/phones/<id>.toml
```

The files hold flat TOML: `"power.heartbeat" = "lab"`. `settings/profiles/<p>.locks` lists the ids the profile
pins. The active profile comes from `/var/lib/omamobile/profile/current.json` (root-owned).

## Schema

TOML fragments. The packaged ones in `/usr/share/omamobile/settings.d/` are the only ones that may declare
backends. The repo's `settings/schema/*.toml` and `~/.config/omamobile/settings.d/` may restyle a packaged id or
add a journal-only id. An entry:

```
["battery.charge_limit"]
title = "Stop charging at"; page = "Power & Battery"; type = "int"; min = 50; max = 100; step = 5; default = 100
per_device = true; note_path = "note"   # a sentence about right now, shown in place of the summary
set = ["/usr/lib/omamobile-settings/backends/charge.sh", "set", "limit", "{value}"]
get = ["/usr/lib/omamobile-settings/backends/charge.sh", "get"]; get_path = "limit"
```

## Fleet changes from the hub

1. Edit `settings/common.toml` or `settings/profiles/<p>.toml` in `~/src/omamobile-user` and commit it to
   `main` with a message that says why. Don't run `set` on the hub: it would run the backends on the hub.
2. Validate for each phone: `omamobile-set --repo ~/src/omamobile-user --phone PHONE --rev main build --check`.
3. Deliver: `tools/fleet apply-config PHONE`. That pushes main over Tailscale, and the phone runs
   `omamobile-set reapply --actor fleet`. Apply to a test (`lab`) phone first, and a daily (`carry`) phone after a healthy tick.
4. Drift: `~/.local/state/omamobile-settings/applied.json` on each phone names the main commit it applied.

## Recovery

- A risky change that was not confirmed reverts by itself after about 15 s.
- After 3 session starts in a row without 10 healthy minutes, the phone rolls back to the last `good/` tag.
  `touch ~/.local/state/omamobile-settings/safe-mode` does the same at the next login.
- Package and kernel rollback are separate (btrfs snapshots, `fleet rollback`).

## A profile's page (Settings, from v1.6.1)

A tap on a profile only reads (`omamobile-set profile NAME --json`, `omamobile-profile describe NAME`): what the profile holds, what it pins, where this phone's own value wins, and what a switch would change. "Switch to" on the page is what switches; it may ask for the owner's password. The part besides settings needs `omamobile-fleet-agent` 0.4.15 or newer.
