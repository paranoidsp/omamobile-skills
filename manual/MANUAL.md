---
updated: 2026-12-31 20:00:00
---

# Your phone: owner's manual

For the OnePlus 7 and OnePlus 7T running Omamobile (Arch Linux with the Omarchy desktop, made for touch).

## Before you rely on it

- **Emergency calls are untested.** Don't count on this phone for one. Keep another way to call for help.
- **On the OnePlus 7T, "Previous snapshot" also takes back your files.** See "Go back after a bad update".
- The alert slider at **the bottom means silent**. Check where yours stands.

## Get around

| To do this | Do this |
|---|---|
| Open the list of apps | swipe up from the bar at the bottom (the pill) |
| Switch between open apps | over an app, swipe up and hold on the pill |
| Go back | swipe in from the left or right edge |
| Quick settings and notifications | pull down from the top |
| Keyboard up or down | double-tap the pill, or tap the keyboard key at its end |
| Keyboard over a full screen | pull down from the top edge, tap the **Keyboard** tile |
| Leave a full screen | swipe in from the edge twice (the first swipe only shows the arrow) |
| Speak to the phone | hold the pill |
| Lock and screen off | press Power |
| Wake | press Power, or double-tap the dark screen |
| Power menu (restart, shut down) | hold Power until it opens |
| Screenshot | press Power and Volume Down together |
| Make a folder | hold an app and drop it onto another; tap the folder's name to rename it |
| Turn the screen | the auto-rotate tile; with it off, a turn button appears when you hold the phone sideways |

In the Camera app a volume key takes the photo. While an alarm rings, a volume key snoozes it. While a call rings, the first press of a volume key silences it; after that the keys change the ringtone's volume.

## Sound, volume and the slider

- **Alert slider:** **top rings, middle vibrates, bottom is silent.** To turn the ends round: Settings > Sound & Haptics > "Alert slider: ring is".
- **Volume box:** press a volume key. One upright slider appears beside the keys, for one sound: the call's volume in a call, the ringtone's while a call rings, otherwise what is playing (Media when nothing is). The keys and your finger move it. The button above it changes between ring, vibrate and silent; the one below opens all four volumes and Sound settings (not on the lock screen). It goes away after 3 seconds or when you touch beside it.
- **Four volumes:** Media, Calls, Ringtone & notifications, Alarms.
- The volume slider in the pull-down moves the call's volume during a call.
- **In a call (from v1.5.8):** on a OnePlus 7T each press of a volume key changes the voice clearly, on the earpiece and the loudspeaker. The level you had set sounds as before, so its number is higher now. With a Bluetooth headset the keys and the slider change the headset's own volume.
- **Notifications** have two short sounds of their own, quieter than the ringtone.
- **Do not disturb** (the Silence tile) stops banners and notification sounds. It does not stop alarms.
- **Alarms** ring when the slider is at ring. At vibrate and silent they do what you chose in Settings > Sound & Haptics (at first: ring out loud on vibrate, stay off on silent).
- **Earphones:** Bluetooth earphones work; some Apple, Oppo and OnePlus models also show their battery.

## Type and dictate

- **Special signs:** hold a letter (hold **d** for $). In the terminal there is an extra row above the letters; slide sideways from a key for more.
- **Bring the keyboard up on any screen** (from v1.5.7): pull down from the top edge and tap the Keyboard tile, also over a video or a full-screen browser. It stays until you hide it or go to another app.
  The tile was put into the first row for you once; move or remove it as you like.
- **Escape:** Back does what Escape does. If the keyboard is up, the first Back puts it away. The terminal's keyboard has an Esc key, and (from v1.5.8) the text keyboard has one on its ?123 view, where the letters have Mic. Password and number fields don't.
- **Move the cursor:** slide on the space bar.
- **Keyboard height, one-handed, digit row, swipe typing:** hold the comma key.
- **Small keyboard:** the Mini key; the left key on it brings the full one back.
- **Autocorrect:** Backspace right after a correction puts your word back and remembers it. To make it forget a word, hold that word above the keys and tap Forget.
- **Dictation:** tap the Mic key, speak, tap Done. Your speech is turned into text on the phone. If it hears no speech, it types nothing.
- The keyboard's settings are under Settings > Keyboard.

