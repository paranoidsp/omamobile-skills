# omamobile-skills

The default agent skills on an Omamobile phone. The package puts them in `/usr/share/omamobile/skills`;
`omamobile-skills-link` (from omamobile-settings) links them into Claude and the other agents at login. A skill of
your own with the same name wins and is never overwritten.

| Skill | What it does |
|---|---|
| `mobile-os-feedback` | Turns "feedback: ..." into an issue on GitHub, with the phone's details, after you've seen the text |
| `omamobile-settings` | Reads and changes phone settings through `omamobile-set` (journaled, undoable, with rollback) |
| `omamobile-phone` | Portable read-only diagnostics and safe troubleshooting for shell, keyboard, lock, sound, battery, camera, network and updates |
| `omamobile-make-app` | Builds, tests and packages an app without a phone. Can be given to an agent alone: copy the folder `skills/omamobile-make-app` |

`omamobile-settings` moved out of the `omamobile-settings` package (0.2.0-69) so all default skills ship from this
low-risk text-only package.

## The owner's manual

`manual/MANUAL.md` becomes `manual/index.html` (`manual/render.py`, checked by `test/all`) and the app **Manual**, which opens the page
in the browser without internet. `manual/agents.html` shows the skills to people (`manual/render.py --skills skills`), and the
agents read `MANUAL.md` for what the owner sees and does: a fact stands in one of the two, never in both. The manual is a copy: change the text where the releases are kept, then copy it here with each release.

**Add a skill:** one folder in `skills/` with a `SKILL.md` (`name` = folder name, `description`), a row here, a new
number in `version`, an entry in `CHANGELOG.md`, then `test/all`. Text only: nothing here may run as root, so updates
stay low risk. No private details in a skill.
