# Security

Please report vulnerabilities privately, not in a public issue: use **Report a vulnerability** on the Security tab of <https://github.com/BriskWatchdogz1/WarframeTracker> (GitHub Private Vulnerability Reporting).

A useful report says which version you run (the version line at the bottom of the Settings window, or the first line of `wf doctor`), what you did, what you expected, what happened instead, and how an attacker would use it.

The tool runs on your own machine and holds no credentials: there is no login and no token. It reads the game's screen and its log file, keeps its data under your user directory (reward pictures, when you switch them on, go to the folder you choose), and talks only to the public data sources named in [docs/DATA-SOURCES.md](docs/DATA-SOURCES.md).

For help with a fault, **Create report** (Settings, tab Rewards) or `wf report` writes one text file under the data folder; the tool never sends it. It contains the output of `wf doctor`, the system, desktop, screens and input device names, the settings that differ from the defaults, the game window's class and size, the size, age and game language of `EE.log` (never its text), row counts of the database (not your inventory), the last requests to servers, and the tracker's own log lines, errors and crash traces. Blacked out: home folder, login name, account id, player name, mail and IP addresses. Blacking out works by known values and patterns, so read the file before you post it in public.

For the hotkey the installer offers to add you to the `input` group. That is a wide permission: every program you run can then read all keystrokes, not only this tool. The tool works without it, with the button on the Rewards page in place of the key.
