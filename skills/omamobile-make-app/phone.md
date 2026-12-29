# The phone, for someone who doesn't have one

Sizes are logical pixels, the ones QML uses. Measured on a OnePlus 7 on 2026-12-29 unless marked "worked out".

## Room for the app

| | OnePlus 7 | OnePlus 7T |
|---|---|---|
| Panel, scale | 1080 × 2340, 2.25 | 1080 × 2400, 2.4 |
| Whole screen | 480 × 1040 | 450 × 1000 |
| **Your window** | **480 × 940** (worked out) | **450 × 900** (worked out) |
| **With the keyboard up** | **480 × 581** | about 450 × 540 (worked out) |
| Landscape | about 1040 × 380 (worked out) | about 1000 × 350 (worked out) |

- The status bar takes 44 at the top, the Home strip 56 at the bottom, the keyboard 359. The system keeps these free: **you never add room for them**, and nothing of yours is covered.
- The window is always maximised. You can't choose its size, place it or open a second one beside it. Set no minimum size above 320 × 300, or part of the window falls off the screen.
- When the keyboard comes, **the window gets shorter**. Content must scroll, and the field being typed in must stay in view. The person can choose taller keys, so less than 581 can be left.
- Phones differ in size and scale. Use layouts, not fixed positions.

## Touch

- **Anything to tap is at least 56 × 56,** also when its picture is small. 8 or more between two targets.
- No hover, no right click, no tooltips. What a long press does must also be reachable another way.
- **The outer 14 on the left and right belong to the system's Back gesture.** No button or slider may need them, and no sideways swipe may start there. Keep content 16 from the sides.
- A swipe up from the bottom goes Home; a pull from the top opens quick settings.
- The most used action goes in the lower half, where the thumb is. Dangerous ones don't sit beside it.
- Text 16 or larger, small notes 14, with a contrast of 4.5:1. A `ListView` for anything that can grow; it scrolls in one direction.
- Show within 0.1 s that a tap arrived. Anything over a second shows what it is doing, and can be stopped.

## Back

A swipe in from a side edge reaches the app as the **Escape** key. So:
- Escape closes the open dialog or menu, else goes one page back.
- On the first page Escape does nothing. It never quits the app and never throws work away.
- Pages also have a visible Back button at the top left.

There is no Quit button: people close an app from the overview. **It can be closed at any moment**, so save as things change, not on exit, and open again where the person was.

## Keyboard and text

- The on-screen keyboard comes by itself when a normal text field gets the focus (`TextField`, `TextArea`), and goes when it loses it. Don't draw your own, don't start with the keyboard up unless typing is the app's job.
- Say what a field is for: `inputMethodHints: Qt.ImhDigitsOnly`, `Qt.ImhUrlCharactersOnly`, `Qt.ImhEmailCharactersOnly`, `Qt.ImhNoPredictiveText`. Passwords: `echoMode: TextInput.Password` with `Qt.ImhSensitiveData`.
- The keyboard corrects words by erasing and retyping. Don't change or format the text while someone types; do that when the field loses the focus.
- Nothing may depend on Ctrl, Alt, Tab, function or arrow keys. Shortcuts are welcome as an extra: a phone can have a keyboard attached.

## Sleep, battery, speed

- With the screen off the phone sleeps and **your program stands still**; timers don't fire. After waking, compare clock times instead of counting ticks. An app that must wake the phone (an alarm) needs help from the system: write it in `HANDOVER.md`.
- Pause work when `Qt.application.state !== Qt.ApplicationActive`. Playing sound is the exception.
- The processor is from 2019 and shares its memory with everything else. Aim for a window within a second and under 200 MB. Load pictures at the size shown (`sourceSize`), lists piece by piece. No blur or large shadows.
- The network comes and goes and may cost money. Work offline as far as you can, use a timeout, keep what was loaded, try again when asked.

## What the system offers

| Need | Use |
|---|---|
| Choose or save a file | the desktop portal (`org.freedesktop.portal.FileChooser`) over D-Bus; never `QFileDialog` |
| Open a link or a file elsewhere | `Qt.openUrlExternally(url)` |
| Notification | `org.freedesktop.Notifications` over D-Bus; only for what the person asked for |
| Sound | Qt Multimedia (`qt6-multimedia`), through PipeWire; the volume keys then work |
| Video work | `ffmpeg` with `QProcess` |
| Secrets | the Secret Service (`libsecret`), never a plain file |

**Not to be assumed:** camera, microphone, location, calls, texts, contacts, Bluetooth, fingerprint, vibration, tilt. Each needs a trial on a phone. Put it behind a small C++ interface with a stand-in for the tests, handle "not there", and list it in `HANDOVER.md`.

## What is installed (December 2026)

Rolling release: Qt 6.12, GTK 4.24, libadwaita 1.10, Python 3.14, SQLite 3.55, FFmpeg 9.1, glibc 2.43. Fonts: Noto (with CJK and emoji), Liberation, JetBrains Mono Nerd. Don't bring your own fonts.
