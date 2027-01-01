---
updated: 2027-01-01 23:22:00
---

# Your phone: owner's manual

For the OnePlus 7 and OnePlus 7T running Omamobile (Arch Linux with the Omarchy desktop, made for touch).

## Before you rely on it

- **Emergency calls are untested.** Don't count on this phone for one. Keep another way to call for help.
- The alert slider at **the bottom means silent**. Check where yours stands.
- There is no sound recorder app yet.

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
- **Alarm sound:** Settings > Sound & Haptics > "Alarm sound": **Beeps** (at first), **Warm**, **Bell** or **Soft**. A tap plays one. Each starts softly and is at full level after 10 seconds.
- **Vibration:** Settings > Sound & Haptics > Vibration. For **Alarm**, **Call** and **Notification** you set Strength, Length and Pause, and whether it starts "At once" or "Softly"; for **Key press**, Strength and Length.
  "Try" plays that one alone, also on silent; "Back to our values" undoes your changes. Messages, email and other notifications buzz the same way, twice.
- **Alarms** ring when the slider is at ring. At vibrate and silent they do what you chose in Settings > Sound & Haptics (at first: ring out loud on vibrate, stay off on silent).
- **Earphones:** Bluetooth earphones work; some Apple, Oppo and OnePlus models also show their battery.

## Type and dictate

- **Special signs:** hold a letter (hold **d** for $). How long you hold it: Settings > Keyboard > "Hold a key for its symbol after", with a box to try it. In the terminal there is an extra row above the letters; slide sideways from a key for more.
- **Bring the keyboard up on any screen** (from v1.5.7): pull down from the top edge and tap the Keyboard tile, also over a video or a full-screen browser. It stays until you hide it or go to another app.
  The tile was put into the first row for you once; move or remove it as you like.
- **Escape:** Back does what Escape does. If the keyboard is up, the first Back puts it away. The terminal's keyboard has an Esc key, and (from v1.5.8) the text keyboard has one on its ?123 view, where the letters have Mic. Password and number fields don't.
- **Move the cursor:** slide on the space bar.
- **Keyboard height, one-handed, digit row, swipe typing:** hold the comma key.
- **Small keyboard:** the Mini key; the left key on it brings the full one back.
- **Autocorrect:** Backspace right after a correction puts your word back and remembers it. To make it forget a word, hold that word above the keys and tap Forget.
- **In the terminal** it corrects what you type at Claude Code's prompt (typing slips, capitals, don't and I), and nothing else: the shell, editors and other programs get what you type,
  as do lines that begin with / ! or #, paths, file names, options and anything with a digit. **In the address bar** it corrects a search from the first space on; a single word and addresses stay as typed.
  Both switch off with Settings > Keyboard > "Correct in the terminal and address bar". It works only in the phone's own terminal (foot), also inside tmux. In Claude Code's vim mode, switch it off.
  The first word after you empty the prompt with a long Backspace is not corrected.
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
  publishing. Claude's own permission questions come up in the window; answer them there. What you say while it works is shown in the window and goes in as one message.
- **Feedback by voice is filed nowhere** until you name a place: put `REPO=owner/name` into `/etc/omamobile/feedback.conf`.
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
- **Screen off:** Settings > Display > "Turn the screen off after", from 15 s to 10 min without a touch (1 min at first). Stay awake, and apps that keep the screen on, stop this.
- **Lock later:** Settings > Lock & Security > "Lock after": when the screen turns off (at first), or 30 s to 15 min later. Until the phone locks, a tap, a double tap or Power wakes it without a password, and that tap reaches no app.
  Power while the screen is on locks at once.

## Encryption

