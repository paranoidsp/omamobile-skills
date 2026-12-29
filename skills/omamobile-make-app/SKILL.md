---
name: omamobile-make-app
description: >
  Build and package an app for omamobile (Omarchy on phones: Arch Linux ARM, Hyprland, Qt 6) without having a phone. Starts from a working touch app in C++ and Qt Quick, tests it offscreen at real phone sizes with the keyboard up, draws screenshots to look at, packages it for pacman, and leaves a Git repository the omamobile maintainers can pull, build for the phone and ship. Use when asked to make, port, fix or package an app for omamobile, Mobile OS, or an Omarchy phone. Triggers: phone app, mobile app, omamobile app, touch app, app for the OnePlus, package for the phone.
---

# Build an app for omamobile

omamobile is Omarchy on a phone: Arch Linux ARM (aarch64), Hyprland on Wayland, Qt 6, pacman packages. You build the app in its own Git repository, on any computer. You have no phone, and you don't need one: the maintainers build the arm package from your repository, try it on a phone and ship it.

**You deliver:** a Git repository with the source, passing tests, `packaging/PKGBUILD`, a filled-in `HANDOVER.md` and a tag `v<version>`. Nothing else: no built packages, no installer script, no package server.

## Start

1. Settle the one job the app does. Ask only if that isn't clear. If a website already does it well, say so: omamobile can add a website as an app, with no package at all.
2. You need Arch Linux, or its container: `docker run -it -v "$PWD":/app -w /app archlinux`. Install
   `pacman -Syu --needed base-devel git cmake python qt6-base qt6-declarative qt6-svg qt6-wayland ttf-liberation`.
   Work as an ordinary user, because `makepkg` refuses root. Another distribution may do for writing, if its Qt is 6.8 or newer; the package check still needs Arch.
3. Pick a short lowercase name (`tally`). It is the program, the package, the icon, the `.desktop` file and the window's app id, all the same. Check that Arch has no package of that name (`pacman -Si <name>`).
4. In a new, empty folder run `python3 <this skill>/scaffold.py <name> "<Display Name>"`. It writes a small working app and runs its tests. Change it one piece at a time and keep `bin/test` passing.
5. Read `phone.md` (beside this file) before you design a screen. It has the sizes, the gestures and what the phone does differently, and how to do: work that goes on with the window closed or the screen off, the microphone, notification buttons, made-up content, optional programs, sharing, an app that is one long list.

## Commands in the new project

| Command | Does |
|---|---|
| `bin/build` | builds into `build/` |
| `bin/test` | builds and runs all tests, without a display |
| `bin/look` | draws the app at every phone size, dark and light, into `build/look/*.png` |
| `bin/look --tap settingsButton` | the same after pressing the button with that `objectName`; several names in order, separated by commas |
| `bin/package` | builds the pacman package from the last commit, runs its tests, lists what is in it |

## How the app is made

- **C++ does the work, QML does the screen.** State and actions live in `src/backend.*`; QML shows properties that have a `NOTIFY` signal. Anything slow runs off the GUI thread or as an asynchronous `QProcess`.
- **Colours, corners and language come from the system.** Use `theme.background`, `theme.foreground`, `theme.accent`, `theme.accentForeground` (text on the accent), `theme.colors.<name>` and `theme.radius`. Never a fixed colour. Themes can be light. Every visible text is `qsTr("...")` and stands in `src/i18n/en.json`; a test fails if one is missing.
- **Keep `src/theme.*` and `src/translator.*` as they are.** They are the same in every Omarchy app.
- **The user's data** goes into `QStandardPaths::AppDataLocation`, settings into `AppConfigLocation`. Save with `QSaveFile`. Ask before deleting, or offer Undo.
- **Say what is wrong** on the screen when something is missing or fails: no network, no permission, a broken file.
- **Another toolkit** only with a good reason, for example an existing GTK 4 app that already fits a narrow screen. Say why in `HANDOVER.md`. The rules in `phone.md` and the packaging stay the same. No Electron, no Flatpak, no Android code.

## Rules that decide whether it ships

- **Dependencies come from Arch's `core` and `extra`,** and must exist on aarch64: look on https://archlinuxarm.org/packages. Nothing from the AUR, no downloads while building except pinned, checksummed sources, no ready-made binaries.
- **No processor-specific code:** no SSE or AVX without a plain version, no `-march=native`, no assumption that `char` is signed (on arm it isn't).
- **No root, no `sudo`, no setuid,** no system service, no install script in the package, no changes to the user's Omarchy or Hyprland settings. If the job can't be done without one, write what you need in `HANDOVER.md` and stop there.
- **Private by default:** no telemetry, no accounts, no Google services, no self-update. List every network address the app talks to. Never put a key, password, token or personal data in the repository, a test, a screenshot or a log.
- **Kind to the battery:** no polling, no animation that runs forever, nothing left running after the window closes, unless that work is the app's job (`phone.md`).
- **Sound is played with `pw-play --media-role Music`,** never with Qt Multimedia, which goes past the media volume and can be far too loud.
- **A licence** that lets others ship it, and the attribution of everything you copied.

## Check

After each change: `bin/test`. After each change to a screen: `bin/look`, then **open the pictures and look at them**. Tests can't see an ugly or cut-off layout. Look at the smallest one (`450x900`), the ones with the keyboard up (`-keyboard`), landscape, and light as well as dark; then every page and dialog with `--tap`.

The starter's tests hold every screen to the phone's rules: nothing wider than the window, every button at least 56 × 56, the main button still visible with the keyboard up, Back works, no QML warning. A Material control with a shadow (`Button`, `Dialog`, `Pane`) loses its background in `bin/look`: use `TapButton.qml`, or give it a plain `Rectangle` as background; a modal `Dialog` also needs a dark `Overlay.modal`, as the starter's has. If a page doesn't load, `/usr/lib/qt6/bin/qmllint --unqualified disable src/*.qml` says why. **Add each new page to the list `pages` in the test.** Never loosen a test to get it to pass.

## Hand over

1. Write `README.md` (what it does, one screenshot with made-up content, from `demo()` in `bin/look`) and fill in `HANDOVER.md`: every line, and plainly what you couldn't check.
2. Set the version in `CMakeLists.txt` and `packaging/PKGBUILD` (a test compares them) and `depends` to what the program needs when it runs. `bin/package` prints the libraries it links to.
3. Commit, then `bin/test` and `bin/package` from a clean checkout. Both must pass.
4. Tag `v<version>` and push the branch and the tag. If you have no place to push to, leave the repository as it is and say where it is.
5. Report: repository, tag, commit, what it does, test result, open points. **Say that it hasn't run on a phone.** Never write that it works on one.

For a change after that: fix it with a test, raise the version, new tag. Never move a tag that was handed over.
