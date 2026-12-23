# Security

Please report vulnerabilities privately, not in a public issue: use **Report a vulnerability** on the Security tab of <https://github.com/BriskWatchdogz1/WarframeTracker> (GitHub Private Vulnerability Reporting).

A useful report says which version you run (the version line at the bottom of the Settings window, or the first line of `wf doctor`), what you did, what you expected, what happened instead, and how an attacker would use it.

The tool runs on your own machine and holds no credentials: there is no login and no token. It reads the game's screen and its log file, keeps its data under your user directory, and talks only to the public data sources named in [docs/DATA-SOURCES.md](docs/DATA-SOURCES.md).
