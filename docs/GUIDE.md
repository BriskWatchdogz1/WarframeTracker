# Warframe Tracker

This guide is also available in German (`GUIDE.de.pdf`).

A Linux program for Warframe that answers one question fast: **which reward
should I take?**

When a Void Fissure run ends, the game gives you 15 seconds to pick one of up
to 4 rewards. Press one key and the tool reads that screen. It ranks the
options against what you already own: does the part finish a set, is it
worth ducats, can you get it another way. The answer shows in the tool's own
window and, drawn over the reward screen itself, in the game.

![The reward screen of a Void Fissure run in the game, with four rewards to choose from. The player names are blacked out.](guide/reward-screen.png)

That is the reward screen in the game (the player names are blacked out for
this guide). One key press later the tool has read it:

![The Rewards page after the hotkey was pressed on that screen: a green banner names the best reward and one card per reward gives the reasons.](guide/rewards-result.png)

This guide is for people who are new to Linux. It starts from the archive you
received or downloaded and ends with your first reward screen and your inventory in the
tool. Every technical word is explained the first time it appears. If you get
stuck, read **How to debug** near the end, and ask whoever gave you the
tool, or the place you downloaded it from.

## What you need

- **An Arch-based Linux** (a Linux that installs programs with the command
  `pacman`). It was tested on Garuda Linux with the KDE Plasma desktop
  (version 6.7, on Wayland, the newer way Linux draws windows). Plain Arch and EndeavourOS use the same packages and
  should work. Nobody has tried them yet. For a Linux without `pacman`, such
  as Bazzite, see **Systems without pacman** under **Install**.
- **Warframe from Steam** (Steam runs Windows games on Linux through a part
  called Proton), with the **game language set to English, German, French, Spanish,
  Italian, Portuguese, Polish or Turkish**. A game in one of these
  is read on the reward screen and in the inventory import, and parts and
  relics are named as the game names them (see **Game language** below). Which
  relic was yours comes from a weaker line of the game's log in every language
  but English. In play
  the tool has only been used with the game in English; a German game was read
  from pictures and recordings and has not been tried in play yet. The other
  six were measured on pictures of public videos only: the reward screen was
  read well there, the inventory clearly worse.
- **The game in a window mode**, not in exclusive fullscreen. The tool reads
  the game's window, and it needs a window to find. Look for the display mode
  in the game's graphics options and choose a windowed or borderless setting.
  The exact wording in the game's menu is not recorded here. Exclusive
  fullscreen has not been tried.
- **A 16:9 game window** (for example 1920x1080 or 3840x2160). The places the
  tool reads on the reward screen were measured on 16:9. The inventory reading
  was written and tested on 4K pictures. At 1920x1080 it has been tested on 4K
  pictures scaled down and on two real recordings of a German game's **Sell**
  view, not on real 1080p captures of the English inventory tabs. If it reads
  many names wrong, tell whoever gave you the tool, or the place you downloaded
  it from.
- **An internet connection** for the first download of the game data, later
  updates of it, the fissure board, the weekly riven prices, the prices of
  mods and arcanes, and a few optional lookups (see **What the tool sends over the network**).
- **1 or 2 monitors.** See the next section.

### One monitor or two

The tool is an ordinary window. It never jumps to the front by itself,
because that would steal your keyboard in the middle of a mission.

- **With 2 monitors,** put the tool on the second one. It updates when you
  press the hotkey, and you see the answer at once.
- **With 1 monitor,** the tool's window sits behind the game. After you press
  the hotkey, you have to switch to it yourself within the 15 seconds, for
  example with Alt+Tab (the usual key to switch windows), or look at it
  after the mission. Nothing brings it forward for you. This one-monitor
  setup has not been tested yet, so treat it as unproven.

## Install

You got a file called `warframe-tracker.tar.gz`. It is an
**archive**: one file that holds many files, like a zip file.

It holds this guide as `GUIDE.pdf` and the list of changes as `PATCHNOTES.pdf`,
both also in German (`GUIDE.de.pdf`, `PATCHNOTES.de.pdf`). The installer speaks
German on a system set to German and English on any other.

### 1. Save and unpack the archive

1. Save the file in your `Downloads` **folder** (a folder is a place that
   holds files).
2. Open the file manager. On KDE it is called **Dolphin**.
3. Right-click the archive, choose **Extract**, then **Extract here**. A
   new folder called `warframe-tracker` appears next to it.
4. Move that folder somewhere you will keep it, for example into your home
   folder (the one Dolphin shows as **Home**, named after your user). The
   installer remembers where the folder is, so **do not move it later
   without running the installer again**.

**Check the download** (worth the minute). The release page where you got
the archive shows its **SHA-256**, a long row of letters and digits that is
different for every file. In a terminal, type this and press Enter:

```
cd ~/Downloads
sha256sum warframe-tracker.tar.gz
```

The row it prints must be the same as the one on the release page. If it is
not, do not run anything from the archive: delete it and download it again.

### 2. Open a terminal in that folder

A **terminal** is a window where you type commands and press Enter to run
them. The installer is run from one, because it has to ask for your password.

1. In Dolphin, open the `warframe-tracker` folder.
2. Right-click an empty spot in the folder and choose **Open Terminal Here**.

A window opens with a line of text that waits for you. That is where you
type.

If you cannot find that menu entry, open the program **Konsole** (on KDE:
press Alt+Space, type `konsole`, press Enter) and type `cd ` followed by the
folder, for example `cd ~/warframe-tracker`, then press Enter. `cd` means
"go into this folder", and `~` stands for your home folder.

### 3. Run the installer

Type this and press Enter:

```
./install.sh
```

The installer does 4 things:

1. It installs the missing **packages**. A package is a ready-made program or
   library that Linux installs for you. This is the only step that needs
   `sudo`, which runs one command with administrator rights. It asks for your
   password. **Nothing shows while you type the password.** That is normal.
   Type it and press Enter. Then `pacman` may ask "Proceed with
   installation? [Y/n]". Press Enter.
2. If you are not in the **input group** yet, it asks **"Add (your name) to
   the input group now? [y/N]"**. Type `y` and press Enter. The **input group** is a list of users that Linux allows to
   read the keyboard directly. The tool needs it to hear your hotkey while
   Warframe has the keyboard. Being in the group means that programs you run
   can read keystrokes. The tool listens for its one key and, while the
   reward overlay is up, for left mouse clicks; it records nothing but the
   card you chose (see **What the tool sends over the network**).
3. It writes a menu entry called "Warframe Tracker" (in the "Games" group).
4. It adds two short commands, `wf` and `wf-gui`, that you can type in a
   terminal. They work after the login in the next step.

At the end it asks **"Start Warframe Tracker now? [Y/n]"**. Press Enter to
start it, or type `n` to start it later.

You can run `./install.sh` again at any time. It only does what is missing.

If you get "Permission denied", type `bash install.sh` instead.

**Double-clicking `install.sh`** also works. Choose **Launch** if Dolphin
asks. The installer opens a terminal window for itself and keeps it open
until you press Enter, so you can read what it did.

### 4. Log out and log in once

The `input` group only counts from your next login. **Log out of the
desktop and log in again once** (a restart does the same). Until you do, the
hotkey cannot hear the keyboard. The Setup page of the tool shows whether it
is active yet.

Logging out closes every program, the game included, so do it before you
play. If you started the tool at the end of the installer, you can press
**Download game data** on its Setup page first (card 1 below). Choosing the
hotkey (card 3) needs the new login.

### Start it later

