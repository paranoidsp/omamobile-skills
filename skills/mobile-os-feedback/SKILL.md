---
name: mobile-os-feedback
description: >
  Send feedback about Mobile OS (omamobile on the OnePlus phones) as an issue on the repository this phone is set up for: a bug, an annoyance, something slow, or an idea. Gathers the phone's details and an optional screenshot, looks for an existing issue, shows the text, and files or comments with gh after a yes. Triggers: feedback, report this, this annoys me, report a bug, file an issue, suggest a feature, "the phone did X", "fix this now" about the phone's system.
---

# Mobile OS feedback

Modelled on Omarchy's `omarchy-contribute`. Everything goes to one place: issues on the repository named in `/etc/omamobile/feedback.conf`.

```bash
REPO=$(sed -n 's/^REPO=//p' /etc/omamobile/feedback.conf 2>/dev/null)
```

No file, or `REPO` empty: nobody has set up a place for feedback. Don't pick one yourself. Gather and show the text
as below, save it as under "`gh` isn't signed in?", and say that the owner can name a repository of theirs in that file.
Bugs, annoyances, slowness and ideas are all welcome; it doesn't have to be a proven bug. If it's clearly the
fault of an app we only install, still file it and say so. Never file with another project from here.

Keep it quick: the user may be typing on a phone. Ask at most one question, and only if you can't tell what
happened. Don't start fixing the problem unless they ask.

## 1. Gather

Read only, no sudo. Skip what doesn't exist on this machine.

```bash
omamobile-sm8150-release                      # release, channel, drift
tr -d '\0' < /proc/device-tree/model; uname -r
date -Is; uptime -p
systemctl --failed --no-legend; systemctl --user --failed --no-legend
coredumpctl list --since -1h --no-pager 2>/dev/null | tail -5
```

Only if it helps, look at the log of the part concerned around the time it happened
(`journalctl --user -u UNIT --since ...`) and quote the few lines that matter, never a whole log.
On a computer instead of the phone, ask which phone it was if that isn't clear, and leave its details out if you can't reach it.

**Screenshot:** for something visible, offer one: `grim /tmp/feedback.png`, or the newest in
`~/Pictures/Screenshots`. Look at it yourself first. Attach it only if the user agrees to that picture.

**Leave out:** passwords, tokens, phone numbers, message text, contacts, Wi-Fi names, IP and MAC addresses,
location, IMEI, file names from home. Replace with `[removed]`. The repository may be public, now or later.

## 2. Look for the same thing

```bash
gh issue list -R "$REPO" --state all --search "<distinctive words>"
gh issue view <number> -R "$REPO" --comments
```

- Same problem, open: comment there, if you have something new (when, how often, another trigger).
- Same problem, closed, and the phone runs the release with the fix: it came back. File a new issue and link the old one.

## 3. Show it and wait for a yes

Show the exact title, text, and picture if any. File only after the user agrees.

```markdown
**What happened:**
**What you expected:**
**How to get there:** (steps, or "happened once at 14:05")
**How much it matters:** (blocks me / annoying / small / idea)

**Phone:** OnePlus 7T, v0.5.6 (testing), kernel ..., up 3 hours
**From the log:** (only if useful)

Filed by <model> via <harness>.
```

Write in the user's own words where you can. Use your real model and harness name.

## 4. File

Write the text to a file first (quotes and backticks break on a command line):

```bash
gh issue create -R "$REPO" --title "..." --body-file /tmp/feedback.md --label feedback,bug [--attach '/tmp/feedback.png#What it shows']
gh issue comment <number> -R "$REPO" --body-file /tmp/feedback.md
```

Labels: `feedback` always, plus `bug` or `enhancement`. Add **`fix-now`** only if the user says it should be
fixed immediately. Without it, it waits its turn. Never write the at-sign in front of
claude yourself: that is how the owner asks for an immediate fix.

End with the link.

**`gh` isn't signed in?** On a phone, its own GitHub token may be there. Use it for this one command, without printing it:

```bash
f=~/.config/omamobile/github-credentials
[ -r "$f" ] && GH_TOKEN=$(sed -nE 's#^https://[^:]+:([^@]+)@github\.com$#\1#p' "$f") gh issue create ...
```

If that fails too, don't sign in and don't install anything. Save the text (first line `# title`, second line
`labels: feedback,bug`) as `~/.local/state/omamobile/feedback/<date>-<short-name>.md`, with the agreed picture next to
it under the same name. Say that it's saved on the phone and not on GitHub yet. On the maintainers' own phones, saved feedback is
collected and filed later; everyone else can file it once `gh` is signed in.