## Talk to the agent: the audio button

The round button at the edge of the screen (a thin pill when left alone).

**It is off at first.** Until you switch it on, a tap on the round button opens a small box: speak, then choose what happens with the words
(a phone command, a question to Claude, text for the app, or copy).

**Switch it on:** Settings > System > Screen agent > **Audio button**. It needs Claude Code on the phone, signed in with your account. What you say
goes to Claude and counts towards your plan. The same switch turns it off again; "Screen agent bubble" above it takes the round button away altogether.
With the audio button on:

- **Talk:** tap it, speak, tap again. Or hold it, speak, let go. The words go straight to Claude, in a window over the lower part of the screen; your app stays above it.
  The microphone is open only while the button is red. The cross throws the words away.
- **It decides what to do:** change something on the phone, answer, file feedback, or work on something longer. It is meant to ask before calls, messages, deleting, buying or
  publishing. Claude's own permission questions come up in the window; answer them there. Words you speak meanwhile wait.
- **The first time** it asks whether to trust its folder. Choose yes once, in the window; your words are kept until then.
- **Bigger, smaller, away:** pull the strip up (or tap the arrow) for a full window, down to close. Closing doesn't stop the work. In the full window the microphone is at the bottom.
- **A dot** on the button: there is an answer, or a question for you. **A ring:** it is working. You also get one silent notification.
- **A new conversation** starts by itself an hour after the last use, or when you say "new topic". "Go on with what we had" brings the last one back.
- **Move it:** drag it along the edge. **Hide it** until the next login: drag it onto the X at the bottom.
- On a locked phone nothing is recorded or sent.

## Video calls in the browser

- **Zoom and others** work in Chromium and its web apps, with camera and microphone. The page asks for both the first time.
- **Front camera first:** install `omamobile-browser-camera` once (`sudo pacman -S omamobile-browser-camera` in the terminal), then close Chromium and open it
  again. The page's own button then turns the camera round. Without it a call starts with the back camera.
- **Google Meet** (from v1.5.8): with `omamobile-browser-camera` installed, a Meet link opens Meet in the browser instead of sending you to the Play Store.
- The phone gets warm in a long call.

## Lock and unlock

- Unlock with your **password** or PIN, or with a **pattern** if you set one (Settings > Lock & Security).
- The password is asked after every restart, after 72 hours without it (you can change the hours), after 10 wrong patterns and after a remote lock. System prompts always ask for it.
- A pattern only opens the screen.

## Encryption

- **OnePlus 7: the storage is encrypted.** After every restart the phone waits, dark, for your PIN: touch the screen, type it, tap OK. **Until then there are no calls and no alarms**, and nobody can reach it from outside. That also goes for a restart you didn't ask for.
  Keep the 48-digit recovery code on paper. **Without the PIN and without that code your data is gone.** If the phone says the disk or your files can't be opened, don't erase or reinstall anything; get help.
- **OnePlus 7T: not encrypted yet.** The lock screen stops someone who picks it up, not someone who connects it to a computer.

## Battery and sleep

- **Charge limit:** Settings > Power & Battery. At the limit the phone stops charging, so "plugged in but not charging" can be right.
- **Battery saver** turns itself on at 20 % (you can change that) and off at 80 % on the charger. It dims the screen, uses the dark theme, stops animations and makes updates and other background work wait. There is a tile for it too.
- **Sleep:** "Sleep now" (tile or power menu) puts the phone to sleep. Automatic sleep: Settings > Power & Battery > "Sleep when the screen is off". Calls, texts, alarms and Power wake it; chat messages wait until it wakes. If your Settings show "Calls and SMS while asleep" and it is off, calls and texts do not wake the phone.
- **Stay awake:** the tile. The bar shows the time left; tap it for more, no end, off or sleep now.
- **"Battery is weaker than shown":** charge soon, whatever the percentage says.
- Charging slows or stops when the battery is hot. That is on purpose. Charge it in the open, not under a pillow or in the sun.

## Updates

