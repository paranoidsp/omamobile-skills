# Changelog: Omamobile agent skills

What changes for someone using the phone, newest first. A version is what `pacman -Q` shows.

## 0.3.16

- The manual is true for v1.6.3: the all-in-one sign and its size, how long a key is held for its symbol, a setting's path and search in Settings, and the notice after an update that was undone.
- It says where the phone maker's own files come from: your own phone's storage, never a download.
- Agents know the new status bar choice, the hold time and how to tell that an update went back.

## 0.3.13

- The manual has a chapter on the phone's own backup and one on profiles, and says what the screen means when the desktop does not start.
- Agents know the backup, a profile's page and the guard for a desktop that keeps ending.

## 0.3.12

- The manual is true for v1.6.0: reporting a problem from Settings, the vibration page and four alarm sounds, screen-off and lock times, Stay awake ending by itself, the Battery page, correction in the terminal and the address bar, debug logging, remote login, and how a new kernel reaches a phone on `stable` and on `testing`.
- The manual no longer assumes that every phone is encrypted, and no longer names a switch that public phones don't have.

## 0.3.11

- Going back after a bad update leaves your files alone on the OnePlus 7T too; the manual said otherwise.
- Feedback goes to the repository the phone is set up for (`/etc/omamobile/feedback.conf`), and nowhere if none is named.
- The manual says how to switch on remote login, which is off on a new phone.

## 0.3.9

- The manual is true for v1.5.9: how to switch to the new kernel and back, and what happens when the modem crashes.

## 0.3.8

- The manual is true for v1.5.8: call volume, Esc on the ?123 view, Google Meet links, what to do if a new kernel stays dark, and what going back keeps.

## 0.3.6

- The app-building skill is corrected after its first real app: sound that obeys the media volume, pictures that don't hang on background work, dark dialogs, packaging before a repository is published, and new notes on background work, the microphone, notification buttons, sharing and long lists.

## 0.3.5

- The manual is true for v1.5.7: the volume slider, the keyboard over a full screen, the audio button (off at first) and video calls in the browser.

## 0.3.3

- New skill `omamobile-make-app`: an agent on any computer, without a phone, can build, test and package an app for Omamobile and hand over a Git repository.

## 0.3.2

- **Manual** also shows what the agents on the phone know: a link under each chapter, and one page with all their instructions.
- Agents answer "how do I ..." from the manual's own text, one chapter at a time.

## 0.3.1

- **Manual** in the app list: how to use the phone, readable without internet.

## 0.2.0

- All default agent skills now come from `omamobile-skills`: `mobile-os-feedback`, `omamobile-settings` (moved out of `omamobile-settings` 0.2.0-69), and `omamobile-phone` (portable diagnostics and safe troubleshooting for every Omamobile phone).
- A user's own skill of the same name always wins and is never overwritten by `omamobile-skills-link`.
- Text only: no executable scripts or root helpers are shipped in this package.

## 0.1.0

- Initial release with `mobile-os-feedback`.
