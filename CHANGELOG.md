# Changelog: Omamobile agent skills

What changes for someone using the phone, newest first. A version is what `pacman -Q` shows.

## 0.3.1

- **Manual** in the app list: how to use the phone, readable without internet.

## 0.2.0

- All default agent skills now come from `omamobile-skills`: `mobile-os-feedback`, `omamobile-settings` (moved out of `omamobile-settings` 0.2.0-69), and `omamobile-phone` (portable diagnostics and safe troubleshooting for every Omamobile phone).
- A user's own skill of the same name always wins and is never overwritten by `omamobile-skills-link`.
- Text only: no executable scripts or root helpers are shipped in this package.

## 0.1.0

- Initial release with `mobile-os-feedback`.