- **Small updates** install by themselves, without a restart (Settings > "Install small updates automatically").
- **Larger updates** wait for you: a notification offers "Install now", or use the Omarchy menu > Update > Omarchy. Unlock the phone first and don't be in a call. Some need a restart; choose a good moment.
- **A new kernel:** before the phone restarts, the update says what to do if the screen then stays dark for 3 minutes: hold Power and Volume Up for 15 seconds. Still dark: don't wipe anything, get a computer.
- **A new kernel does not start by itself.** After the update the phone still runs the old one. To switch, in a terminal: `sudo omamobile-sm8150-boot-update write --force`, wait for "read back OK", then restart. Stay near the phone for that restart, with a charged battery.
- **A new kernel that starts but misbehaves** (sound, Wi-Fi, calls): `sudo omamobile-sm8150-update kernel-previous`, then restart. It puts back only the kernel, not your files or apps. With `--dry-run` it only says what it would do.
- After a restart an update checks the phone. If the phone comes back broken, the update **undoes itself** and restarts once.

## Go back after a bad update

1. Hold Power, then System > **Previous snapshot**. (The row shows only when there is something to go back to.)
2. Type your password. The phone restarts as it was before the last update.

- **OnePlus 7T: this also takes your files back** to that moment: photos, messages, app data and Android's files saved since are lost. **Copy what is new somewhere else first**, or ask for help.
- **OnePlus 7:** your files stay; only the system goes back.
- **With `omamobile-sm8150-snapshot` 0.1.4 or newer** your Wi-Fi networks, Bluetooth pairings, battery history, unlock pattern and password also stay as they are now. Other system settings go back.

## Android apps and Novels

- **Android apps:** open **Android (experimental)** in the app list; the first start takes up to a minute. Tap **Stop Android** when done (it also stops by itself after 10 minutes without use).
  There is no Google Play. Inside Android there is no camera, microphone, location, calls or texts. Uninstalling an Android app deletes what it saved. Install only apps you trust, never a "root" app, and say no if Android asks to allow USB debugging.
- **Novels:** the phone's own reader for web novels, no Android needed. Add a novel to the library to keep it; for places without a network, save its chapters first. If a site asks whether you are human, answer it yourself in the app. Some sources don't work. Text size for chapters is in the app's own settings.

## Settings you might look for

| To do this | Go to Settings, then |
|---|---|
| Make text bigger | Display > Font size (Chromium and web apps keep their own zoom) |
| Night light | Display |
| Wi-Fi addresses, DNS, signal | Network details |
| Notification history | pull down, History |
| Receive files from your other devices | System > Sharing (off at first) |
| See the version and what changed | System information |
| Let apps know where you are | the location switch (off at first) |

## Network

- **Remote login (SSH) is off** on a newly set up phone. To switch it on, in the terminal: `sudo systemctl enable --now sshd`. It takes keys, not passwords.

- A hotel or train Wi-Fi that wants a login: tap the "needs a login" notice. No page? Turn mobile data off, open `http://neverssl.com` in the browser, log in, turn mobile data on again.
- **Airplane mode** turns off mobile, Wi-Fi and Bluetooth, and Tailscale if you use it.
- Calls, texts and mobile data need a SIM that works in this phone.

## If something goes wrong

- **Calls, mobile data and Wi-Fi all gone at once:** the modem crashed. The phone restarts the modem by itself within about a minute; if that does not help, it restarts.

| What you see | What to do |
|---|---|
| Frozen or black screen | unplug the cable, hold **Power and Volume Up** for 15 seconds |
| It restarted by itself | unlock it and go on (OnePlus 7: your PIN first) |
| No keyboard | double-tap the pill, or pull down from the top and tap the Keyboard tile; restart if it stays away |
| No sound at all, or no Bluetooth | restart |
| Mobile data says connected but nothing loads | mobile data off, wait 10 seconds, on |
| An app is stuck | close it and open it again |

**Never hold both volume buttons while a cable is plugged in.** If you ever see Android asking to erase or reset, don't accept: switch off and get help.

**Lost phone:** there is no remote erase. If someone looks after your phone from a computer, they can ring it (it rings until Stop is tapped), find it and lock it with a message. Also block the SIM.
