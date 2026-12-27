# Lock and unlock

The lock screen lives inside the shell (`/usr/share/omarchy/shell/plugins/lock`, patched by `omamobile-omarchy`).
Phones support pattern or password unlock; the password is required after a restart, after the configured timeout
(`lock.password_after_hours`), after too many wrong patterns, after a remote lock, and for system auth prompts.

## Safety rules

- Never edit `/etc/pam.d/*`, `/etc/omamobile/lock-pattern`, `lock-pattern-policy.json`, `/usr/lib/omamobile-omarchy/lock-*`, or lock QML files directly on the phone.
- Never restart the shell, Hyprland, SDDM, or `omamobile-lock-pattern.socket` while locked (`omarchy-restart-shell` refuses while locked; never bypass that).
- Never kill `quickshell` directly: Hyprland drops into a failsafe screen with no on-screen keyboard.
- Never ask for, type, read, or log passwords, PINs, or patterns. Users change them via Settings > Lock & Security or by typing `omamobile-password` / `sudo omamobile-pattern set` themselves.
- Before testing anything lock-related, confirm a second way in works (such as SSH over Tailscale) and the user knows their password.

## Look (read-only)

```bash
omarchy-shell lock isLocked
omarchy-shell lock status
omamobile-pattern status
omamobile-set list | grep '^lock'
systemctl status omamobile-lock-pattern.socket --no-pager
sudo journalctl -b --since '-10 min' --no-pager | grep -iE 'lock-pattern|pam_|faillock' | tail -20
faillock --user "$USER"
```

## Common faults

| Symptom | Likely cause | What to do |
|---|---|---|
| Pattern not offered, asks for password | Post-reboot, timeout, wrong-attempt limit, or remote lock | Expected; enter password once |
| Right pattern refused | Lockout backoff after failed tries (30 s, then doubling) | Wait; check `omamobile-pattern status` |
| Password refused repeatedly | Caps, numeric pad vs letters, or faillock counter | Wait for lockout window; switch pad to letters; check `faillock` |
| Keyboard covers pattern | Old `omamobile-omarchy` version | Swipe keyboard down or press power twice; check version |
| Lock clock frozen | Screen woke without lock wake handler | Press power off and on; check version |
| Black screen after power key | Display failed to resume or device slept | Press power again and wait 5 s; if unresponsive, force reboot via hardware keys |
| Shell crashed on lock screen | Process error | From SSH only: `omarchy-restart-shell` (keeps screen locked); otherwise hardware reboot |

## Way back

Undo a lock setting with `omamobile-set undo ID --actor agent --reason "..."`. Only roll back `omamobile-omarchy`
together with matching shell/Omarchy versions while unlocked (see [updates](updates.md)).
`omamobile-omarchy-patches status` and `verify` are read-only; do not run `restore` or `apply` casually on a phone.
