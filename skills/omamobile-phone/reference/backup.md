# The phone's own backup (omamobile-backup)

## Look (read-only)

```bash
omamobile-backup status                          # place, last good one, what is wrong or what it waits for
omamobile-backup list                            # needs the place
systemctl --user list-timers omamobile-backup.timer
journalctl --user -u 'omamobile-backup@*' -n 20
cat /usr/share/omamobile-backup/what.list        # what goes in and what does not, with reasons
cat ~/.local/state/omamobile-backup/last-error   # restic's own words, with file names: never into an issue
```

## Know

- It runs while charging, with 30 % or more, not too warm, 20 hours after the last one; a cloud also needs Wi-Fi that does not count its data. Looked at every 20 minutes while the phone is awake.
- "It did not start": `systemctl --user status 'omamobile-backup@now.service'`. Settings says it is not installed: `pacman -Q omamobile-backup rclone`.
- A cloud: `rclone listremotes` must name it; signing in (`rclone config`) is the owner's.
- "Another phone took it over": a new phone was connected with the code; this one is shut out on purpose.
- Damaged: copy nothing by hand. `omamobile-backup check --all` says whether it still is; then a new folder. The old one stays readable with its code.
- Restoring `settings` or `all` only fetches; the files take their places at the next start (`omamobile-backup-finish.service`). What was there is in `~/.local/state/omamobile-backup/before`.
- Never print, copy or ask for the backup code or `~/.config/omamobile/backup/key`. Code lost: the owner makes a new one in Settings > Backup.
