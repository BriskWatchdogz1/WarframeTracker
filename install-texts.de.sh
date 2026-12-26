# The German texts of install.sh, which reads this file; it is not run by itself.
# DE_TEXTS: the English printf format of a message -> the German one, with the
# same placeholders in the same order. DE_DESKTOP: the German lines of the menu
# entry, by the group of packaging/warframe-tracker.desktop.in they belong to.
# shellcheck shell=bash disable=SC2034

#: A yes and a no at a question, when the installer speaks German.
DE_YES_ANSWER='^([Jj]([Aa])?|[Yy]([Ee][Ss])?)$'
DE_NO_ANSWER='^([Nn]([Ee][Ii][Nn]|[Oo])?)$'

# -- the frame ---------------------------------------------------------------
DE_TEXTS+=(
    ['Press Enter to close this window. ']='Drücke die Eingabetaste, um dieses Fenster zu schließen. '
    ['WARNING: %s']='WARNUNG: %s'

    # -- removing --------------------------------------------------------------
    ['Removed desktop entry: %s']='Menüeintrag entfernt: %s'
    ['No desktop entry to remove.']='Kein Menüeintrag zu entfernen.'
    ['Removed link: %s']='Verknüpfung entfernt: %s'
    ['Left alone (not a link of this program): %s']='Nicht angerührt (keine Verknüpfung dieses Programms): %s'
    ['Kept: the program folder, your config, your data and the input group.']='Behalten: der Programmordner, deine Einstellungen, deine Daten und die Gruppe input.'
    ['Kept: your config, your data, the system packages and the input group.']='Behalten: deine Einstellungen, deine Daten, die Systempakete und die Gruppe input.'
    ['To remove them too (all optional):']='Um auch diese zu entfernen (alles freiwillig):'
    ['  the program, with its bundled Python and tesseract: %s']='  das Programm mit seinem mitgebrachten Python und tesseract: %s'
    ['  config: %s']='  Einstellungen: %s'
    ['  data:   %s']='  Daten:         %s'
    ['  the input group: %s']='  die Gruppe input: %s'
    ['  packages, only if you installed them for this tool (pacman refuses to']='  Pakete, nur wenn du sie für dieses Programm installiert hast (pacman weigert'
    ['  remove one that another program still needs):']='  sich, eines zu entfernen, das ein anderes Programm noch braucht):'

    # -- packages and the portable download ------------------------------------
    ['pacman not found. Install these packages with your package manager, then run this again:']='pacman nicht gefunden. Installiere diese Pakete mit deiner Paketverwaltung und starte das hier dann erneut:'
    ['Packages: all %s installed.']='Pakete: alle %s sind installiert.'
    ['Packages: installing %s (needs sudo)']='Pakete: installiere %s (braucht sudo)'
    ["The packages were not installed (see pacman's message above)."]='Die Pakete wurden nicht installiert (siehe die Meldung von pacman oben).'
    ['  If it could not download a file (404, "failed retrieving file"), update']='  Konnte eine Datei nicht heruntergeladen werden (404, "failed retrieving file"),'
    ['  the system first (on Garuda: garuda-update; otherwise: sudo pacman -Syu),']='  aktualisiere zuerst das System (unter Garuda: garuda-update; sonst: sudo pacman -Syu)'
    ['  then run ./install.sh again.']='  und starte dann ./install.sh erneut.'
    ['The bundled Python does not run on this system.']='Das mitgebrachte Python läuft auf diesem System nicht.'
    ['  This download needs a 64-bit Intel or AMD processor (x86_64) and']='  Dieser Download braucht einen 64-Bit-Prozessor von Intel oder AMD (x86_64) und'
    ['  glibc 2.34 or newer. Unpack the archive again if both are true.']='  glibc 2.34 oder neuer. Trifft beides zu, entpacke das Archiv erneut.'
    ['Packages: none to install, this download brings its own.']='Pakete: nichts zu installieren, dieser Download bringt seine eigenen mit.'
    ["The check of the program's parts did not run; 'wf doctor' tells more."]="Die Prüfung der Programmteile ist nicht gelaufen; 'wf doctor' sagt mehr."

    # -- the input group -------------------------------------------------------
    ['You were not added to the input group. To do it yourself: %s']='Du wurdest nicht in die Gruppe input aufgenommen. Selbst geht es so: %s'
    ['Done. Log out and back in for it to take effect.']='Erledigt. Melde dich ab und wieder an, damit es gilt.'
    ['Group input: member and active.']='Gruppe input: Mitglied und aktiv.'
    ['Group input: you are a member, but this session started before that.']='Gruppe input: Du bist Mitglied, aber diese Anmeldung ist älter.'
    ['  Log out and back in once; the hotkey cannot read the keyboard before.']='  Melde dich einmal ab und wieder an; vorher kann der Hotkey die Tastatur nicht lesen.'
    ["Group input: this system has no 'input' group; the hotkey will not work."]="Gruppe input: Dieses System hat keine Gruppe 'input'; der Hotkey wird nicht funktionieren."
    ['  The manual trigger button in the app still does.']='  Der Knopf zum Auslösen von Hand im Programm funktioniert trotzdem.'
    ['Group input: the hotkey works by reading keyboard events directly, which']='Gruppe input: Der Hotkey liest die Tastaturereignisse direkt, und das'
    ["  Linux only allows members of the 'input' group. Membership means programs"]="  erlaubt Linux nur Mitgliedern der Gruppe 'input'. Mitgliedschaft heißt: Programme,"
    ['  you run can read input devices, keystrokes included.']='  die du startest, können Eingabegeräte lesen, auch Tastendrücke.'
    ['Adding %s to the input group (--add-input-group): %s']='Nehme %s in die Gruppe input auf (--add-input-group): %s'
    ['Add %s to the input group now? [y/N] ']='%s jetzt in die Gruppe input aufnehmen? [j/N] '
    ['Skipped. Later: %s']='Übersprungen. Später: %s'
    ['Not asking (no terminal). To do it yourself: %s']='Keine Rückfrage (kein Terminal). Selbst geht es so: %s'

    # -- menu entry, starters, links --------------------------------------------
    ['bin/wf-gui not found or not executable in %s']='bin/wf-gui fehlt oder ist nicht ausführbar in %s'
    ['Desktop entry: up to date.']='Menüeintrag: aktuell.'
    ['Desktop entry: written to %s']='Menüeintrag: geschrieben nach %s'
    ['Starter %s: up to date.']='Startdatei %s: aktuell.'
    ['Starter %s: %s']='Startdatei %s: %s'
    ['Starter %s: %s exists and is not a link of this program. Left alone.']='Startdatei %s: %s gibt es schon und gehört nicht zu diesem Programm. Nicht angerührt.'
    ['Link %s: up to date.']='Verknüpfung %s: aktuell.'
    ['Link %s: %s -> %s']='Verknüpfung %s: %s -> %s'
    ['Link %s: %s exists and is not a link of this program. Left alone.']='Verknüpfung %s: %s gibt es schon und gehört nicht zu diesem Programm. Nicht angerührt.'
    ["Note: %s is not in your PATH, so 'wf' and 'wf-gui' will not be found by"]="Hinweis: %s steht nicht in deinem PATH, deshalb werden 'wf' und 'wf-gui' nicht"
    ['  name until it is (log in again; most distributions add it when it exists).']='  am Namen gefunden (melde dich neu an; die meisten Systeme nehmen den Ordner dann auf).'

    # -- an update ---------------------------------------------------------------
    ['Older version found: %s']='Ältere Version gefunden: %s'
    ['  Left in place. Move that folder to the trash when you no longer need it.']='  Bleibt, wo er ist. Verschiebe den Ordner in den Papierkorb, wenn du ihn nicht mehr brauchst.'
    ['It is running. Close it now? [Y/n] ']='Das Programm läuft. Jetzt schließen? [J/n] '
    ['  Left running, and its folder left in place. This version runs from %s.']='  Läuft weiter, und sein Ordner bleibt. Diese Version läuft aus %s.'
    ['It did not close. Its folder is left in place; this version runs from %s.']='Das Programm ließ sich nicht schließen. Sein Ordner bleibt; diese Version läuft aus %s.'
    ['  Closed.']='  Geschlossen.'
    ['Your data and settings are not in that folder.']='Deine Daten und Einstellungen liegen nicht in diesem Ordner.'
    ['Move it to the trash and put this version in its place? [Y/n] ']='In den Papierkorb verschieben und diese Version an seine Stelle setzen? [J/n] '
    ['  Left in place. This version runs from %s.']='  Bleibt, wo er ist. Diese Version läuft aus %s.'
    ['Could not move %s to the trash. This version runs from %s.']='%s ließ sich nicht in den Papierkorb verschieben. Diese Version läuft aus %s.'
    ['  Old folder moved to the trash.']='  Alten Ordner in den Papierkorb verschoben.'
    ['Could not move this folder to %s. This version runs from %s.']='Dieser Ordner ließ sich nicht nach %s verschieben. Diese Version läuft aus %s.'
    ['  This version is now in %s.']='  Diese Version liegt jetzt in %s.'

    # -- usage and the ending ----------------------------------------------------
    ['usage: ./install.sh [--uninstall | --add-input-group]']='Aufruf: ./install.sh [--uninstall | --add-input-group]'
    ['  --add-input-group  add you to the input group without asking']='  --add-input-group  nimmt dich ohne Rückfrage in die Gruppe input auf'
    ['usage: ./install.sh [--uninstall]']='Aufruf: ./install.sh [--uninstall]'
    ['Installed.']='Installiert.'
    ['Start Warframe Tracker now? [Y/n] ']='Warframe Tracker jetzt starten? [J/n] '
    ['Started.']='Gestartet.'
    ['To start it later: on KDE press Alt+Space, type warframe tracker and press Enter.']='Später starten: Drücke unter KDE Alt+Leertaste, tippe warframe tracker und drücke die Eingabetaste.'
    ['  On other desktops open the application launcher and look under "Games".']='  Auf anderen Oberflächen öffnest du das Anwendungsmenü und suchst unter „Spiele“.'
    ['The hotkey works only after you log out of the desktop and log in again.']='Der Hotkey funktioniert erst, nachdem du dich vom Desktop ab- und wieder angemeldet hast.'
    ['The Setup page of the program shows whether it is active yet.']='Die Seite Einrichtung des Programms zeigt, ob er schon gilt.'
    ['GUIDE.pdf']='GUIDE.de.pdf'
    ['PATCHNOTES.pdf']='PATCHNOTES.de.pdf'
    ['The illustrated guide is the file %s in %s.']='Die bebilderte Anleitung ist die Datei %s in %s.'
    ['What changed in this version is in %s.']='Was sich in dieser Version geändert hat, steht in %s.'
    ["If something does not work, run 'wf doctor' in a terminal to see what is"]="Wenn etwas nicht geht, starte 'wf doctor' in einem Terminal, um zu sehen, was"
    ["missing. 'wf report' writes one file to send to whoever gave you the tool,"]="fehlt. 'wf report' schreibt eine Datei, die du an die Person schickst, von der du"
    ['or to the place you downloaded it from.']='das Programm hast, oder an die Stelle, von der du es geladen hast.'
)

DE_DESKTOP+=(
    ['Desktop Entry']=$'Name[de]=Warframe Tracker\nGenericName[de]=Begleiter für Warframe-Inventar und Relikte\nComment[de]=Bewertet Belohnungen aus Void-Rissen danach, was du schon hast'
    ['Desktop Action Scan']='Name[de]=Inventaraufnahme einlesen'
    ['Desktop Action Update']='Name[de]=Spieldaten aktualisieren'
)