On KDE: press **Alt+Space** (this opens KRunner, KDE's search box), type
`warframe tracker`, check that the highlighted entry is "Warframe Tracker"
and not the game, and press Enter. On other desktops, open the application launcher
and look under **Games** for "Warframe Tracker". Or type `wf-gui` in a
terminal.

### Systems without pacman (the portable download)

Some Linux systems have no `pacman`, or do not let you change the system
(Bazzite and other "atomic" systems). For them there is a second, larger
archive, `warframe-tracker-portable-x86_64.tar.gz`. It brings its own
Python, Python packages and text recognition (tesseract, with the eight
languages the tool reads), so the installer installs nothing on your system. It needs a 64-bit
Intel or AMD processor.

**This download is new.** It was tried inside a copy of the Bazzite system
without a screen. The hotkey, reading the game's window, the overlays over
the game and the notifications have not been tried on a real Bazzite
computer.

Follow the steps above, with these differences:

- The file has the longer name. The folder it unpacks to is still called
  `warframe-tracker`.
- `./install.sh` asks for no packages. It only checks that the system has
  what the program borrows from it, and prints a `WARNING` line for anything
  missing.
- For the **input group** it runs `ujust add-user-to-input-group add` where
  the system has `ujust` (Bazzite does). It may ask for your password. Then
  log out and in once, as above.
- To answer the input group question without a terminal, run
  `./install.sh --add-input-group`. It adds you without asking, so use it
  only if you agree to what **Run the installer**, point 2, says about the group.

To update, unpack the new portable archive and run `./install.sh` from it, as
under **How to update**. To remove it, run `./install.sh --uninstall` and then
move the `warframe-tracker` folder to the trash; the installer prints what
else you may remove. When you update, take the portable archive again, not the
smaller one.

## First start: the Setup page

The tool opens on its **Setup** page whenever a required step is still open.
The page lists what it needs, one card per step, with a status word on the
right, such as **Done**, **To do**, **Note**, **Waiting** or **Not found**. The first 3 steps are required. The
others help. Work down the page.

The **Open the guide** button at the top opens this guide as a PDF
(`GUIDE.pdf` in the program folder).

![The Setup page on first start: 3 required steps are to do and each card has a button.](guide/setup-first-start.png)

The cards turn to **Done** as you go. This page has the game data and a key,
and is waiting for the login that makes the keyboard access count:

![The Setup page part way: two cards are done, one waits for a new login.](guide/setup-part-way.png)

### Card 1: Game data

The tool needs the names of all items and relics to recognise a reward
screen. Press **Download game data**. It fetches them from Digital Extremes
(the makers of Warframe) and builds a local database (a file on your computer that holds the data). Watch the log under
the button until it says **Done.** Later the button reads **Update game
data**.

![Card 1 with the button Download game data.](guide/card-data.png)

### Card 2: Keyboard access

This card shows whether the tool may read the keyboard. If you answered `y`
to the input group question and logged in again, it says **Done**.

- If it says you are in the group but the session is older, log out and in
  once.
- If it shows a command, the group is missing. Press **Copy**, open a
  terminal, paste the command (in Konsole: Ctrl+Shift+V), and press Enter. It
  asks for your password. Then log out and in once. The card shows your own
  user name in the command; the picture below shows `player`.

![Card 2 when the group is missing: a command to run and a Copy button.](guide/card-input-missing.png)

![Card 2 when you joined the group but have not logged in again yet.](guide/card-input-pending.png)

### Card 3: Hotkey

The **hotkey** is the key you press on the reward screen. Pick one that you
can reach while playing and that neither the game nor your desktop uses.
Examples: F8, Pause, Scroll Lock. If your keyboard has none of these (some
laptops), any other key you never use works too. The tool only listens to the
key. The game still receives it too.

1. Press **Choose a key...**. The card says "Press the key you want to use,
   now."
2. Press the key you want. The card shows its name, for example `F8`, and
   saves it. You do not need to know the key's technical name.
3. The card now says "Press it now to check that it arrives". Press the same
   key again. It says **Received F8. This key arrives.**

Esc cancels the choice. You can choose another key at any time, and it works
at once, without a restart. **Test the key** repeats the check later. If you
choose a key Warframe probably uses itself (Shift, Ctrl, Alt, a letter, a
digit, Space, Enter or Tab), it is saved all the same, and the card says so.

The check on this card works with any window in front, the tool's own
included. Reading a reward screen is different: there the key only does
something while the Warframe window has the keyboard. Pressed anywhere else,
it is ignored.

![Card 3 waiting for you to press a key.](guide/card-hotkey-waiting.png)

![Card 3 after the key was heard: Received F8.](guide/card-hotkey-received.png)

### Card 4: Game log (EE.log)

Warframe writes a log file called `EE.log` while it runs. It tells the tool
which relics your squad opened, so the tool can narrow the possible names, and
which relic you equipped yourself, so the right one is taken off your shelf.
This card is not required, but it helps.

- **Done** shows the file that was found.
- **Found elsewhere** means the file is not where the settings say, but the
  tool found it in another place where Steam keeps games: another drive, or
  the Flatpak version of Steam (Steam installed in another way). Press **Use
  this file**.
- **Not found** means it is nowhere the tool looked. Start the game once,
  because the game writes the file when it runs. If it still says **Not
  found**, choose the file yourself with **Choose file...**.

![Card 4 with the log found.](guide/card-log.png)

### Card 5: Game window

This card only checks that the tool can find the Warframe window. It needs the
game to be running. **Not running** is fine until you start the game. It says
**Done** and the size of the window once the game runs.

![Card 5 while the game is not running.](guide/card-window-absent.png)

![Card 5 while the game runs.](guide/card-window-found.png)

### Card 6: First reward screen

Cards 1 to 3 are all you need to read a reward screen. This card shows the
result of the last time you pressed the hotkey on a reward screen: how many
names were recognised. Until then it says **Waiting**. If the names came out
wrong, it offers a button (see **Your first reward screen**).

![Card 6 before any reward screen was read.](guide/card-reward-waiting.png)

### Card 7: Your inventory

The tool ranks rewards against what you own, so it has to know your
inventory. This card shows what the last import found, and a button to the
Import page (see **Record your inventory**). Until you import, it says **Not
yet**.

![Card 7 after an import: the counts and a button to import again.](guide/card-inventory-held.png)

When the 3 required steps are done, the line at the top turns green and
tells you what to do next.

![The Setup page when everything is done.](guide/setup-done.png)

The **Rewards** page says **Not ready** until the required steps are done and
has an **Open Setup** button that takes you back here.

![The Rewards page before Setup is done.](guide/rewards-not-ready.png)

## Your first reward screen

This is a good first test of the hotkey. The ranking only becomes useful once
the tool knows what you own: until you record your inventory (next chapter),
every part looks missing to it.

1. **Keep the tool running** and start Warframe in a windowed mode. When
   the tool is ready, the Rewards page says **Ready** and names your hotkey.

    ![The Rewards page, ready and waiting for a run.](guide/rewards-ready.png)

2. Play a Void Fissure mission with a relic. (The Fissures page lists the
   missions that are open right now.)
3. When the **reward screen** appears at the end of the mission, press your
   hotkey. You have about 15 seconds.
4. Look at the tool's **Rewards** page (see **One monitor or two**).

The page shows a green banner, **TAKE 1 — name** for the best option, and one
card per reward with the reasons. The words on the cards mean:

| On the card | Meaning |
| --- | --- |
| `3/4 pieces`, `3/4 parts` | You hold 3 of the 4 parts of that set. |
| `COMPLETES SET` | This part is the last one the set needs. |
| `MISSING` | You do not have this part. |
| `OWNED ×2` | You already hold 2 of this part. |
| `BUILT` | You have already built the item. |
| `not mastered yet` / `already mastered` | Whether levelling this item still gives mastery points. |
| `45 ducats` | What the part is worth at the ducat kiosk. |
| `platinum: 15` | What sellers on warframe.market, a trading site, ask for it (see below). Behind it, `often sold` or `rarely sold` says how much the part is traded there. |
| `your relics give ~30%` | The chance that opening the relics you hold gives you this part. |
| `SCARCE`, `NO OTHER SOURCE` | The part is hard or impossible to get another way, for example because its relics are vaulted (they no longer drop). |
| `vaulted` | No relic that still drops gives this part, whether you have it or not. |

On each screen the highest platinum price, the most ducats and the lowest
chance from your relics are written in the colour set for the best value of a
line (green unless you choose another on the **Overlays** page, see **Reward
overlay**), so you see which card is ahead in each, also when it is not the
recommended one.

![The Rewards page with a result.](guide/rewards-result.png)

If the banner says **RESCAN**, the tool could not read the screen, and the
line under it says why. The cards of the screen before are cleared, so that
no old answer stands under it. Press the hotkey again while the reward screen
is still up.

**The platinum price.** The recommendation comes first. The tool then asks
warframe.market for the prices it does not have yet, one after the other, and
fills them in as the answers arrive, usually within a few seconds. A price the
tool fetched in the last 7 days is there at once. The price also counts in the
recommendation (see **How the recommendation decides**): when a price arrives
and another card is now the better one, the green banner and the frame move to
it. The two cards then say what happened: the one now recommended reads **new
pick: platinum price**, the one recommended at first reads **initial selection**. Over
the game the same words stand in a small box under the lines of those cards, and
a thin dashed frame stays round the first one; when the recommendation returns to
it, all of that goes away. Once you have said which card you took, nothing moves
any more. The
number is the middle one (the median) of up to 5 offers from sellers who are
online, so one very cheap offer does not set it. Instead of a number the line
can say:

| On the card | Meaning |
| --- | --- |
| `platinum: waiting` | The answer has not come yet. |
| `platinum: no seller` | The part is traded there, but nobody was selling it when the tool last asked. |
| `platinum: not tradable` | warframe.market does not trade it, for example Forma. |
| `platinum: market unreachable` | The tool asked and got no usable answer, for example because there is no connection. See below for when pressing again helps. |
| `platinum: lookups paused` | warframe.market refused a request a short while ago, so the tool asks nothing for now (see **Platinum prices**). |

Behind the number the line can say how often the part is traded there:
`platinum: 7  ·  often sold` for about the top quarter of the Prime parts (37
sales a day or more), `platinum: 3  ·  rarely sold` for about the bottom fifth
(fewer than 9 a day), and nothing in between. The count is the average of the
last 30 days that warframe.market shows. The tool asks for it after all the
prices, one request for each part, keeps it as long as a price, and it does not
count in the recommendation. The limits and the switch are
`market_often_sold_per_day`, `market_rarely_sold_per_day` and
`market_trade_counts` in the `[sources]` part of the configuration file.

After **market unreachable** you can press the hotkey again while the screen is up,
and the tool asks once more. It does not when the site answered with an error for
just that part, or when the site's list of items could not be fetched: the reward
screen then leaves that alone for 6 hours. **Look up platinum prices** on Ducats,
I want or I offer still asks, if the part is on that list.

A card whose name was not recognised has no price line. To switch the prices
off, open Settings, tab **Rewards**, group **Platinum prices**, and clear **Look up
platinum prices for the reward screen**. It counts from the next press of the
hotkey.

The recommendation is also drawn over the game itself (see **Reward overlay**
below). When that is switched off, or the tool cannot draw it, it appears as a
desktop notification instead (for example `TAKE 2 — Gauss Prime Blueprint`,
with the card's badges below it, without prices), so you can see it without
switching windows. It is sent once: a price that arrives later changes the **Rewards** page, not the notification. While the overlay is shown, the notification is not sent. A reading that failed or found
no name shows **Could not read the reward screen** instead. To turn this off,
clear **Show the recommendation as a desktop notification** under Settings,
Capture.

On KDE this needs one setting. By default KDE holds notifications back while
a fullscreen window has focus, and the game's borderless window counts as
one. Open **System Settings** → **Notifications**, and under **Do Not Disturb
mode**, **Enable automatically**, untick **While a fullscreen application is
focused**. While that is still ticked, a note under Settings, tab Capture, and a
line in `wf doctor` point here.

### How the recommendation decides

The tool compares the options one question at a time, and the first question
that tells two options apart decides. By default the questions come in this
order:

1. Is it a piece you still need for a set you have not mastered yet? (A
   duplicate, or a piece of a set you already mastered, comes after.)
2. Is it hard to get any other way?
3. Does it finish a set?
4. How far along is its set?
5. Which item type is it? By default a Warframe comes before an Archwing, a
   companion, a Necramech and everything else.
6. Is its set smaller?
7. Do fewer relics drop it?
8. Is it a rarer drop?
9. Is it worth more ducats?
10. Does it sell for more platinum?

With this order, questions 2 to 8 only apply to a piece you still need, and
questions 9 and 10 only to an option that adds nothing to a set (a duplicate, or a
piece of a set you already mastered). An option a question does not apply to
comes after the ones it applies to. Among options that add nothing to a set,
the ducats decide first, then the platinum price, then a piece you do not have
before a duplicate, then the item type. Forma is always last.

The platinum question uses the price on the card. While a card shows no number,
it counts as 0. Because it is the last question, it only matters between two
options that are level on everything before it. If you care more about
platinum, move **More platinum** up in Settings. With the price lookup switched
off, this question never decides anything.

If you move a question above question 1, it counts for every option: with
ducats first, the card worth the most ducats wins whether you still need it or
not, and with item type first a Warframe you already hold beats a weapon part
you need. With question 1 last, the whole list is one order.

Under **Settings**, tab **Rewards**, the card **Order of the recommendation**
lets you change this. The arrows move a question up or down (the top line
matters most). Each item type has a number, 1 first, and the same number means
the same weight. **Reset to default** brings back the order above. A change
applies to the next reward screen.

### Tell the tool what you took

Press **I took this** on the card of the reward you picked in the game (the
button also shows the card's number, for example `I took this (1)`). You
can also type the name into the field under the cards. Without leaving the game
you can instead **click the card you take** (see Reward overlay below): the
pick is recorded when the drawing goes away. The tool then adds the
part to your inventory and takes the relic you used off your shelf. If several
relics of that name were possible, it asks which one. If you click no card at
all, your own card, the leftmost, is recorded (see Reward overlay below). A pick
that is neither confirmed nor recorded this way leaves your inventory one short,
and the page reminds you on the next run. A pick recorded from a click shows on the page like one from the button,
with the same way to take it back.

### Only if the names come out wrong: calibrate

The tool looks for the reward names at fixed places, measured on a 16:9
window. For most people **this just works. Do not calibrate unless the names
are wrong** on a reward screen that you can read yourself.

If they are wrong, the Rewards page and Setup card 6 offer **Calibrate with
this screen**. It opens a dialog that already holds the reward screen from
your last hotkey press.

1. Drag one box around the whole first reward on the left, including its
   picture and its name (not the coloured bar below it). Use a
   screen with 4 rewards if you can. At once the dialog shows the rest of the
   row: the card you drew has a **red** frame, the other cards are pale
   **orange**, and the **green** band on your card is where the names are
   read. Under the picture, **Cards on this screen** says how many rewards
   the row has (the dialog takes it from the last reading).
2. Fit it with the keyboard. Click the picture first, then:
    - **Arrow keys** move the red card by 1 pixel, **Ctrl + arrow keys** by 10.
    - **Shift + arrow keys** change its size (Left/Right the width, Up/Down
      the height).
    - **Alt + Left/Right** change the **gap between the cards** (also a box
      under the picture, in pixels); the orange cards follow at once. The cards
      are not edge to edge.
    - **Tab** switches between the red card and the green band (or click the
      band or a card, or use **Adjusting:** under the picture). With the band
      chosen, Up/Down move it and Shift + Up/Down change its height. It has to
      cover both lines of a name that wraps.
    - **Ctrl + Tab** leaves the picture for the next control.

    Three small windows below the picture show the card's corner, the gap and
    the band's corner enlarged 4 times, so a single pixel can be seen.
    **Start from the current regions** puts the frames where the program looks
    now, to fit them from there.

3. Press **Read the names**. The dialog shows what it reads.
4. If the names are right, press **Save**. When **Read the names** recognised
   nothing, **Save** asks first.

**Your own calibration, or the measured values.** Settings, tab Capture, shows one line
(with your own calibration, a button **Use the measured values** above it) under **Calibrate reward regions...**: either "Reward regions: measured
values" or "Reward regions: your own calibration in config.toml (N values)".
An earlier calibration stays in your `config.toml` and overrides the values
measured for the program, which can leave the frames a few pixels off. While
it is there, the dialog starts with a note that lists each value as yours and
as measured, and a button **Use the measured values**. It asks first, showing
the lines it removes from `config.toml`, then removes exactly those lines; the
measured values apply at once. `wf doctor` prints the same in its line
"reward regions".

The picture is kept in memory only and is gone when you close the tool. If
there is no last screen, **Capture the game window** takes one while a reward
screen is up, or **Load a screenshot...** opens a screenshot of the game
window alone. A screenshot of your whole desktop gives wrong places, and the
dialog warns you about it.

![The calibration dialog with the last reward screen loaded.](guide/calibrate-dialog.png)

## Record your inventory

The tool reads your inventory from a recording of your screen or from
screenshots that you make yourself while you look through it in the game.
Nothing reaches your records until the last step, and every import can be
taken back. Mods and arcanes are not read from recordings in this version; how
they get in is under **Mods and arcanes**.

The page also has a box **Mastery from your Warframe profile**. It finds
the items you levelled and sold long ago, which no recording can show. It is
optional. Paste your account id into the box once (the text file
`docs/SETUP.md` in the program folder shows where to find it) and the tool
asks Warframe's server for your profile by itself, at most once a day. The box
shows when it last did, what came back and when it will ask next. The first
time, it only tells you how many items reached their rank cap; press
**Review...** to look at the list and confirm. After that, new items are marked
by themselves and named in the box. The button with the circular arrow asks
right now. Please do not press it again and again: many requests in a short
time once got an address locked out of the game's login, and the box warns you
after 5 in 24 hours. If the server ever refuses, **Copy address** and **Load
saved profile...** are the way in by hand. The box also counts your beasts
(Kubrows, Kavats, Vulpaphylas, Predasites and the Helminth Charger) towards
mastery. No recording can show them: the game's inventory lists a pet under
the name you gave it, so the tool cannot read it from a picture, and the profile
is the only way they get marked.

The page also has a card **Item pictures**. The little icons in the lists come
from Warframe's own content host, one request per picture, only for things you
hold, each picture once. The tool fetches the missing ones by itself, right
after you applied an import and otherwise at most once a day, and only when
something is missing. The card shows what the last run did and when the next
automatic one may come. The button with the circular arrow fetches now; **Stop**
ends a run. If the server does not have one picture, the tool skips it; if it
refuses or cannot be reached, the run ends and the tool does not ask by itself
again for a day, not even after an import. Untick **Fetch missing pictures by themselves** to fetch only with the
button.

![The Import page with its two buttons Choose recording and Choose folder.](guide/import-start.png)

### Step 1: record it

On KDE, the program for screen recordings and screenshots is **Spectacle**.
These are its default keyboard shortcuts, unless you changed them. Meta is
the key with the Windows logo.

- **Meta+Ctrl+R** starts a recording of a window, and the same keys stop it
  ("Start/Stop Window Recording"). **Meta+Alt+R** does the same for the
  whole screen ("Start/Stop Screen Recording").
- **Meta+Print** takes a screenshot of the active window ("Capture Active
  Window"). Spectacle then shows it, and **Save** stores it. **Print** opens
  Spectacle itself.

Unless you change it in Spectacle's settings, recordings go into the folder
**Screencasts** inside **Videos**, and saved screenshots into **Screenshots**
inside **Pictures**. Their names start with `Screencast_` or `Screenshot_`,
followed by the date and time.

How to do it well:

- Switch to Warframe and open your inventory. The game has to be in front.
- Open one tab, for example Warframes. Start a recording, scroll slowly from
  the top of the tab to the bottom, and stop the recording. One recording per
  tab is the easiest way. Screenshots work too: one of each screen, scrolling
  in between.
- Do this for these tabs, each on its own: Warframes, Weapons, Companions,
  Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. The tool
  tracks nothing from the other tabs, so leave them out.
- Do not record the first tab, the one that shows your whole inventory. Most
  of it is things the tool does not track (resources, blueprints, skins), and what
  looks like a tracked name among them ends up as a question in the review. If
  a scan shows that tab, the tool asks before it opens the review.
- On the Companions tab, tick **ONLY SELLABLE** at the bottom right before you
  record. That hides your beasts. The game lists a beast under the name you gave
  it, which tells the tool nothing, and a name that resembles a tracked one
  becomes a question. Beasts are counted from your profile instead (see above).
  MOAs and Hounds stay in the list; the tool does not track them.
- K-Drives on the Vehicles tab carry your own names too, and **ONLY SELLABLE**
  does not hide them. The tool does not track K-Drives. If the review asks
  about one, ignore the reading (**I**).
- Relics are recorded like every other tab, but their numbers go stale first:
  the tool takes a relic off your shelf when you confirm a reward, and it never
  sees the relics you earn. Record the Relics tab again when you want to plan
  with them.
- Pictures may overlap. A tile that appears on two pictures is counted once.
- A gap between two pictures means tiles that are never seen.
- Put the recordings or screenshots of one import into a folder of their own
  (in Dolphin: right-click, **Create New** → **Folder...**, then move the
  files there). The next step reads every picture and video in the folder
  you choose, so leave nothing else in it.

### Step 2: read them

On the Import page press **Choose folder...** and pick that folder. For a
single recording, **Choose recording...** picks one video file. Then press
**Start scan**. The scan takes some minutes. A progress bar shows how far it
is. It reads videos (`.mp4`, `.mkv`, `.webm`, `.mov`, `.avi`) and pictures
(`.png`, `.jpg`, `.jpeg`, `.bmp`, `.webp`), not folders inside the folder.

### Review

After the scan, the **review** shows one list with the questions first. Each
question shows the picture of the tile, what was read, and the names it could
be. Click the right name, or press the keys 1 to 6. Enter jumps to the next
question, **I** ignores a reading, and **M** lets you type a name; **Esc**
takes you from the name back to the list. The arrow keys move through the list
and never change an answer, and the mouse wheel scrolls the list, also over
the number field. Tiles that the scan was sure about are in the list too,
under **Accepted**. Press **Finish review** when you are done.

You can do the whole review with the right hand alone. The number pad
works like the number row: 1 to 6 pick a name, **0** ignores the reading
and moves on, **+** and **-** raise and lower the number of the open
question (or **Ctrl+Up** and **Ctrl+Down**), and its Enter works like Enter.
**Shift+Down** jumps to the next question you have not opened yet, skipping
the readings the scan was sure about; **Shift+Up** or **Shift+Enter** goes
back to the previous one. In the name field, digits, + and - are just text.
The four Requiem relics (I, II, III, IV) are easy to mix up, so when one of
them is among the names, they are always on 1, 2, 3 and 4 in that order.

![The review: a question with a picture of the tile and candidate names.](guide/import-review.png)

### Apply

The last step is a table of every change against what is recorded now. Each
row has a tick. You can untick a row or change a number by double-clicking
it. Rows marked "gone?" were recorded before and are missing from this
capture, whether the number came from an earlier capture, from your own hand
entry ("by hand") or from a relic pick ("picked"); only categories this capture
covers are checked, parts and built items of a category separately (a Prime Parts
recording offers missing parts, never built items). Any number of missing parts is
offered, with a note when it is many; built items are held back when too many are
missing. They are left unticked, because a tab you did not capture
looks the same as something you sold, and a part being built in the foundry is
missing from every capture. The "gone?" rows, which would write 0, and
the pieces a build used up are at the top, so you do not have to scroll to the
end to check them. **Up** and
**Down** move between rows, and **Enter** (also on the number pad) ticks or
unticks the row you are on. Press **Write to database** to apply the ticked
rows.

![The Apply table with one row per change.](guide/import-apply.png)

## How to use

### Every day

1. Start the tool (Alt+Space, type `warframe tracker`, Enter) and leave it
   running.
2. Play. On each reward screen, press your hotkey and read the Rewards page.
3. After you pick, press **I took this** on that card.

### What each page answers

- **Rewards.** Which reward to take. Between runs it shows the relics worth
  opening from your shelf and the sets that are closest to finished.
- **Fissures.** Which Void Fissures are open right now, by era and mission,
  with the time left, and which relic on your shelf suits each one. Under
  "Open next" the relics are sorted by **Chance**: how likely one opening gives
  you a part you still need (the same rule as Plan and Ducats, so a part of a
  finished set is not counted). **At Radiant** is that chance if you refined the
  relic to Radiant; refining raises the rare part's chance and lowers the common
  ones, so it helps only when the part you need is the rare one. Click a relic
  to see everything it drops. A mission type shown in green is a quick one, a
  short run for ten reactant (Capture and Extermination to begin with; a Void
  Storm never counts). You choose which types are quick under Settings, tab
  **Fissures**: one box per mission type and **Reset to default**. The page
  follows at once.
- **Plan.** What to do next: sets that are complete and still not built, and
  the pieces you still need, sorted so that the top of the list finishes
  something.
- **Collection.** Everything the tool knows about what you own. Every search
  and filter box in the tool forgives a typo, and the name fields suggest
  names while you type. The tab **Items** lists every item with its parts and
  where they drop. **Relics** lists every relic and which you hold.
  **Add and correct** is for hand changes: type a part, a finished item or a
  relic into the one name field (a relic as it reads on the tile, e.g.
  `Meso B9 Relic [Radiant]`, in a German game
  `Meso-Relikt: B9 [Strahlend]`) and set the total you hold; the field suggests
  names while you type, also when you misspell one, and the line under it
  says which kind it found. Only a name spelled exactly is saved. Forma, Kuva
  and the like are not counted, and the form says so. You can also
  mark an item as mastered, or save and restore a backup of your records.
  **Recorded by source** lists where your numbers come from and can remove
  everything from one source: its parts, built items, relics, mods and
  arcanes. Mastery is
  kept, and the question shows the numbers first.
  Some weapons are built into another one: two Lex Primes make an Aklex Prime.
  When you select such a weapon on the **Items** tab, there is a box **Keep one
  Lex Prime for myself, not for crafting Aklex Prime** (the same box is in the
  window that opens when you click a set on the Plan or Ducats page). Tick it
  if you want to keep one copy for yourself: the tool then treats one built copy
  as yours and not as material, so it wants one copy more and keeps the pieces
  for it. Without the tick it counts exactly what the recipe needs; once you
  have built enough copies, the remaining pieces of that weapon are offered as
  spare. The tick is saved in the backup.
- **Ducats.** What you can hand in at the ducat kiosk without costing a set a
  piece: spare parts, complete sets of items you have already mastered, and
  items you built more than once. The column **Platinum** shows what the
  cheapest seller on warframe.market asks, and in brackets the highest offer of
  a buyer, for example `12p   (bid 8p)`. The spare parts and the mastered sets
  each have two buttons under their table that fetch the prices of that table
  (see **Platinum prices** below). **It’s gone** in the last column asks first.
  On a spare part it takes all spare copies of that part (what a set still needs
  stays), on a mastered set 1 set, on an item built more than once 1 copy.
- **I want** and **I offer** (the group **Trading**). A message for the
  trading chat: the Prime sets you are missing parts of, and the Prime
  parts no set of yours needs (see below).
- **Mods** and **Arcanes** (in the group **Collection**). What you hold of
  each, rank by rank, and what it sells for (see **Mods and arcanes**).
- **Mods** and **Arcanes** (in the group **Trading**). The spare ones you can
  give away and the ones you are missing (see **Mods and arcanes**).
- **Rivens.** What rivens for a weapon sell for, from Digital Extremes' weekly
  trade numbers. The roll decides the price and the numbers cannot see the
  roll, so read them as rough figures.
- **Import.** Records your inventory (see above).
- **Overlays.** The recommendation drawn over the reward screen, and a grid
  over the game's colour palette (see below).
- **Settings.** Six tabs, like the Collection page: **Appearance** (colours,
  text size, the interface language and the game language), **Game data** (the data update, the prices of mods and arcanes, and the check for a new version of the tool), **Capture** (the game window,
  the hotkey, whether the recommendation also appears as a desktop
  notification, whether the tool keeps a picture of every reward screen, see
  below), **Rewards** (status of the Rewards page, a test capture, the log
  files, whether the reward screen shows platinum prices, the order of the
  recommendation), **Fissures** (which missions count
  as quick) and **Reset** (the two buttons that start over). The version line
  and **What's new** stay at the bottom on every tab.

**A narrow window.** In a narrow window, or with large text, a table first
shortens its columns of names (they end in "...", the whole text is in the
tooltip) and then leaves out columns: **Category**, **Needs**, **Set**,
**Ducats** and **Platinum** on I want and I offer, and on Ducats **Why**,
**Each**, **Total**, **Platinum**, **Category**, **Pieces**, **Ducats** and
**Verdict**. Names, counts and buttons stay. A wider window or a smaller text
size (Settings, tab **Appearance**) shows everything again.

The pages for mods and arcanes leave out columns too. In the group
**Collection** these are **Type**, **Max** and **Copies** for mods, **Max**,
**Copies** and **Have** for arcanes, and after them **Max rank**; the tooltip of
a price then names both prices. In the group **Trading**, **I offer** drops the
two price columns first, and the tooltip of **Worth** names them; in a very
narrow window **Worth** goes too. **I want** drops **To max rank** for arcanes.

![The Plan page.](guide/plan.png)

![The Fissures page with a made-up board.](guide/fissures.png)

![The Collection page.](guide/collection.png)

![The Ducats page.](guide/ducats.png)

![The I want page.](guide/trading-want.png)

![The I offer page.](guide/trading-offer.png)

![The Rivens page.](guide/rivens.png)

![The Settings page, tab Capture.](guide/settings.png)

![The Overlays page, nothing running.](guide/overlays.png)

### Trading

The group **Trading** in the left column has four pages. **Mods** and
**Arcanes** are described under **Mods and arcanes**. The other two, **I want**
and **I offer**, are about Prime parts. Both build a short
message you paste into a trading chat and show
the list it says as a table. Only Prime parts are on the lists, and only
parts that can be traded: a part without a ducat value that is not itself a
built item (Galariak Prime, Sagek Prime) is on neither list.

- **I want** lists the Prime sets you are missing parts of (by default
  only a few), with the parts you need. A set that is built out of other items (Akmagnus Prime
  needs 2 Magnus Primes) appears once and says so.
- **I offer** lists the Prime parts that no set of yours still needs: spare
  copies, and everything of a set you have mastered. For a weapon that is built
  into another (Akmagnus Prime needs 2 Magnus Primes) it keeps back the pieces
  for as many copies as you still have to build, plus one if you ticked the
  keep box for it (see Collection).

Under the title, a line says when your stock last changed and when you last
imported your mastery from the profile page ("not recorded yet" until you have
done that once). If either is old, import first; the list is only
as good as what the tool knows.

**Filters.** On **I want**: **Sets missing at most** a number of parts (0 means
no limit: every set you are missing a part of; with a limit, a line under it
says how many more sets miss more parts), **Only sets I
have not mastered** (on), **Vaulted only**, and a row of category buttons
(All, Warframes, Primary, and so on; pick several to show all of them). On
**I offer**: **Cheapest seller asks at most** a number of platinum (0 means no
limit) and **Include parts without a price**. Without a limit, parts with no
price are on the list; with a limit, they are left out until you tick the box.
On both pages, **Trade for** decides what the message offers or asks in
return: **Parts (same ducat value)**, **Platinum** or **Parts or platinum**.
The number of parts, the limit and **Trade for** are remembered; the ticks and
category buttons are not.

**Prices.** The column **Platinum** shows what the cheapest seller on
warframe.market asked the last time the tool looked, and how long ago, for
example `12p · 3 d ago`. An old price stays on the list with its age. The two buttons
above the table fetch prices, as on the Ducats page (see **Platinum prices**
below); the numbers on them are counted before the price limit is applied.

**The message.** Under the table, the preview shows the message exactly as it
will be copied, and it is exactly what the table shows. The title, the line
about what you trade for, and the brackets after each part are made from
**Trade for** and cannot be typed over. On **I want**, the title names the
number you set under **Sets missing at most** ("Prime sets I still need 1-3
parts for"; "Prime sets I still need parts for" with 0). With **Platinum** or **Parts or platinum**, the brackets hold the
price of the cheapest seller on warframe.market, as the tool last stored it,
and the message names the day it was checked (or the first and last day, if
the prices are from different days). A part without a stored price gets no
platinum in its brackets; a line under **Trade for** says how many parts that
is, and **Look up platinum prices** asks for them. The same line says how many
parts are not traded on warframe.market at all, and how many had no seller
when the tool last asked. **Look up platinum prices** does not count those: it
asks about a part without a seller again 7 days after the last lookup, and
**Refresh all prices** does so sooner. Press **Copy message**, then
paste it into the chat. The button reads **Copied** for a moment, and beside it
the tool says how many characters it copied; it only copies text, the chat does
its own formatting.

**As a table or a page.** Under **Copy message** are three more buttons.
They all use exactly the parts the table shows, so change the filters first.

- **Save as CSV...** asks where to save (suggested name like
  `i-want-2026-10-21.csv`). Open the file in LibreOffice Calc or another
  spreadsheet program: one line per part, with the numbers as plain numbers.
- **Save as HTML...** asks where to save a web page of the list (suggested
  name like `i-offer-2026-10-21.html`). It is one file you can open in any
  browser, print, or send to someone. Printing gives dark text on white paper.
- **Open in browser** writes the same page to the `trading` folder inside the
  tool's data folder (`~/.local/share/warframe-tracker/trading/i-want.html` or
  `i-offer.html`) and opens it. The file is replaced each time. The page
  shows the full path after it opened, or says that the desktop did not open
  it.

After a save the page says where the file went. Neither file contains
anything beyond the list.

**Keeping the lists true.** The last column books what happened in the trade.
On **I want**, **Got one** adds 1 of that part to your stock, the same as
setting the count on the Collection page under **Add and correct**. On
**I offer**, **It’s gone** asks first and then takes 1 spare copy off your
stock. It never takes a piece a set of yours still needs. After **Got one** a
line at the top of the page says what was booked; **Undo** next to it takes
exactly that back. The tool does not
send or sell anything; it only keeps its own records.

### Platinum prices

All platinum prices of parts and sets come from warframe.market. Opening a page
never asks for them. (Mods and arcanes work differently: the tool fetches their
prices by itself, see **Mods and arcanes**.) The tool asks only when you press the hotkey on a
reward screen (see **Your first reward screen**) or **Trigger test capture** in
Settings, which does the same, or one of two buttons on the pages **Ducats**,
**I want** and **I offer**.

**A price is kept for 7 days**, on every page and for the reward screen alike.
During that time the tool does not ask for it again by itself, so a price the
reward screen fetched is there on the Ducats page too.

**Two different numbers.** Ducats, I want and I offer show the **cheapest**
seller. The reward screen shows the **middle** of up to 5 offers. For the same part
the reward screen can therefore show a higher number. A dash means that the tool
has not asked yet, that nobody was selling, or that the part is not traded there;
on the Ducats page also that the price is older than 7 days.

**The two buttons.** The number in brackets on each is how many prices it
would ask for. Hold the mouse over a button to read about how many seconds that
takes; the tool sends at most 2 requests a second.

- **Look up platinum prices** asks for the prices that are missing or older than
  7 days. When there are none, it is grey and says **Platinum prices are
  current**.
- **Refresh all prices** asks again although the prices still count as current,
  for when you want today's numbers. It leaves out a price that was checked less
  than 1 hour ago, so pressing it twice does not ask twice. It is grey when every
  price was checked less than 1 hour ago, when nothing on the list is traded on
  warframe.market, and while the tool pauses after a refusal (below). Hold the
  mouse over it to read which.

A part that came out after the tool last fetched warframe.market's list of items
(a new Prime, say) is counted too. The button then fetches that list first, once,
and asks for the part's price after it.

**Stop.** While the tool asks, the button you pressed reads **Stop**, the other
price buttons on the page are grey, and the line beside them counts along
(**Asking warframe.market… 3 of 12**). Press **Stop** to end it before the next
request. The prices fetched so far are kept. After a stop the buttons stay grey for
a moment, so that a double click does not start the next lookup. Closing the
window stops a lookup too.

**The line beside the buttons** says how old the prices of that list are:

| It says | Meaning |
| --- | --- |
| **Prices from warframe.market, checked 2026-10-21.** | The day the current prices were checked, or the first and last day (**2026-10-18 to 2026-10-21**). |
| **3 price(s) here are older than 7 days.** | So many are no longer current. Ducats shows a dash for them, I want and I offer show the old price with its age. |
| **No price here is newer than 7 days.** | None is current any more. |
| **3 price(s) here were stored by an older version of the tracker; a lookup asks for them again.** | See the next paragraph. |
| **warframe.market has not been asked yet.** | There is no price for anything on this list. |

**After the update from 1.5.2 or older** the Ducats page shows a dash where a price
was. Nothing is lost: the older version did not store the middle price, so the tool
wants each price once more. Press **Look up platinum prices** once under the spare
parts table, and once under the mastered sets table if that section lists a set
(without one it has no table and no button). A price is stored once for the whole
tool: a part looked up on one page is current on every page that lists it, so I
offer follows Ducats where the two show the same parts. Parts that only I want or I
offer lists keep their old price, shown with its age, until you press the button
there.

**When warframe.market refuses.** (This holds for mods and arcanes too: for
those 6 hours the tool does not ask for them by itself, and the price button on
their pages under **Trading** is grey.) The site can turn a request down, for example
because it gets too many. The tool then stops at once and does not try again. For
6 hours the reward screen shows **platinum: lookups paused** where it has no current
price, and **Refresh all prices** is grey. **Look up platinum prices** on the pages for Prime parts still works,
but another refusal starts the 6 hours again, so leave it alone for a while. Prices
you already have stay.

When it was a button's request that was refused, the line beside the buttons gives
the reason and ends with **No refresh for 6 hours.** When it was the hotkey's, the
cards say so, and on the pages the tooltip of **Refresh all prices** does. A button's
lookup that was running at that moment ends too, with **Stopped: warframe.market
refused a request in the meantime.**

If the site could not be reached at all, the line says so, and you can press the
button again.

### Mods and arcanes

The tool keeps your mods and arcanes, rank by rank, with what they sell for.
Riven mods are not part of this; riven prices have their own page, **Rivens**.
The names of mods and arcanes are shown in English, also with another game or
interface language.

**Getting them in.** This version does not read mods or arcanes from screen
recordings. There are two ways:

- **By hand.** On the page **Mods** or **Arcanes** in the group **Collection**,
  double-click a row (or select it and press Enter). Choose the rank, or **rank
  not known**, set how many copies you hold at that rank (the number is what
  you have, not what to add; each rank is entered on its own), and press
  **Save**. **All** lists what you do not hold yet as well, and the search box
  finds a name.
- **From a file** that another program wrote. It names every mod by the game's
  own internal id, so it is not made for typing. In a terminal:

```
wf upgrades import FILE --dry-run
wf upgrades import FILE
```

The first line only says what would change. The second one says it too and then
writes at once. A file that calls itself complete sets every other mod (or
arcane) you have on record to 0. The counts can be taken back on the **Import**
page, under **What past imports wrote**, with **Take this import back**; prices
that came with the file stay. The format is described in the text file
`docs/DATA-SOURCES.md` in the program folder, under "The file of holdings and
prices". Download the game data first.

**For another program.** `wf upgrades write-holdings FILE` writes your mods and
arcanes to a file of the same format, and `wf inventory --write FILE` writes
your parts, built items and relics to a file.

**What you hold.** The pages **Mods** and **Arcanes** in the group
**Collection** show a row for each, with **Have** (how many at which rank),
**Copies**, and two prices: **Rank 0** (not ranked up) and **Max rank**. Each
is what the cheapest seller who is in the game right then asked. **All**,
**Owned**, **Missing** and **Duplicates** (mods) or **Spare** (arcanes) narrow
the list.

For arcanes, **Copies** counts unranked copies. A rank is made of copies: ranks
0 to 5 take 1, 3, 6, 10, 15 and 21 of them, so one arcane at rank 5 counts
as 21. **To max rank** says how many are still needed for the highest rank, or
**done** and how many are spare. **Missing** also lists an arcane you have only
part of.

![The Mods page of the group Collection, showing what is held.](guide/mods.png)

![The Arcanes page of the group Collection, showing what is held.](guide/arcanes.png)

**What counts as spare.** Of a mod you keep 1 copy, the one with the highest
rank; every other copy is spare. Of an arcane you keep one full stack of its
highest rank, and what goes beyond it is spare, in whole cards: the tool takes
it that a ranked arcane cannot be turned back into single copies. Requiem mods, Operator mods and flawed mods are never
counted as spare.

**What a price is worth.** A price that rests on 2 offers or fewer is shown
with "only 2 offers" and counts in no sum. A dash means that no price is known:
the tool has not asked yet, nobody was selling, or it is not traded there.
Under **Max rank** a dash also stands for a thing without ranks and for Requiem
mods. A mod is traded unranked or
at its highest rank, so a copy at a rank in between is valued as unranked. For
arcanes, whole stacks are valued at the price at the highest rank and the rest
at the unranked price; without a price for the highest rank, a row with a full
stack has no value at all, and a single spare copy at 1 platinum or less has
none either. The tool does not work out whether ranking something up before you
sell it pays off: both prices are there to compare.

**Giving away and looking for.** The pages **Mods** and **Arcanes** in the group
**Trading** have a switch at the top: **I offer** and **I want**. **I offer**
lists your spare ones, with what they are worth and a total. **I want** lists
the mods you do not have at all and the arcanes below a full stack. Both lists
hold only what warframe.market trades.

- **It’s gone** in the column **Gone?** books 1 card as given away. If you have
  spare cards of different ranks, the tool asks which one. It asks before it
  writes, and **Undo** at the top of the page takes it back. To give away a
  whole stack at once, set the number on the page in the group **Collection**.
- Copies worth less than 5 platinum are only counted, in a line under the table;
  **Show them** lists them too. For arcanes the limit is on what the whole row
  is worth.
- **Copy message** copies the rows of the table as a message for other players.
  It is written in English. **Save as a text file...** writes the same message
  to a file.

![The Mods page of the group Trading with the list of spare mods.](guide/trade-mods.png)

**How old the prices are.** On these two pages a line above the table names the
day the prices were checked. A second line warns when some are older than the
time a price is kept (7 days unless you changed it), and a third
when some came with the program and the tool has not asked for them itself
yet. The button under these lines asks now for the rows shown that have no
price or an old one. While it asks, it reads **Stop**. One press asks for at
most 100 of them; another press fetches the next ones, and otherwise the tool
gets them by itself over time.

**Where the prices come from.** The program brings a set of starting prices,
each with the day it was asked for; they are taken in when the tool starts, and
a newer price of your own stays. After that, the tool keeps them current by
itself **while it is open**: one request after the other to warframe.market, 1
a minute, what you hold first, and only for prices older than 7 days (both can
be changed, see below). When every price is younger than that, it asks for no
price. A full round through
everything the market trades takes many hours of the tool running.

Settings, tab **Game data**, card **Prices of mods and arcanes**:

- **Fetch the prices of mods and arcanes by itself** switches this off.
- **Requests a minute, at most**: 1 to begin with, no more than 10.
- **Ask for a price again after**: 7 days to begin with, 3 to 21.

The line below says how many prices are current and whether the tool is asking,
waiting or paused.

![The card Prices of mods and arcanes on the Settings page.](guide/card-upgrade-prices.png)

### Reward overlay

After you press the hotkey on a reward screen, the tool draws its answer over
the game: a **frame** round the card to take (its inner edge is the edge of
the card, so the card itself stays uncovered) with **TAKE THIS** above it, and up
to 5 lines of text under **every** card (for example `platinum: 15`, `45 ducats`,
`not mastered yet`, `MISSING · COMPLETES SET`, `vaulted`), each card's lines on a
half-transparent dark box so they can be read on a light picture too. The text
colour, the one of **TAKE THIS**, marks the best value of each line across the
cards, also on a card that is not the one to take; every other line is light
grey. The best is the highest platinum price, the most ducats, `not mastered
yet` beside an `already mastered`, a `MISSING` part beside one you have, and a
`vaulted` part beside one that still drops: its relics no longer drop, so it is
the harder one to get again.
When all cards are level in a line, none of them is coloured. The lines say the
same words as on the Rewards page. The price is the first line, so you can
compare the cards at one height; it reads `platinum: waiting` until the answer comes
(the other words are under **Your first reward screen**). When nothing is worth taking, the tool
writes **NOTHING WORTH TAKING** to the left of the countdown instead and
draws no frame. When the screen could not be read, it draws nothing and the
notification says so.

**Where the lines stand.** Right under the player names (up to 4 rows when all
4 players take the same card), the same for every card and for 2, 3 and 4 cards.
Where a Steel Path mission draws its own **Steel Path Bonus** box under the
middle cards, the dark box covers it: the tool's lines matter more than that
bonus text.

**Colours.** The page **Overlays**, card **Reward overlay**, has the list
**Colours** and a preview: a made-up reward screen with the drawing on it, its
left half bright and its right half dark, which changes with every choice, so
you can set the colours without playing. The list offers **Red frame, green text** (the default), **Orange frame, blue text
(colour-blind safe)**, which stays clear of the red-green axis and is meant for
red-green colour blindness, one entry per app theme that reads well on a light
picture (**Theme Orokin**, and so on; the frame takes the theme's accent, the
text its green), and **Custom colours**. A theme or one of the first two
colours the frame, **TAKE THIS**, the best values and the tick; the other lines
stay light grey on a dark box. With **Custom colours** every part has its own
field: **Frame of the card to take**, **TAKE THIS**, **Best value of a line**,
**Other lines**, **Background of the lines** (the box, which stays half
transparent) and **Tick on your pick** (the disc; the tick in it is white, or
black on a very light disc). The first time you pick **Custom colours**, the fields
start with the colours in use; after that your own colours stay, also when you
look at another entry in between. **Back to the theme's colour** beside a field,
and **All back to the theme's colours** below, put the colours of the app's
theme back. A field takes a
colour like `#ff2a2a`; the small square next to it opens a colour dialog. A
value that is not a colour is not saved. A colour that is hard to read on a
light picture, on the background of the lines or on the cards of the Rewards
page is saved, with a warning, and so is a colour for the best value that is
close to that of the other lines. The colour for the best value of a line is
also the one on the **Rewards** page. The
choice is saved at once and applies the next time the overlay is drawn (**Show
over the last reward screen** shows it). The checkbox **Show the recommendation
over the game** switches the whole drawing off, and with it the colour fields.

The drawing goes away with the reward screen: every half second the tool looks
at the yellow word **REWARDS** (**BELOHNUNGEN** in a German game, the game's
own word in the other languages) in the
screen's header, and 2 looks in a row without it end the drawing. After 15
seconds it ends in any case. Pressing the hotkey again replaces it. In a
French, Spanish, Italian or Polish game only a part of that word lies where
the tool looks; if that is too little, the drawing stays its full 15 seconds.
That has not been tried on a real game.

**Which relic was yours.** When you equip a relic in the lobby, the game writes
its name into `EE.log`. The tool reads the last such line before the reward
screen and takes exactly that relic off your shelf, with no question when you
hold it at the refinement the log shows (Intact, Exceptional, Flawless,
Radiant). If there is no such line, the tool takes the relic the game loaded for
you at the start of the mission, which the log names with its refinement. The
tool does not see you refine a relic before a mission, so the refinement in the
log is often not on your shelf. A relic is only ever refined upwards. If just one
of your stacks can be the one it came from (the only one you hold, or the only
one below the refinement in the log), the tool takes it there without a question
and adds what it was run as ("run as Neo T11 Relic [Radiant]"). If several can,
it asks which one you refined. If you hold it only above the refinement in the
log, your shelf is out of date and nothing is taken off. If you refine the relic
in the relic choice of a running mission, between the rounds of an endless
mission, the log says that too: when you do not hold the relic at the
refinement it ended up at, the tool takes the one you refined it from off your
shelf without a question. If the log has neither
line, the tool falls back to guessing from the relics of the screen and the
leftmost card, and asks when that leaves more than one. Taking Forma takes the
relic off your shelf and counts nothing else. This was
tried only with the game language set to English. In every other language the
dialog's sentences are not known to the tool yet: the line about the relic your
game loaded answers instead, and the log on the Rewards page says so.

**Confirming your pick in the game.** While the drawing stands, the tool also
notes which card you click with the left mouse button in the game. A green tick
appears on that card; if you change your mind and click another card, the tick
moves, and the last card you clicked counts. When the drawing goes away, that
card is recorded as your pick, exactly as if you had pressed **I took this**,
and the Rewards page shows it with the same undo. If you click no card, the game
gives you the reward of your own relic, which is always the leftmost card: when
the reward screen closes, the tool records that card the same way and the line
ends in "no click seen, taken as your own card". **I took this** on another card
moves the pick there. Nothing is recorded without a click if the drawing was not
shown, did not end with the reward screen (it ran into its 15 seconds or was
replaced), the switch for reading clicks or the one for your own card is off,
the mouse could not be read, or the leftmost card was not recognised. A click
made before the drawing is there is not seen, so click after it has appeared.
If you choose in the game with the keyboard or a controller, switch **Count your
own card (the leftmost) when you click none** off: the tool sees no click then.
If you already pressed **I took this** on the page, nothing is recorded a second
time. Clicks outside the cards are ignored.
A click that arrives after the tool has noticed the reward screen is gone (the
next screen) is not a pick; the log says "click: after the screen closed".
If the same reward screen is read more than once (the hotkey pressed again, or
sent by more than one of your devices) within 20 seconds, it still counts as one
pick: the screen is recorded once, and clicking or pressing **I took this**
again only moves the pick. Forma is a pick too: nothing is added to your
inventory, but the relic you opened is taken off your shelf, with the same undo.
The switch for this is **Count the card I click as my pick**, the second on
this card (on at the start, applies at once, grey while the overlay is off). The
button **Show over the last reward screen** shows the tick when you click, but
never records anything.

Below it, **Count your own card (the leftmost) when you click none** (on at the
start, applies at once, grey while clicks are not read) is the switch for the
case without a click.

The page **Overlays**, card **Reward overlay**, has the switch **Show the
recommendation over the game** (on at the start, applies at once) and the
button **Show over the last reward screen**. The button draws the last reading
again over the game window for 5 seconds, without looking for the header, so
you can check the look and the place without playing a run. It is grey, with
the reason written under it, when no reward screen has been read yet or the
game window is not found. The overlay needs the same as the palette grid (see
below): the game as an X11 window. If it cannot be shown, the notification is
sent as before and the page shows the reason.

### Palette grid

The colour palette in the Arsenal is a table of small squares, and picking one
by counting is tedious. The page **Overlays**, card **Palette grid**, lays a
see-through grid over it: the letters A to E above the columns and the numbers
1 to 18 beside the rows, so a square has a name such as **B7** (column B, row
7).

1. Open the colour palette in the game.
2. In the tool, open **Overlays** and press **Start**. The first time, a grid
   with a yellow dashed frame appears in the middle of the screen. This is the
   aligning mode.
3. Make the grid cover the palette: drag it with the left mouse button, drag the
   yellow square at its bottom right (or hold Shift while dragging) to change
   its size. The arrow keys move it by 1 pixel, with Shift they change the
   size, and Ctrl makes the step 10 pixels.
4. Press **Enter** or double-click the grid. It is now locked: clicks go through
   it to the game, and the tool remembers where it is.

**Esc** during step 3 takes back what you changed. **Unlock** lets you align
again, **Lock** does what Enter does, **Stop** removes the grid and
**Reset position** forgets the stored place and starts the aligning again.
**Start** puts the grid back where you locked it. Under the buttons you can tick
**Cell names** to write the name into every square, and change the **Font
size** and the **Line opacity**; the grid follows at once.

The grid only draws. It reads nothing from the game and sends the game no keys
or mouse clicks, and it does not stay around when the tool is closed. It
needs the game to be an ordinary window of your desktop's X11 part (on
the tested system, Garuda with KDE Plasma on Wayland, Steam's Warframe is one).
If **Start** shows a red message instead, send it to whoever gave you
the tool, or to the place you downloaded it from, together with a report (see **How to debug**). Other desktops (GNOME,
Hyprland, Sway) and screens with a fractional scale have not been tried.

### Reward pictures

Under Settings, tab **Capture**, the card **Reward pictures** is off until you tick **Keep a
picture of every reward screen**. Then every time the hotkey reads a reward
screen, the tool saves a picture of the whole game window in the folder shown
there, one subfolder per day, named by the time, for example
`2026-10-21/14:32:19:123.jpg`. **Choose folder...** changes the folder and
**Open folder** shows it in your file manager. The Rewards page names the
picture it just saved; click the line to open the folder.

Use the pictures to look back at what was on the screen, or to check the
places the tool reads from. Each picture is about 1.3 MB at 4K, and it shows
the whole window, so the names of the people in your squad are on it. They stay
on your computer. The line under the settings tells how many pictures there
are, how much space they take and which days they cover.

**Move pictures to the trash after ... days** cleans up for you: when the
tool starts, every day folder older than that goes to the trash, where you can
still take it back. The default is 30 days; **never** keeps them all. Only
folders named like a date that hold nothing but these pictures are moved. A
folder with any other file in it stays where it is.

### When to refresh

- **Interface language:** Settings, tab Appearance, **Interface language**:
  Automatic takes the system's language if the tool has it, else English, or
  choose English, Deutsch, Français, Español, Italiano, Português, Polski or
  Türkçe. The last six were translated by machine and nobody has proofread
  them; the list says so. This guide, the patch notes and the installer exist
  in English and German only. It decides the language of the tool's own window,
  overlay and messages, not the names of things in the game. It is read when the
  tool starts; after a change the card offers **Restart now**.
- **Game language:** Settings, tab Appearance, **Game language**: Automatic
  takes what the game's log says, or choose one of the eight languages. It decides how
  the reward screen and your inventory recordings are read, and with another
  language than English every page names parts, items and
  relics the way the game does. The search boxes find them by either name, and
  a name can be typed either way. Buttons and headings follow **Interface
  language** instead. The trading message, the files made from the trading
  lists and Riven weapon names stay in English. It applies to the next reading
  and to a page when you open it again; the names of that language come with the next game data update (**Update now**),
  and reading them needs the package of that language: `tesseract-data-deu`,
  `-fra`, `-spa`, `-ita`, `-por`, `-pol` or `-tur`. The installer installs the
  English and the German one; another one you install yourself, for example
  with `sudo pacman -S tesseract-data-fra` in a terminal. The archive for
  systems without pacman brings all of them. After updating the
  tool, update the game data once before the first import in that language: it also
  stores the names of the things the tool does not track. While the package
  or those names are missing, **Start scan** says so and reads nothing. `wf scan` on
  the command line reads in the same language and says which. German has been
  measured on two recordings of a German game's **Sell** view, not on its
  inventory tabs and not yet by someone playing with the tool beside one.
  French, Spanish, Italian, Portuguese, Polish and Turkish carry the note "not
  tried on a real game" in the list: they were measured on pictures of public
  videos, and their inventory import reads clearly worse than the reward
  screen. In an
  import in another language than English a built weapon or Warframe whose rank was not read, and that
  has a blueprint, is asked about, because it may be that blueprint.
- **Game data:** once the first download is done, the tool updates it by itself
  at most once a day, so a Warframe update or a relic rotation arrives without
  you. The box **Update the reference data by itself, once a day** under
  Settings, tab Game data, turns that off; the lines under it say when the next
  check comes, what the last run did and, after a failed run, what failed and
  when the tool tries again (after a failure it waits a day). The first
  download stays the button on the Setup page, and **Update now** and **Force
  re-download** under Settings, tab Game data, work at any time. The line
  there turns amber when the data is older than 14 days; with the box on that
  only happens when the daily update keeps failing.
  Updating also refreshes which relics are vaulted.
- **The tool itself:** once a day the tool asks GitHub, where it is published,
  whether a newer release exists. The box **Look for a new version of the tool
  by itself, once a day** under Settings, tab Game data, group **Program
  updates**, turns that off. The button **Check for updates** next to it asks
  at once, with the box on or off, and answers on the page: that you are up to
  date, that a version is available, or why it could not check (no connection,
  or no release published yet). A failed check is not repeated before the next
  day. Nothing is downloaded or installed.
- **Inventory:** when your holdings changed outside the tool. The tool counts
  what you confirm with **I took this**, but not what you build, sell or trade
  in the game. Record the inventory again from time to time. A new import
  replaces the old numbers of the rows you tick. For small fixes use
  **Collection**, tab **Add and correct**. Mods and arcanes are not part of
  an inventory import: they change when you correct them, read a new file or
  book one as gone (see **Mods and arcanes**).

### Start over

On the Settings page, the tab **Reset** has two buttons. Each
asks once more before it deletes anything; **Cancel** is the default there.

- **Delete my inventory...** deletes your parts, items, relics, mods, arcanes
  and mastery,
  the import history and the dismissed readings. Your settings, the game
  data, prices and the riven history stay. Use it to record your inventory
  from scratch. First a backup goes to the trash, then the deletion, then
  the tool starts again. To get the inventory back, open **Trash** in
  Dolphin, drag the file `inventory-before-delete-….json` into your home
  folder, then use **Restore from a backup...** on the Collection page, tab
  **Add and correct**, and choose that file. That brings back the parts,
  items, mastery, relics, mods, arcanes and dismissed readings, not the import
  history.
- **Delete everything...** deletes all of that and also your settings
  (hotkey, reward regions, theme), the downloaded game data, the saved
  profile, the log files, the reports, the prices, the pages **Open in browser** wrote, and
  the riven history. The riven history cannot be downloaded again: the
  source only offers the current week. The files go to the trash. Your own
  recordings and screenshots stay, and so does the program. The tool then
  starts again and opens the Setup page, as on its first start.

## How to update

When a newer release exists, the tool says so: a bar across the top of the
window reads **Version … is available (you have …)**, with a link **Release
page**. The bar stays until you have installed that version or a later one.
Nothing is downloaded for you; open the release page, download the archive
from there and follow the steps below. The tool looks for a new release by
itself once a day, and the button **Check for updates** (Settings, tab Game
data) looks at once; both are described under **When to refresh**.

When whoever gave you the tool, or the place you downloaded it from, offers a new archive, its file
`PATCHNOTES.pdf` lists what changed. To install it:

1. Save the new archive in your `Downloads` folder. Leave the installed
   tool where it is. Only if `Downloads` already holds a folder called
   `warframe-tracker` (left over from unpacking), move that one to the
   trash, so the new one can be unpacked.
2. Compare the archive with the release page, as under **Install**, step 1
   (**Check the download**). Then right-click the archive, choose **Extract**,
   then **Extract here**.
3. Open the new `warframe-tracker` folder, right-click an empty spot and
   choose **Open Terminal Here**. Type `./install.sh` and press Enter.
4. The installer finds the installed version and asks up to three
   questions, each ending in `[Y/n]`, where Enter means yes: **It is running.
   Close it now?** (only while it runs), **Move it to the trash and put this
   version in its place?**, and **Start Warframe Tracker now?**. Press Enter
   at each. If a package or the `input` group is missing, the questions of
   the first install come too (see **Install**). The new version then sits
   where the old one was, and the copy in `Downloads` is gone. Your data and
   settings stay where they are.
5. If the game was updated, press **Update game data** on the Setup page,
   or leave it to the tool, which updates the data by itself once a day.

**Which version do I have?** The last line of the **Settings** page shows
`Version` and a number such as `1.2`, followed by a short code and a date.
In a terminal, `wf doctor` prints the same in its first line. For an archive,
the first line of its `PATCHNOTES.pdf` names the number, the code and the
date.

**What's new.** After an update, the tool opens a small window, **What's new**,
once: the changes since your version, marked `new`. Press **OK** to close it.
A fresh install shows nothing. To read it again, press **What's new** at the
end of the **Settings** page.

## How to debug

When something does not work, go through these in order.

1. **Look at the Setup page.** It shows what is missing. A card that says
   **To do** tells you what to do.
2. **Make a report.** Open Settings, tab **Rewards**, and press **Create
   report**. It writes one text file and shows its name; **Open reports
   folder** shows the file in your file manager. If the tool does not start,
   open a terminal (it can be any folder) and type:

        wf report

    It prints where the file is. The last 5 reports are kept.

3. **Send that file** to whoever gave you the tool, or to the place you
   downloaded it from. Nothing is sent by the tool itself. You can open the
   file and read it first: it is plain text.

    It holds: the result of `wf doctor` (below), what your computer and
    screens are, the settings you changed, facts about the game window and
    the game's log `EE.log` (never its text), how many rows the database has
    (not what you own), the last requests to servers, errors, the last lines
    of the tool's own log and traces of crashes. It also names your input
    devices. Blacked out are your home folder (written as `~`), your login
    name, your account id, your player name, mail addresses and IP addresses.

4. **Also tell them** what you did, what you expected, and what happened
   instead, and roughly when. A screenshot of the tool's window helps.

**To look for yourself**, type `wf doctor` in a terminal. It checks the
packages, the input group, the hotkey, the game log, the data and the game
window. It changes nothing and sends nothing. Each check line starts with `OK`,
`INFO`, `WARN` or `FAIL`. `INFO` lines are notes. Before the first start,
`WARN` lines about the hotkey, the game data, the game log and the game window
are normal: the Setup page deals with them. Fix the other `WARN` and the `FAIL`
lines first.

**The tool's own log** is one text file per week, such as `2026-W43.log`; the
last 4 are kept. Settings, tab **Rewards**, **Open folder** shows them. It
holds each start and end, the readings, the hotkey with the name of the device
it came from, clicks in the game (without where on the screen), what was
recorded, requests to servers, inventory imports and errors. The report already
contains its last lines.

If `wf` is "command not found", type `~/.local/bin/wf report` (or `~/.local/bin/wf doctor`). The command
works after your next login.

### Common cases

- **`./install.sh` says `pacman not found`.** Your Linux is not Arch-based.
  Use the portable download instead (see **Systems without pacman**).
- **The package step fails with "404" or "failed retrieving file".** Your
  system needs an update first. On Garuda type `garuda-update` in a terminal
  and press Enter (on other Arch-based systems: `sudo pacman -Syu`). Then run
  `./install.sh` again.
- **The hotkey does nothing.**
    - Setup card 2 must say **Done**. If it says to log in again, do that.
    - Setup card 3 must show your key. Press **Test the key** and press the
      key. If it says **Received**, the key arrives.
    - The key only works while the Warframe window has the keyboard.
    - The tool must be running. The key is read inside it.
    - Settings, tab **Rewards**, has **Trigger test capture**. It does the
      same as the hotkey. If it works and the key does not, the problem is the
      key.
- **The tool starts but shows nothing useful.** Open Setup. The first card
  usually says why: the game data is not downloaded.
- **The game data download fails.** Check your internet connection and press
  the button again. The card shows the error.
- **The game is not found (card 5).** The game must run in a windowed mode.
  Under Settings, tab Capture, **Detect...** lists the open windows. The setting
  **Game window name** holds the word `warframe`. It counts as a part of the
  window's class or as its whole title. If yours differs, pick the window in
  the **Detect...** list.
- **Names come out wrong on a reward screen.** Check that the game is set
  to the language under **Game language**, in a windowed mode, and that the
  interface scale in the game is the default. Then calibrate (see **Your first
  reward screen**). On a screen that is not a reward screen, wrong names are
  normal.
- **A relic you opened is not recognised.** The data is older than the relic.
  Press **Update game data** (the daily update would bring it within a day).
- **I only have one monitor and I see nothing.** The tool's window is behind
  the game. See **One monitor or two**.
- **The Import page finds nothing.** Take pictures of the inventory tabs,
  not a menu or a loading screen, with the names readable.
- **Something is wrong in my records.** Use **Collection**, tab **Add and
  correct**, or take the last import back (Import page, **What past imports
  wrote**, **Take this import back**).

**Do not change the settings file or the database by hand.** Use the
program's own pages. A wrong edit by hand is the quickest way to a problem
that is hard to find.

## Where your data lives

The program folder holds no personal data, so deleting it loses nothing of
yours. To remove the tool, see **Remove the tool**.

| What | Where |
| --- | --- |
| Your settings that differ from the defaults | `~/.config/warframe-tracker/config.toml` |
| Window size and position, the place of the palette grid, the newest version whose What's new you have seen | `~/.config/warframe-tracker/warframe-tracker.conf` |
| The database: items, your inventory with mods and arcanes, import history, prices | `~/.local/share/warframe-tracker/warframe.sqlite` |
| Downloaded game data | `~/.local/share/warframe-tracker/` |
| The page that **Open in browser** writes on the Trading pages (`i-want.html`, `i-offer.html`) | `~/.local/share/warframe-tracker/trading/` |
| The log, one file per week (`2026-W43.log`), the last 4 are kept; also the trace of a crash | `~/.local/share/warframe-tracker/logs/` |
| Reports from **Create report** or `wf report`, the last 5 are kept | `~/.local/share/warframe-tracker/reports/` |
| Small images the colour theme draws | `~/.cache/warframe-tracker/glyphs/` |
| Reward pictures, only if you turned them on | the folder under Settings, tab Capture, **Reward pictures** (by default `~/Pictures/warframe-rewards`) |

`~` stands for your home folder. The folders whose names start with a dot
(`.config`, `.local`, `.cache`) are **hidden**: Dolphin does not show them
until you press Ctrl+H (or choose **Show Hidden Files** in its menu). Press
Ctrl+H again to hide them.

To back up your records, copy
`warframe.sqlite` and `config.toml`, or use **Save a backup...** on the
Collection page, tab **Add and correct**. The downloaded game data can always
be fetched again. Your inventory and import history cannot.

## What the tool sends over the network

**It never reads the game's memory and never presses a key
in the game.** It reads a picture of the game window and the game's own log
file, plus the hotkey and, while the reward overlay is up, left clicks in the
game window. The result appears in the tool's own window. The one thing
the tool draws over the game are the two pictures of the **Overlays** page, the
recommendation over the reward screen and the palette grid: see-through
pictures that let every click through. To end the reward drawing with the
reward screen, the tool looks at one small strip of the game window, the
header, twice a second while the drawing stands; that is a picture read like
the one the hotkey takes, and it stays in memory. Neither drawing sends the
game anything.

**The input group** lets the tool read key events from your keyboard, which is
how it hears the hotkey while the game has the keyboard. The tool looks for
its one key, does not record keystrokes and does not stop the key from
reaching the game. The group also lets the tool see mouse clicks. It opens
your mouse only while the reward drawing stands and the switch **Count the card
I click as my pick** is on, and closes it again when the drawing goes. Of what
it reads it keeps only left clicks made while the game window has the focus,
and for those it asks for the pointer's position to find out which card you
clicked; everything else is dropped. Nothing is stored except the card you
chose, and the click reaches the game unchanged. The log (Settings, tab
Rewards, Log) says
in a few words which card was counted or that a click was ignored (outside the
cards, game not focused), never where the pointer was. With the switch off the tool
reads no mouse events at all.

**Requests happen only in these cases:**

| When | To | For |
| --- | --- | --- |
| Setup **Download game data**, Settings **Update now**; once the data is there, also by itself at most once a day | `origin.warframe.com`, `content.warframe.com` (Digital Extremes' public data) and the drop-table page on `warframe-web-assets.nyc3.cdn.digitaloceanspaces.com` | item, recipe and relic data, and what is vaulted |
| Opening Fissures, **Refresh the board**, and by itself while that page is open | `api.warframestat.us`; if that fails or is behind the game, the game's world state at `api.warframe.com/cdn/worldState.php` and node names from `raw.githubusercontent.com` | the open fissures |
| Opening Rivens, once per program run | `www-static.warframe.com` | weekly riven trade data |
| The hotkey on a reward screen (or **Trigger test capture**), unless you cleared **Look up platinum prices for the reward screen** | `api.warframe.market` | platinum prices of the rewards shown (at most 4), unless a price from the last 7 days is stored; how often each of them was sold in the last 30 days, unless that was asked in the last 7 days; also the market's list of items, if a reward is missing from it and the list is more than a day old |
| Ducats, I want, I offer: **Look up platinum prices** | `api.warframe.market` | platinum prices that are missing or older than 7 days; first the market's list of items, by the same rule |
| Ducats, I want, I offer: **Refresh all prices** | `api.warframe.market` | the same, also for prices still current, except those checked less than 1 hour ago |
| By itself while the tool is open, unless you cleared **Fetch the prices of mods and arcanes by itself** | `api.warframe.market` | the price of one mod or arcane per request, at most 1 a minute (up to 10 if you set it so), only where it is missing or older than 7 days; also the market's list of items, when none is stored or something you hold is missing from a list more than a day old |
| Mods and Arcanes in the group **Trading**: the price button | `api.warframe.market` | prices of the rows shown that are missing or older than 7 days, or the market's list of items when it is not there yet |
| Import, card **Item pictures**: by itself after an applied import and at most once a day, or the circular-arrow button | `content.warframe.com` | item icons |
| Settings, group **Program updates**: by itself at most once a day, or the button **Check for updates** | `api.github.com` (the public repository's latest release) | the number of the newest release and its web page |
| Import, card **Mastery from your Warframe profile**, only with an account id entered: by itself at most once a day, or the circular-arrow button | `api.warframe.com/cdn/getProfileViewingData.php` | which items you have ever levelled |

The tool sends no account data anywhere except your account id, and only to
Warframe's own profile address in the last row, when you have entered one.
The request to GitHub carries no data about you; switch the daily check off with
the box under **Program updates** and the tool asks GitHub only when you press the button. `docs/DATA-SOURCES.md` describes
each source and its terms.

## Remove the tool

In a terminal in the program folder:

```
./install.sh --uninstall
```

This removes the menu entry and the `wf` and `wf-gui` commands. It says what
it leaves: the folders of your settings and your data, the packages and your
place in the `input` group, with a command for the packages and the group in
case you want them gone too. All of that is optional. Leave the packages if
you are not sure; other programs may use them. Then move the program folder
to the trash. To remove your records too, move these three folders to the
trash: `~/.config/warframe-tracker`, `~/.local/share/warframe-tracker` and
`~/.cache/warframe-tracker`. They are hidden; **Where your data lives** says
how to see them. The riven history in them cannot be downloaded again. If you
turned on **Reward pictures**, their folder stays as well (by default
`~/Pictures/warframe-rewards`, not hidden); move it to the trash if you want
them gone.

## Licence and notice

GNU General Public License, version 3 or any later version (GPL-3.0-or-later),
see [LICENSE](../LICENSE).

The code, the tests and this guide were written by Claude (Anthropic), working
from the author's requirements, bug reports and decisions.

The reference data comes from Digital Extremes' public export files and drop
tables, and from warframe.market. [docs/DATA-SOURCES.md](DATA-SOURCES.md)
documents each with its terms. Details for installing and configuring are in
[docs/SETUP.md](SETUP.md).

Not affiliated with Digital Extremes. The pictures in this guide show game content by Digital Extremes, used under the Warframe Content Policy (<https://www.warframe.com/contentpolicy>): non-commercial and without logos. Warframe and all related content are
trademarks of Digital Extremes Ltd. This tool reads the public export files,
the game's own log file and the screen, plus the hotkey and, while the reward
overlay is up, left clicks in the game window. It never reads the game's memory and
never sends input to it.
