# Network, calls, SMS, Tailscale, location

Never change network configuration from the phone without explicit approval: it is how remote access works. Do not
run `nmcli connection delete/modify`, edit `/etc/NetworkManager`, change `ufw`, run `mmcli --reset/--disable`, stop
NetworkManager or ModemManager, run `qmicli`, unload Wi-Fi drivers, or run `tailscale up/down/set/logout`.

## Look (keep network names, IPs, and phone numbers private)

```bash
nmcli -f DEVICE,TYPE,STATE dev
nmcli networking connectivity                   # full | limited | portal | none
ip route show default
nmcli -f IN-USE,FREQ,SIGNAL,RATE dev wifi list --rescan no
mmcli -m any | grep -E 'state|signal quality|access tech|power state'
resolvectl query example.com
omamobile-set get connectivity.dns --live
ping -c 5 1.1.1.1
ping -c 5 -I qmapmux0.0 1.1.1.1                 # mobile data path only
tailscale status --json | jq -r .BackendState
sudo journalctl -b -u NetworkManager -u wpa_supplicant --since '-10 min' --no-pager | grep -iE 'state change|reject|disconnect|portal' | tail -20
```

`qrtr0 connected` in `nmcli` is the modem control path; `unmanaged` for `qmapmux0.*` and `usb0` is normal.

## Common faults

Switching radios off from a remote agent session can cut off remote access; ask the user to toggle tiles when needed.

| Symptom | Likely cause | What to do |
|---|---|---|
| Mobile data connected but very slow | Stalled bearer or congestion | Toggle mobile data off for 10 s and back on via tile; note time and signal |
| Mobile data dropped | Temporary bearer loss | `omamobile-sm8150-data-reconnect` retries automatically; wait 2 min before toggling tile |
| Calls, SMS, data, and Wi-Fi all dead at once | Modem crash | Wait for automatic recovery or ask user to reboot |
| Captive-portal Wi-Fi has no login page | Traffic routed over mobile data | Open the "needs a login" notification (`omamobile-wifi-login open`), or toggle mobile data off briefly, open `http://neverssl.com`, log in, then re-enable |
| Hostnames fail while `ping 1.1.1.1` works | DNS server unreachable | With user confirmation, reset `connectivity.dns` to `automatic` via `omamobile-set` |
| Bluetooth or Wi-Fi stays off after airplane mode | Radio resume issue | Toggle tiles; reboot if persistent |

Leave `connectivity.wifi_powersave` and `connectivity.wifi_powersave_lit` alone unless the user asks to change them.
Remember that airplane mode may stop Tailscale too until radios return.

## Calls and SMS

```bash
systemctl --user is-active omatel-agent mobile-os-msgstore
systemctl is-active ModemManager omamobile-sm8150-sim-watch
```

Do not read or print messages or call logs (`~/Messages`, `~/CallLog`). Never place test calls or send test SMS.
For missed/silent calls, note the exact time, Wi-Fi vs mobile, and whether earphones were connected, then report it.

## Tailscale

Read-only checks only: `tailscale status`, `tailscale netcheck`. If status reports `NeedsLogin`, the user signs in
themselves.

## Location (GNSS)

```bash
cat /run/omamobile-sm8150-gnss/status 2>/dev/null || true   # do not copy coordinates out
omamobile-set get privacy.location --live
systemctl is-active geoclue
systemctl --user is-active omamobile-geoclue-agent
```

Indoors, no fix is normal; outdoors, allow a few minutes for the first fix. Only test with location queries when the
user explicitly agrees, and never copy coordinates into issues or logs.