- **Is your phone encrypted?** If it waits, dark, for a PIN after every restart, its storage is encrypted. If a restart goes straight to the lock screen, it is not: the lock then stops someone who picks the phone up, not someone who connects it to a computer.
- **On an encrypted phone**, after a restart touch the screen, type the PIN and tap OK. **Until then there are no calls and no alarms**, and nobody can reach it from outside. That also goes for a restart you didn't ask for.
  Keep the 48-digit recovery code on paper. **Without the PIN and without that code your data is gone.** If the phone says the disk or your files can't be opened, don't erase or reinstall anything; get help.
  Instead of a PIN of 10 digits or more you can use a password of 12 characters or more, for example a series of random words. The "abc" key on the PIN screen shows the letters.

## Battery and sleep

- **Charge limit:** Settings > Power & Battery. At the limit the phone stops charging, so "plugged in but not charging" can be right.
- **Battery saver** turns itself on at 20 % (you can change that) and off at 80 % on the charger. It dims the screen, uses the dark theme, stops animations and makes updates and other background work wait. There is a tile for it too.
- **The Battery page:** open **Battery** in the app list, or tap the battery in the pull-down. Choose 6 h, 12 h, 24 h, 3 days or 7 days; the graph and everything below it are for that stretch.
- **What drains the battery:** for two weeks the phone also notes why it didn't sleep and what stayed powered, with no names of networks, places or people. Switch: Settings > Power & Battery > "Find what drains the battery".
- **Sleep:** "Sleep now" (tile or power menu) puts the phone to sleep. Automatic sleep: Settings > Power & Battery > "Sleep when the screen is off". Calls, texts, alarms and Power wake it; chat messages wait until it wakes.
  On a OnePlus 7T automatic sleep is off unless you switch it on, and data that arrives over mobile data while it sleeps is lost.
- **Stay awake:** a tap on the tile keeps the phone awake for 1 hour; hold the tile to add 30 minutes. Settings > Power & Battery > "Stay awake ends after": 30 min, 1 hour, 4 hours, or "Until I turn it off".
  The tile and the bar show the time left; tap it in the bar for more, no end, off or sleep now. While the cable is in, the time stands still.
- **"Battery is weaker than shown":** charge soon, whatever the percentage says.
- Charging slows or stops when the battery is hot. That is on purpose. Charge it in the open, not under a pillow or in the sun.

## Updates

