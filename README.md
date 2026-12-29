# Warframe Tracker

A Linux desktop companion for Warframe. When a Void Fissure run ends, press one
key: the tool reads the reward screen and tells you which reward to take,
ranked against what you already own. The answer shows in its own window and,
drawn over the reward screen, in the game.

> **Fan project.** Not affiliated with or endorsed by Digital Extremes.
> Warframe and all related content are trademarks of Digital Extremes Ltd.
> The pictures in this repository show game content; they are used under the
> [Warframe Content Policy](https://www.warframe.com/contentpolicy): no
> commercial use, nothing to pay, no Warframe or Digital Extremes logos. The
> GPL covers the code only.

![The reward screen of a Void Fissure run in the game, with four rewards to choose from. The player names are blacked out.](docs/guide/reward-screen.png)

The reward screen in the game, player names blacked out. One key press later
the tool has read it:

![The Rewards page after the hotkey was pressed on that screen: a green banner names the best reward and one card per reward gives the reasons.](docs/guide/rewards-result.png)

The interface, the guide and the installer also come in German. Since 1.7.1 the
interface also comes in French, Spanish, Italian, Portuguese, Polish and
Turkish; these six were translated by machine and nobody has proofread them.
The interface follows the system's language, and **Settings → Appearance →
Interface language** chooses one; the installer follows the system's language.

## What it does

- **Rewards**: which reward to take, with the platinum price sellers ask for
  each on warframe.market (it can count in the pick), and between runs the relics worth opening and the
  sets closest to finished.
- **Fissures**: the open Void Fissures with the time left, and which of your
  relics suits each one, sorted by the chance of a part you still need.
- **Plan**: what to do next, sorted so that the top of the list finishes a set.
- **Collection**: what you hold, what you built, what you mastered, where each
  piece drops. Hand corrections and backups.
- **Ducats**: what you can hand in at the ducat kiosk without costing a set a
  piece; platinum prices from warframe.market on request.
- **I want / I offer**: a trading-chat message (also CSV or HTML) with the
  Prime sets you are missing parts of, and the Prime parts no set of yours
  needs.
- **Mods and arcanes**: what you hold of each, rank by rank, entered by hand
  or read from a file, with the platinum price unranked and at maximum rank;
  lists of what you can give away and what you are missing. The tool fetches
  these prices by itself while it is open, slowly, with a switch in the
  settings.
- **Rivens**: what rivens for a weapon sell for, from Digital Extremes' weekly
  trade numbers.
- **Import**: reads your inventory from a screen recording or screenshots that
  you make yourself.
- **Overlays**: the recommendation drawn over the reward screen, and a grid
  over the game's colour palette.

## What it never does

It never reads the game's memory and never sends input to the game. It reads
the game's window (a screenshot when you press the key, and the header strip
while the reward overlay is up), the game's own log file `EE.log`, and the
recordings you choose to import. It also sees the hotkey and, while the reward
overlay is up, left clicks in the game window. The overlays only draw;
clicks go through them. What it fetches from the network, and how often, is
listed in [docs/GUIDE.md](docs/GUIDE.md#what-the-tool-sends-over-the-network)
and [docs/DATA-SOURCES.md](docs/DATA-SOURCES.md).

## When something goes wrong

**Create report** in the settings, or `wf report` in a terminal, writes one
text file to pass on, with names, account id and addresses blacked out. Nothing
is sent by itself. See **How to debug** in [docs/GUIDE.md](docs/GUIDE.md#how-to-debug).

## Requirements

- An Arch-based Linux (it installs its packages with `pacman`). Tested on
  Garuda Linux with KDE Plasma 6.7 on Wayland; the game runs through XWayland.
  Plain Arch and EndeavourOS use the same packages and have not been tried.
- Warframe from Steam (Proton), a windowed or borderless 16:9 window. Tried
  in play with the game and the interface in English. A game set to German is
  read since 1.7; that was measured on pictures and recordings of a German
  game and has not been tried in play yet. Since 1.7.1 a game set to French,
  Spanish, Italian, Portuguese, Polish or Turkish is read too; that was
  measured on pictures of public videos only, where the reward screen read
  well and the inventory clearly worse. Other game languages are not read.
- The packages in [packaging/arch-packages.txt](packaging/arch-packages.txt)
  and Python 3.11 or newer; the installer offers to install what is missing.

## Install

From a release: download `warframe-tracker.tar.gz` from the
[Releases](https://github.com/BriskWatchdogz1/WarframeTracker/releases) page,
unpack it and follow `GUIDE.pdf` inside (made from
[docs/GUIDE.md](docs/GUIDE.md)). It is written for people new to Linux and goes
from the archive to the first reward screen.

**Check the download** before you run anything from it. The release page shows
the SHA-256 of the archive. In the folder you saved it to, run

```bash
sha256sum warframe-tracker.tar.gz
```

and compare: the two rows of letters and digits must be the same.

From a clone:

```bash
git clone https://github.com/BriskWatchdogz1/WarframeTracker.git warframe-tracker
cd warframe-tracker
./install.sh
```

The installer installs missing packages (the only step that uses `sudo`),
offers to add you to the `input` group for the hotkey (every program you run can
then read all keystrokes), writes a desktop entry
and links `wf` and `wf-gui` into `~/.local/bin`. On the first start the Setup
page walks through the rest. To update a clone, `git pull`; to remove the tool,
`./install.sh --uninstall`. Configuration and file locations are in
[docs/SETUP.md](docs/SETUP.md).

## Documentation

- [docs/GUIDE.md](docs/GUIDE.md): the user guide, page by page.
- [docs/SETUP.md](docs/SETUP.md): requirements, configuration, building a
  release.
- [docs/DATA-SOURCES.md](docs/DATA-SOURCES.md): where the data comes from and
  on which terms.
- [docs/UI-LAYOUT.md](docs/UI-LAYOUT.md): how the inventory grid is measured.
- [PATCHNOTES.md](PATCHNOTES.md): what changed in each release.
- [CONTRIBUTING.md](CONTRIBUTING.md): tests and the rules a change has to keep.

## Credits

**This is AI-written code, and that is not hidden here.** The application, the
overlays, the installer, the tests and this documentation were written by
Claude (Anthropic), working from my requirements, my bug reports and my
judgement about what the tool should do: I specified, tested and decided;
Claude wrote. Every design decision, every measurement quoted in the docs and
every fix went through that loop. If that is a dealbreaker for you, you know it
before you clone rather than after.

## Licence

Copyright (C) 2026 BriskWatchdogz1.

The code is free software under the GNU General Public License, version 3 or
(at your option) any later version (GPL-3.0-or-later), see [LICENSE](LICENSE).
It comes without any warranty. Game content in pictures and data belongs to
Digital Extremes (see the notice at the top).