- **Small updates** install by themselves, without a restart (Settings > "Install small updates automatically").
- **Larger updates** wait for you: a notification offers "Install now", or use the Omarchy menu > Update > Omarchy. Unlock the phone first and don't be in a call. Some need a restart; choose a good moment.
- **A new kernel** (the core of the system) starts by itself only on a phone that follows the **`stable`** channel: the update writes it, if the battery is at 30 % or more (10 % on a charger).
- **On `testing`, or any other channel, the phone keeps running the old kernel** until you switch: update, restart, then in a terminal `sudo omamobile-sm8150-boot-update write --force`. Wait for "read back OK" (if it says anything else, don't restart), then restart.
  To see which you are, run `omamobile-sm8150-boot-update auto` in a terminal: `yes` means the update writes it, `no` means you do. A phone is on `testing` unless somebody changed its list (`/etc/pacman.d/omamobile-sm8150-mirrorlist`).
  The "Update channel" switch in Settings is about other packages and doesn't change this.
- **While a kernel is written**, keep the charger in and don't force the phone off: power lost in the middle needs a computer to repair. Stay near the phone for the restart after it.
- **If the screen then stays dark for 3 minutes:** hold Power and Volume Up for 15 seconds. Still dark: **don't wipe anything**; you need a computer with `fastboot` and the start image from the previous release.
- **A new kernel that starts but misbehaves** (sound, Wi-Fi, calls): `sudo omamobile-sm8150-update kernel-previous`, then restart. It puts back only the kernel, not your files or apps. With `--dry-run` it only says what it would do.
- After a restart an update checks the phone. If the phone comes back broken, or the update had ended with an error, it **undoes itself** and restarts once. An encrypted phone then asks for the PIN a second time. From v1.6.3 on, the phone then says once that it went back, why, and what to do (not between 03:30 and 08:00). Settings > About phone shows the version you have.
- **"Could not check for updates":** the phone is offline, or a server is slow. Try again in a few minutes.
- **v1.6.1 never arrived?** The update ended with an error and the restart took it back. Nothing is lost. Restart once more if you haven't since, then update again: v1.6.2 and newer repair this.

## Go back after a bad update

1. Hold Power, then System > **Previous snapshot**. (The row shows only when there is something to go back to.)
2. Type your password. The phone restarts as it was before the last update.

- **Your files stay**, on both phones: photos, messages and app data. Only the system goes back.
- Your Wi-Fi networks, Bluetooth pairings, battery history, unlock pattern and password also stay as they are now. Other system settings go back.

## Back up your phone

Settings > **Backup** (on the first page). The phone saves your settings and files in a place you choose, once a day, and encrypts them before they leave it. It is **off until you set it up**.

**Set it up**

1. **Where to?** A USB stick or a shared folder (tap it in the list, or type its path), or a cloud: first sign in to it once in a terminal with `rclone config`, then type `name:folder`. The backup goes into a folder `phone-backup` there.
2. Tap **Start a new backup there**. The phone shows your **backup code**, 6 groups of 5 letters and digits. **Write it down and keep it away from the phone**, then type its last group.
3. Tap **Back up now** for the first one. It takes longer than the later ones.

**The code.** It opens the backup on another phone. **Without the code and without this phone nobody can read the backup, and nobody can help.** It is not the recovery code of the phone's storage. You see it once; "New backup code" makes a new one and the old one stops working.

**When it runs:** by itself while the phone is charging and awake, with 30 % battery or more and not too warm, about a day after the last one. A cloud also needs a Wi-Fi that doesn't count your data (never mobile data). A stick must be plugged in. After 3 days without a backup the phone tells you. It keeps the last 3, then one a day for 7 days, one a week for 4 weeks and one a month for 6 months.

**Bring back a file:** Bring something back > type a part of its name > Find > tap it. It comes back **beside** the file that is there now, with the date in its name. Nothing is overwritten.

**Bring back everything, or only the settings, from a day:** Bring something back > tap the day > choose. The files are fetched first and take their places **at the next restart**. What was on the phone is kept aside; files that are only on the phone stay.

**A new phone:** set up the phone, open Settings > Backup, choose the same place, type the backup code under "Coming from another phone?" and tap **Open that backup**. Choose "Everything" or "Only the settings", then restart. Afterwards **Which apps are missing?** lists your apps and offers to install them (a terminal window opens). From then on the old phone can no longer write to this backup.

**What is not in it**

- The system itself, and the apps: apps are listed and installed again.
- Caches and things that can be downloaded again (developer tools, app store apps, download caches).
- What Android apps saved.
- Wi-Fi passwords, Bluetooth pairings, and the modem's own data.
- Sign-ins and keys (saved passwords, signed-in web apps, SSH keys), unless you switch **Sign-ins and keys** on. With it on, whoever opens the backup is signed in as you.
- A folder that holds a file named `.nobackup`, and anything mounted inside your home folder.

**Switch it off:** "Switch the backup off". What is already saved stays where it is and opens with the code.

**Not tried yet:** a real cloud, a real USB stick, and bringing a backup to a freshly installed phone. It was tried with folders, and on one phone with made-up users. **Don't let it be your only copy of anything yet.**

## Profiles

A profile changes many settings at once and can lock some of them. The card at the top of Settings shows the active one. A new phone has no profiles; they come from a settings configuration that somebody keeps for the phone.

- Tap **Profiles**, then a profile. **This switches nothing:** its page shows every setting it holds, a lock sign on those the phone can't change, and where this phone's own value wins.
- For a profile that isn't active, the page begins with **what would change**, old value and new.
- **Switch to ...** at the bottom of that page is what switches. It may ask for your password.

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
| One sign for Wi-Fi and mobile, or for the battery too | Display > Status bar > "Wi-Fi, mobile and battery": two icons, one sign, or all in one |
| The size of the all-in-one sign | Display > Status bar > "All in one: size" |
| Detailed system logs, for finding a fault (off at first) | System > "Debug logging" |
| Tell the project that something is wrong | Report a problem |
| Notification history | pull down, History |
| Receive files from your other devices | System > Sharing (off at first) |
| See the version and what changed | About phone |
| Back up your settings and files | Backup (off until you set it up) |
| Let apps know where you are | Lock & Security > Location (off at first) |

**All in one** is one round sign at the top right: its ring is the battery level (red when low), the percentage and the watts stand to its left, and a bolt means charging. Tap the ring for Wi-Fi and mobile data, the figures for the battery.

**Searching:** a setting with your words as you typed them comes first.

A setting's own page says at the top where it belongs, for example "Keyboard > Typing": tap it to see the settings beside it. After a search, Back once shows that page, Back again returns to your search (from Settings 0.2.0-96).

A switch moves and works at once. Changes made within five seconds are saved together (the ring at the top counts, the tick means saved), and "Recent changes" can undo each one alone.

**Logs:** if your phone kept detailed logs before v1.6.0 and you want to go on, switch "Debug logging" on once after that update, before the next restart.

## Network

- A hotel or train Wi-Fi that wants a login: tap the "needs a login" notice. No page? Turn mobile data off, open `http://neverssl.com` in the browser, log in, turn mobile data on again.
- **Airplane mode** turns off mobile, Wi-Fi and Bluetooth, and Tailscale if you use it.
- Calls, texts and mobile data need a SIM that works in this phone.
- Wi-Fi can be slow to come back after it dropped.
- **Remote login (SSH) is off** on a newly set up phone. To switch it on, in a terminal: `sudo systemctl enable --now sshd`. It takes keys, not passwords, and on a newly set up phone the firewall lets it in over the USB cable only.
- A newly set up phone sends no health snapshots until you switch them on.

## If something goes wrong

- **"The desktop did not start (5 tries)"** on a black screen: your files were not touched. The phone tries once more by itself after 10 minutes; to restart now, hold Power and Volume Up. If it comes back after a restart, ask for help and show that screen.
- **The phone maker's own files** (for Wi-Fi, speakers, sensors and the like) are in nothing you download: the system reads them from your own phone's storage, so keep the phone's original partitions as they are.
- **A notice that some parts of this phone will not work:** a file of the phone's maker is missing on it. The notice names what is affected.
- **Calls, mobile data and Wi-Fi all gone at once:** the modem crashed. The phone restarts the modem by itself within about a minute; if that does not help, it restarts.

| What you see | What to do |
|---|---|
| Frozen or black screen | unplug the cable, hold **Power and Volume Up** for 15 seconds |
| It restarted by itself | unlock it and go on (encrypted: your PIN first) |
| "An install was cut off" | run the command the notice shows, in a terminal |
| No keyboard | double-tap the pill, or pull down from the top and tap the Keyboard tile; restart if it stays away |
| No sound at all, or no Bluetooth | restart |
| Mobile data says connected but nothing loads | mobile data off, wait 10 seconds, on |
| An app is stuck | close it and open it again |

**Never hold both volume buttons while a cable is plugged in.** If you ever see Android asking to erase or reset, don't accept: switch off and get help.

**Lost phone:** there is no remote erase. If someone looks after your phone from a computer, they can ring it (it rings until Stop is tapped), find it and lock it with a message. Also block the SIM.

## Report a problem

Settings > **Report a problem** (on the first page). Write under "What went wrong?" what you did, what happened and what you expected, then tap "Make the report".
It holds your words, the versions, the services that failed and the end of their logs. Numbers, addresses, network names and the serial number are taken out, also from what you wrote.
**Read it before you pass it on:** names of people in running text can remain. Change what you like, then "Copy", "Save file" or "Issue page" (the project's page, filled in).
**Nothing is sent by itself.**
