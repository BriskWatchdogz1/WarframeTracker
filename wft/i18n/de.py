"""The German texts of the interface (`wft.i18n`): the English text is the key.

The words for the game's things are the German game's own (Relikt, Dukaten,
Void-Riss, Meisterschaft, gemeistert, Blaupause); the reader is addressed with
"du". Names of items, relics and missions never stand here: they follow the
game's language. A key with a second meaning is `(context, english)`; a plural
is `(one, other)` and has both German forms.
"""

TEXTS: dict = {
    # -- the window ---------------------------------------------------------
    "Playing": "Spielen",
    "Rewards": "Belohnungen",
    "Fissures": "Risse",
    "Plan": "Plan",
    "Overlays": "Overlays",
    "Collection": "Sammlung",
    "Ducats": "Dukaten",
    "Rivens": "Rivens",
    "Import": "Import",
    "Trading": "Handel",
    "I want": "Ich suche",
    "I offer": "Ich biete",
    "Setup": "Einrichtung",
    "Settings": "Einstellungen",
    "{page} — under construction": "{page} — noch im Bau",
    "relic & inventory helper": "Helfer für Relikte und Inventar",
    '<b>Version {new} is available</b> (you have {current}). <a href="{page}">Release page</a> - how to install it: <b>{chapter}</b> in the guide ({guide}).':
        '<b>Version {new} ist da</b> (du hast {current}). <a href="{page}">Download-Seite</a> - so installierst du sie: <b>{chapter}</b> in der Anleitung ({guide}).',
    "This is the portable download: take the file with <b>portable</b> in its name.":
        "Das hier ist der portable Download: Nimm die Datei mit <b>portable</b> im Namen.",
    "{count} part(s)": "Teile: {count}",
    "{count} built": "gebaut: {count}",
    "{count} relic(s)": "Relikte: {count}",
    "{mastered} of {total} mastered": "{mastered} von {total} gemeistert",
    "inventory import from today": "Inventar-Import von heute",
    "inventory never imported": "Inventar nie importiert",
    "mastery import from today": "Meisterschafts-Import von heute",
    "mastery import not recorded yet": "noch kein Meisterschafts-Import",
    "vault status from today": "Tresor-Status von heute",
    "vault status never fetched": "Tresor-Status nie geholt",

    # -- the reward screen --------------------------------------------------
    "TAKE {position} — {name}": "NIMM {position} — {name}",
    "NOTHING WORTH TAKING": "NICHTS LOHNT SICH",
    "TAKE THIS": "NIMM DAS",
    "initial selection": "zuerst empfohlen",
    "new pick: platinum price": "neu: wegen Platinum-Preis",
    "Could not read the reward screen": "Belohnungsbildschirm nicht lesbar",
    "Open Warframe Tracker to see what happened.":
        "Öffne den Warframe Tracker, um zu sehen, was passiert ist.",
    "I took this   ({position})": "Genommen   ({position})",
    "already mastered": "schon gemeistert",
    "not mastered yet": "noch nicht gemeistert",
    "{ducats} ducats": "{ducats} Dukaten",
    "{owned}/{total} pieces": "{owned}/{total} Teile",
    "needs {part}": "fehlt: {part}",
    "needs {count} other pieces": "{count} andere Teile fehlen",
    "your relics give ~{chance:.0%}": "deine Relikte: ~{chance:.0%}",
    "FORMA": "FORMA",
    "NOT RECOGNISED": "NICHT ERKANNT",
    "MISSING": "FEHLT",
    "COMPLETES SET": "MACHT SET VOLL",
    "{owned}/{total} parts": "{owned}/{total} Teile",
    "NO OTHER SOURCE": "SONST NIRGENDS",
    "SCARCE": "KNAPP",
    "BUILT": "GEBAUT",
    "OWNED": "IM BESITZ",
    "OWNED ×{count}": "IM BESITZ ×{count}",
    "platinum: {price}": "Platinum: {price}",
    "{line}  ·  often sold": "{line}  ·  oft verkauft",
    "{line}  ·  rarely sold": "{line}  ·  selten verkauft",
    "waiting": "wird geholt",
    "no seller": "kein Verkäufer",
    "not tradable": "nicht handelbar",
    "market unreachable": "Markt nicht erreichbar",
    "lookups paused": "Abfragen pausiert",
    "just now": "gerade eben",
    "{minutes} min ago": "vor {minutes} Min.",
    "{hours} h ago": "vor {hours} Std.",

    # -- the reasons of a recommendation -----------------------------------
    "Forma": "Forma",
    "not recognised": "nicht erkannt",
    "missing": "fehlt",
    "owned {count}/{wanted}": "im Besitz {count}/{wanted}",
    "{item} wants {count}": "{item} braucht {count}",
    "needed for {item}": "gebraucht für {item}",
    "completes the set ({total} parts)": "macht das Set voll ({total} Teile)",
    "no relic drops it and you hold none":
        "kein Relikt gibt es mehr her und du hast keines",
    "scarce — your relics give ~{chance:.0%}":
        "knapp — deine Relikte geben ~{chance:.0%}",
    "scarce — {count} relic still drops it":
        "knapp — nur noch in {count} Relikt(en)",
    "vault status unknown": "Tresor-Status unbekannt",
    "owned": "im Besitz",
    "owned x{count}": "im Besitz x{count}",
    "{item} already built": "{item} schon gebaut",
    "{reason}, {ducats} ducats": "{reason}, {ducats} Dukaten",
    "nothing recognised": "nichts erkannt",
    "nothing worth taking": "nichts lohnt sich",
    "{name} — {reason}": "{name} — {reason}",
    "{headline}   (or {name} for {ducats} ducats)":
        "{headline}   (oder {name} für {ducats} Dukaten)",

    # -- why a part is on offer (Ducats) -------------------------------------
    "spare copy": "übrig",
    "set built": "Set gebaut",
    "whole set": "ganzes Set",
    "mastered": "gemeistert",

    # -- the Setup page ------------------------------------------------------
    "What the tool needs before it can read a reward screen. The first three steps are required; the others only help.":
        "Was das Programm braucht, bevor es einen Belohnungsbildschirm lesen kann. Die ersten 3 Schritte sind nötig, die anderen helfen nur.",
    "Open the guide": "Anleitung öffnen",
    "{pdf} is only in the release archive; this opens its source, {source}.":
        "{pdf} liegt nur im Release-Archiv; hier öffnet sich die Quelle, {source}.",
    "There is no guide in this folder. {pdf} comes with the release archive.":
        "In diesem Ordner liegt keine Anleitung. {pdf} kommt mit dem Release-Archiv.",
    "GUIDE.pdf": "GUIDE.de.pdf",
    "docs/GUIDE.md": "docs/GUIDE.de.md",
    "How to update": "Aktualisieren",
    "The desktop did not open {name}. Open the file yourself: {path}":
        "Der Desktop hat {name} nicht geöffnet. Öffne die Datei selbst: {path}",
    "Game data": "Spieldaten",
    "Keyboard access": "Zugriff auf die Tastatur",
    "Hotkey": "Taste (Hotkey)",
    "Game log (EE.log)": "Spiel-Log (EE.log)",
    "Game window": "Spielfenster",
    "First reward screen": "Erster Belohnungsbildschirm",
    "Your inventory": "Dein Inventar",
    "Program parts": "Programmteile",
    "Done": "Fertig",
    "To do": "Offen",
    "Note": "Hinweis",
    "Check": "Prüfen",
    "Done.": "Fertig.",
    "Failed: {message}": "Fehlgeschlagen: {message}",
    "{done} of {total} required steps done. Next: {step}.":
        "{done} von {total} nötigen Schritten erledigt. Als Nächstes: {step}.",
    "All required steps are done. Start a relic mission in Warframe and press {key} on the reward screen; the result appears on the Rewards page.":
        "Alle nötigen Schritte sind erledigt. Starte in Warframe eine Relikt-Mission und drücke {key} auf dem Belohnungsbildschirm; das Ergebnis erscheint auf der Seite Belohnungen.",
    "today": "heute",
    "yesterday": "gestern",
    "Game data is loaded (last updated {stamp}, {age}).":
        "Die Spieldaten sind geladen (zuletzt aktualisiert {stamp}, {age}).",
    "That is older than {days} days; the button fetches what is new.":
        "Das ist älter als {days} Tage; der Knopf holt das Neue.",
    "Download game data": "Spieldaten herunterladen",
    "Update game data": "Spieldaten aktualisieren",
    "The tool needs the names of Warframe's items and relics to recognise what the reward screen shows. The button downloads them from Digital Extremes, the game's maker. It needs an internet connection.":
        "Das Programm braucht die Namen der Gegenstände und Relikte aus Warframe, um den Belohnungsbildschirm zu erkennen. Der Knopf lädt sie von Digital Extremes, dem Hersteller des Spiels. Dafür braucht es eine Internetverbindung.",
    "The last attempt failed: {error}. Check the connection and press the button again.":
        "Der letzte Versuch ist fehlgeschlagen: {error}. Prüfe die Verbindung und drücke den Knopf noch einmal.",
    "The bundled parts load, and the system has what they borrow from it.":
        "Die mitgelieferten Teile lassen sich laden, und das System hat, was sie von ihm brauchen.",
    "The tool can read the keyboard, so it hears your hotkey while Warframe is in front.":
        "Das Programm kann die Tastatur lesen und hört deine Taste, auch wenn Warframe im Vordergrund ist.",
    'You are in the "input" group, but this login session started before that. Log out of the desktop and log in again, once. Nothing else is needed.':
        'Du bist in der Gruppe „input“, aber diese Sitzung hat davor begonnen. Melde dich 1-mal vom Desktop ab und wieder an. Mehr ist nicht nötig.',
    'Linux only lets a program read raw key presses if your user is in the "input" group. The tool needs that to hear the hotkey while Warframe has the focus. That is a wide permission: every program you run can then read all keystrokes. Run this command once in a terminal, then log out of the desktop and log in again:':
        'Linux lässt ein Programm Tastendrücke nur direkt lesen, wenn dein Benutzer in der Gruppe „input“ ist. Das Programm braucht das, um die Taste zu hören, während Warframe den Fokus hat. Das Recht ist weit: Jedes Programm, das du startest, kann dann alle Tastendrücke lesen. Führe diesen Befehl 1-mal im Terminal aus, melde dich dann vom Desktop ab und wieder an:',
    "The bundled Python package evdev does not load, so the tool cannot read keys. Unpack the archive again and run ./install.sh from it.":
        "Das mitgelieferte Python-Paket evdev lädt nicht, deshalb kann das Programm keine Tasten lesen. Entpacke das Archiv neu und starte daraus ./install.sh.",
    "The Python package python-evdev is not installed, so the tool cannot read keys. ./install.sh installs it; so does the package manager (package name: python-evdev).":
        "Das Python-Paket python-evdev ist nicht installiert, deshalb kann das Programm keine Tasten lesen. ./install.sh installiert es, ebenso die Paketverwaltung (Paketname: python-evdev).",
    "Copy": "Kopieren",
    "The hotkey is {key}. Press it on the reward screen while Warframe is in front. You can choose another key at any time.":
        "Die Taste ist {key}. Drücke sie auf dem Belohnungsbildschirm, während Warframe im Vordergrund ist. Du kannst jederzeit eine andere wählen.",
    "Choose the key you will press on Warframe's reward screen, for example F8 or Pause. Pick one the game does not use. Press the button, then the key.":
        "Wähle die Taste, die du auf dem Belohnungsbildschirm von Warframe drückst, zum Beispiel F8 oder Pause. Nimm eine, die das Spiel nicht benutzt. Drücke erst den Knopf, dann die Taste.",
    '"{key}" is not a key name the tool knows. Press the button and then the key, instead of typing it.':
        '"{key}" ist kein Tastenname, den das Programm kennt. Drücke den Knopf und dann die Taste, statt den Namen zu tippen.',
    "{key} is set, but it cannot be checked without python-evdev (see Keyboard access).":
        "{key} ist eingestellt, lässt sich aber ohne python-evdev nicht prüfen (siehe Zugriff auf die Tastatur).",
    "Found, last written {when}. With it the tool knows which relics your squad opened.":
        "Gefunden, zuletzt geschrieben {when}. Damit weiß das Programm, welche Relikte dein Team geöffnet hat.",
    "The game log is not where the settings say, but the tool found it in your Steam libraries. Use it, and the tool knows which relics your squad opened.":
        "Das Spiel-Log liegt nicht am eingestellten Ort, aber das Programm hat es in deinen Steam-Bibliotheken gefunden. Übernimm es, dann weiß das Programm, welche Relikte dein Team geöffnet hat.",
    "Found elsewhere": "Woanders gefunden",
    "The tool did not find the game log at the path in the settings (below). Warframe writes it when it runs, so start the game once. If the game is not installed through Steam, or sits in an unusual place, choose the file yourself. Without it the tool still works, but it is less sure about the names.":
        "Das Programm hat das Spiel-Log nicht am eingestellten Pfad (unten) gefunden. Warframe schreibt es beim Laufen, starte das Spiel also 1-mal. Ist das Spiel nicht über Steam installiert oder liegt es an einem ungewöhnlichen Ort, wähle die Datei selbst. Ohne sie geht es auch, die Namen sind dann weniger sicher.",
    "Not found": "Nicht gefunden",
    "Use this file": "Diese Datei nehmen",
    "Could not save: {error}": "Speichern fehlgeschlagen: {error}",
    "Choose Warframe's EE.log": "EE.log von Warframe wählen",
    "Log files (*.log);;All files (*)": "Log-Dateien (*.log);;Alle Dateien (*)",
    "Warframe is running and the tool finds its window ({width}x{height}).":
        "Warframe läuft, und das Programm findet sein Fenster ({width}x{height}).",
    "Start Warframe to check that the tool finds its window. This is only a check, nothing is needed here.":
        "Starte Warframe, um zu prüfen, ob das Programm sein Fenster findet. Das ist nur eine Kontrolle, hier ist nichts zu tun.",
    "Not running": "Läuft nicht",
    "No display": "Kein Display",
    "The game window could not be looked for: {detail}":
        "Das Spielfenster ließ sich nicht suchen: {detail}",
    "press {key}": "drücke {key}",
    "press your hotkey": "drücke deine Taste",
    "Do a relic run and {press} on the reward screen. The tool reads it and shows here how many names it recognised. Nothing needs setting up for this: calibrate only if the names come out wrong, the default regions fit a 16:9 window.":
        "Spiele eine Relikt-Mission und {press} auf dem Belohnungsbildschirm. Das Programm liest ihn und zeigt hier, wie viele Namen es erkannt hat. Einzurichten ist dafür nichts: Kalibriere nur, wenn die Namen falsch herauskommen, die Standardbereiche passen zu einem 16:9-Fenster.",
    "Waiting": "Wartet",
    "{recognised} of {total} names recognised ({age}). There is nothing to calibrate unless names you can read on the reward screen come out wrong.":
        "{recognised} von {total} Namen erkannt ({age}). Zu kalibrieren ist nichts, solange keine Namen falsch herauskommen, die du auf dem Belohnungsbildschirm lesen kannst.",
    "The last reward screen could not be read":
        "Der letzte Belohnungsbildschirm ließ sich nicht lesen",
    "0 of {total} names recognised on the last reward screen":
        "0 von {total} Namen auf dem letzten Belohnungsbildschirm erkannt",
    "{what} ({age}). If it was a reward screen and you can read the names on it, the tool is probably looking in the wrong place; calibrating on this very screen takes one dragged box. If it was not a reward screen, press the hotkey on one instead.":
        "{what} ({age}). War es ein Belohnungsbildschirm mit lesbaren Namen, sucht das Programm wohl an der falschen Stelle; zum Kalibrieren an genau diesem Bild ziehst du 1 Rahmen auf. War es keiner, drücke die Taste auf einem Belohnungsbildschirm.",
    "Calibrate with this screen": "Mit diesem Bild kalibrieren",
    "Import your inventory. Without it the tool does not know what you already have, so it cannot say which reward you still need. The Import page reads a recording or screenshots of your inventory: Choose recording... or Choose folder...":
        "Importiere dein Inventar. Ohne Import weiß das Programm nicht, was du schon hast, und kann nicht sagen, welche Belohnung dir noch fehlt. Die Seite Import liest eine Aufnahme oder Bildschirmfotos deines Inventars.",
    "Not yet": "Noch nicht",
    "Import your inventory": "Inventar importieren",
    "{detail}. A new import replaces these numbers.":
        "{detail}. Ein neuer Import ersetzt diese Zahlen.",
    "Import again": "Neu importieren",

    # -- what readiness and its helpers find (Setup, `wf doctor` in English) --
    "not found ({hint})": "nicht gefunden ({hint})",
    "could not run tesseract --list-langs": "tesseract --list-langs lief nicht",
    "language data present": "Sprachdaten vorhanden",
    "missing ({hint})": "fehlt ({hint})",
    "not found ({hint}): no desktop notification":
        "nicht gefunden ({hint}): keine Desktop-Benachrichtigung",
    "not found: the game window cannot be captured":
        "nicht gefunden: das Spielfenster lässt sich nicht aufnehmen",
    "does not load: {error}": "lädt nicht: {error}",
    "the window may not open on a Wayland desktop":
        "das Fenster öffnet sich auf einem Wayland-Desktop vielleicht nicht",
    "the overlays will not work": "die Overlays gehen nicht",
    "{file} is not there: {effect}": "{file} fehlt: {effect}",
    "its system libraries cannot be checked (no ldd)":
        "die Systembibliotheken lassen sich nicht prüfen (kein ldd)",
    "system libraries missing: {libraries} - {effect}":
        "Systembibliotheken fehlen: {libraries} - {effect}",
    "system libraries present": "Systembibliotheken vorhanden",
    "all parts present": "alle Teile vorhanden",
    "{name}: {text}": "{name}: {text}",
    "part of this download: unpack the archive again":
        "Teil dieses Downloads: entpacke das Archiv neu",
    "package {package}": "Paket {package}",
    "'{package}' of your system, not part of this download":
        "'{package}' aus deinem System, nicht Teil dieses Downloads",
    "download the game data": "lade die Spieldaten herunter",
    "not built yet - Setup -> Download game data":
        "noch nicht gebaut - Einrichtung -> Spieldaten herunterladen",
    "built, but no update time recorded": "gebaut, aber ohne Zeitpunkt",
    "last update {stamp} ({age})":
        "letzte Aktualisierung {stamp} ({age})",
    "{detail}, older than the {days}-day reminder":
        "{detail}, älter als die Erinnerung nach {days} Tagen",
    "python-evdev missing": "python-evdev fehlt",
    "install python-evdev": "installiere python-evdev",
    "{count} readable input device(s)": "{count} lesbare(s) Eingabegerät(e)",
    "member of 'input', but not active yet - log out and back in":
        "Mitglied von 'input', aber noch nicht aktiv - ab- und wieder anmelden",
    "log out and back in so keyboard access starts":
        "melde dich ab und wieder an, damit der Zugriff auf die Tastatur gilt",
    "not a member of 'input'; the hotkey cannot read input devices":
        "nicht Mitglied von 'input'; die Taste kann keine Eingabegeräte lesen",
    "give yourself keyboard access": "gib dir Zugriff auf die Tastatur",
    "no readable key device": "kein lesbares Tastaturgerät",
    "no keyboard device could be read": "kein Tastaturgerät ließ sich lesen",
    "none configured": "keine eingestellt",
    "choose a hotkey": "wähle eine Taste",
    "{key} (not validated, python-evdev missing)":
        "{key} (ungeprüft, python-evdev fehlt)",
    "choose the hotkey again": "wähle die Taste neu",
    "not found at {path}": "nicht gefunden unter {path}",
    "found, last written {when} ({age})":
        "gefunden, zuletzt geschrieben {when} ({age})",
    "no DISPLAY, cannot look": "kein DISPLAY, Suche nicht möglich",
    "not found - game not running?": "nicht gefunden - läuft das Spiel nicht?",
    "nothing imported yet": "noch nichts importiert",
    "import your inventory": "importiere dein Inventar",
    "date unknown": "Datum unbekannt",
    '{parts} parts and {items} built items read from a recording, last import {when}':
        'Aus einer Aufnahme gelesen: {parts} Teile und {items} gebaute Gegenstände, letzter Import {when}',
    'KDE holds notifications back while a fullscreen window has focus, so the recommendation does not appear while the game is in front. To change that: System Settings > Notifications, Do Not Disturb mode, Enable automatically: untick "While a fullscreen application is focused".':
        'KDE hält Benachrichtigungen zurück, solange ein Vollbildfenster den Fokus hat, deshalb erscheint die Empfehlung nicht, während das Spiel vorne ist. So änderst du das: Systemeinstellungen > Benachrichtigungen, Modus „Nicht stören“, automatisch aktivieren: den Haken bei Vollbildanwendungen entfernen.',
    "English": "Englisch",
    "German": "Deutsch",
    "French": "Französisch",
    "Spanish": "Spanisch",
    "Italian": "Italienisch",
    "Portuguese": "Portugiesisch",
    "Polish": "Polnisch",
    "Turkish": "Türkisch",
    "The {language} names of the game are not downloaded yet; update the game data":
        "Die Spielnamen auf {language} sind noch nicht heruntergeladen; aktualisiere die Spieldaten",
    "Tesseract's {language} data is missing ({hint})":
        "Die Tesseract-Daten für {language} fehlen ({hint})",

    # -- shared building blocks ----------------------------------------------
    "All": "Alle",
    "click to show": "zum Anzeigen klicken",

    # -- the Rewards page ----------------------------------------------------
    "Open Setup": "Einrichtung öffnen",
    "Best on your shelf": "Das Beste in deinem Vorrat",
    "Closest to finishing": "Fast vollständig",
    'Which did you take?  ·  press "I took this" on its card':
        'Was hast du genommen?  ·  drücke „Genommen“ auf der Karte',
    "or type what you took": "oder tippe, was du genommen hast",
    "Which relic was yours?": "Welches Relikt war deins?",
    "Which {relic} did you refine?": "Welches {relic} hast du verfeinert?",
    "Which {relic} was yours?": "Welches {relic} war deins?",
    '<a href="folder">Picture kept: {name}</a>':
        '<a href="folder">Bild behalten: {name}</a>',
    "Not ready  ·  {todo}": "Noch nicht bereit  ·  {todo}",
    "Ready  ·  press {key} on the reward screen":
        "Bereit  ·  drücke {key} auf dem Belohnungsbildschirm",
    "No relic recorded here can drop a piece you still need. Import your relics, or this page will only ever be useful after the run rather than before it.":
        "Keines der hier erfassten Relikte gibt ein Teil her, das dir noch fehlt. Importiere deine Relikte, sonst hilft diese Seite immer erst nach der Mission statt davor.",
    "vaulted": "im Tresor",
    "<span style='color:{good}'>{percent}</span> chance of a part you need · <span style='color:{dim}'>{wants}</span>":
        "<span style='color:{good}'>{percent}</span> Chance auf ein Teil, das dir fehlt · <span style='color:{dim}'>{wants}</span>",
    "Nothing is close to finished. Import your inventory and this fills itself in.":
        "Nichts ist fast fertig. Importiere dein Inventar, dann füllt sich das hier von selbst.",
    "no {name} is recorded as held": "kein {name} ist als vorhanden erfasst",
    "none of the relics in play is recorded as held":
        "keines der Relikte im Spiel ist als vorhanden erfasst",
    "{feedback}  ·  no relic taken off the shelf — {reason}":
        "{feedback}  ·  kein Relikt aus dem Vorrat abgezogen — {reason}",
    "{feedback}  ·  run as {relic}": "{feedback}  ·  gelaufen als {relic}",
    "{feedback}  ·  no click seen, taken as your own card": "{feedback}  ·  kein Klick gesehen, als deine eigene Karte genommen",
    "RESCAN — {hotkey}": "NEU LESEN — {hotkey}",
    "RESCAN": "NEU LESEN",
    "The last one was never recorded — nothing was added for it. ({name} was the pick.)":
        "Die letzte Belohnung wurde nie erfasst — dafür kam nichts dazu. (Empfohlen war {name}.)",
    "None of them read. If this keeps happening the capture is looking in the wrong place — Settings → Capture → Calibrate reward regions.":
        "Nichts davon ließ sich lesen. Passiert das öfter, sucht die Aufnahme an der falschen Stelle — Einstellungen → Aufnahme → Belohnungsbereiche kalibrieren.",
    "{advice}  Saw: {seen}": "{advice}  Gelesen: {seen}",
    "Nothing on this screen was recognised. If you can read the names on it yourself, the regions are probably not where your screen has them: calibrating on this very screen takes one dragged box. If it was not a reward screen, ignore this.":
        "Auf diesem Bild wurde nichts erkannt. Kannst du die Namen darauf selbst lesen, liegen die Bereiche wohl nicht dort, wo dein Bildschirm sie zeigt: Zum Kalibrieren an genau diesem Bild ziehst du 1 Rahmen auf. War es kein Belohnungsbildschirm, ignoriere das.",
    "This screen could not be read. If it was a reward screen, calibrating on this very screen takes one dragged box; if not, ignore this.":
        "Dieses Bild ließ sich nicht lesen. War es ein Belohnungsbildschirm, ziehst du zum Kalibrieren an genau diesem Bild 1 Rahmen auf; wenn nicht, ignoriere das.",
    "Not recognised — type the name instead.":
        "Nicht erkannt — tippe stattdessen den Namen.",
    "Recorded: {name} (+1)": "Erfasst: {name} (+1)",
    "Recorded: {name}": "Erfasst: {name}",
    "Clicking another card moves this rather than adding to it.":
        "Ein Klick auf eine andere Karte verschiebt das, statt etwas dazuzuzählen.",
    "No part called {typed} — closest is {closest}":
        "Kein Teil namens {typed} — am nächsten ist {closest}",
    "No part called {typed}": "Kein Teil namens {typed}",

    # -- the capture and hotkey checks (Settings) ----------------------------
    "Relic": "Relikt",
    "Relics in play": "Relikte im Spiel",
    "The Rewards page fills when the hotkey reads a reward screen. This shows what it is doing and lets you test it without waiting for a reward screen.":
        "Die Seite Belohnungen füllt sich, wenn die Taste einen Belohnungsbildschirm liest. Hier siehst du, was passiert, und kannst es testen, ohne auf einen Belohnungsbildschirm zu warten.",
    "The panel could not be created — check the log printed at startup. Nothing on this page will work until that is fixed.":
        "Die Ansicht ließ sich nicht aufbauen — sieh ins Log vom Start. Bis das behoben ist, geht auf dieser Seite nichts.",
    "(not configured)": "(nicht eingestellt)",
    "(not set)": "(nicht gesetzt)",
    "checking…": "wird geprüft…",
    "Trigger test capture": "Testaufnahme auslösen",
    "Log": "Log",
    "found, {width}x{height}": "gefunden, {width}x{height}",
    "the log names relics this database does not know — run an update":
        "das Log nennt Relikte, die diese Datenbank nicht kennt — aktualisiere die Spieldaten",
    "none in the log yet — matching falls back to every prime part, which still works but is less certain":
        "noch keine im Log — verglichen wird mit allen Prime-Teilen, das geht auch, ist aber weniger sicher",
    "log unreadable: {error}": "Log nicht lesbar: {error}",
    "{detail} — Setup tests that the key arrives. If it does nothing in the game, the button below bypasses it.":
        "{detail} — die Einrichtung prüft, ob die Taste ankommt. Tut sich im Spiel nichts, geht es mit dem Knopf unten auch ohne sie.",
    "{detail} — choose it on the Setup page":
        "{detail} — wähle sie auf der Seite Einrichtung",

    # -- one relic -----------------------------------------------------------
    "Common": "Gewöhnlich",
    "Uncommon": "Ungewöhnlich",
    "Rare": "Selten",
    "not tracked": "nicht erfasst",
    "NEED  {held} of {need}": "FEHLT  {held} von {need}",
    "built": "gebaut",
    "have {held} of {need}": "{held} von {need} da",
    "have {held}": "{held} da",
    "vaulted — no more of these will drop": "im Tresor — fällt nirgends mehr",
    "available — still drops": "verfügbar — fällt noch",
    "{count} held": "{count} im Besitz",
    "none held": "keines im Besitz",
    "odds shown for {refinement}": "Chancen für {refinement}",
    "On the shelf: {spread}": "Im Vorrat: {spread}",
    "Reward": "Belohnung",
    "Belongs to": "Gehört zu",
    "Rarity": "Seltenheit",
    "Chance": "Chance",
    "You": "Du",
    "(unresolved)": "(unbekannt)",

    # -- choosing the key ----------------------------------------------------
    "Test the key": "Taste testen",
    "Cancelled.": "Abgebrochen.",
    "Cancel": "Abbrechen",
    "Stop testing": "Test beenden",
    "Press the key you want to use, now. {key} cancels.":
        "Drücke jetzt die Taste, die du benutzen willst. {key} bricht ab.",
    "Choose a key first.": "Wähle zuerst eine Taste.",
    "Press {key} now to check that it arrives.":
        "Drücke jetzt {key}, um zu prüfen, ob sie ankommt.",
    "Received {name}. This key arrives.": "{name} empfangen. Diese Taste kommt an.",
    "That was {name}; the hotkey is {key}. Press {key}.":
        "Das war {name}; eingestellt ist {key}. Drücke {key}.",
    "Could not save the key: {error}": "Die Taste ließ sich nicht speichern: {error}",
    "{name} is saved. Press it now to check that it arrives.":
        "{name} ist gespeichert. Drücke sie jetzt, um zu prüfen, ob sie ankommt.",
    '{problem} Setup, "Keyboard access", says what to do.':
        '{problem} Was zu tun ist, steht in der Einrichtung unter „Zugriff auf die Tastatur“.',
    "No key was pressed. Try again.":
        "Es wurde keine Taste gedrückt. Versuche es noch einmal.",
    'No key was pressed. Press "Test the key" to try again.':
        'Es wurde keine Taste gedrückt. Drücke „Taste testen“ für einen neuen Versuch.',
    "python-evdev is not installed, so keys cannot be read":
        "python-evdev ist nicht installiert, deshalb lassen sich keine Tasten lesen",
    "cannot list input devices ({error})":
        "die Eingabegeräte lassen sich nicht auflisten ({error})",
    "no readable input device — is this account in the 'input' group?":
        "kein lesbares Eingabegerät — ist dieses Konto in der Gruppe 'input'?",
    "Game window not found (class {name}).":
        "Spielfenster nicht gefunden (Klasse {name}).",

    # -- the overlay ---------------------------------------------------------
    "The overlay could not open its socket: {error}":
        "Das Overlay konnte seine Verbindung nicht öffnen: {error}",
    "The overlay reported: {message}": "Das Overlay meldet: {message}",
    "The overlay helper could not be started ({program}): {error}":
        "Der Overlay-Helfer ließ sich nicht starten ({program}): {error}",
    "The overlay helper did not answer within {seconds} seconds.":
        "Der Overlay-Helfer hat nicht innerhalb von {seconds} Sekunden geantwortet.",
    "The overlay helper stopped: {reason}": "Der Overlay-Helfer ist stehen geblieben: {reason}",
    "The overlay helper stopped (exit code {code}).":
        "Der Overlay-Helfer ist stehen geblieben (Exit-Code {code}).",
    "The overlay helper ended before it connected.":
        "Der Overlay-Helfer hat sich beendet, bevor er verbunden war.",
    "The overlay helper did not confirm in time.":
        "Der Overlay-Helfer hat nicht rechtzeitig geantwortet.",

    # -- calibrating ---------------------------------------------------------
    "Click the picture, then fit with the keyboard: arrow keys move by 1 pixel (with Ctrl by 10), Shift + arrows change the size, Alt + Left/Right change the gap between the cards, Tab switches between the red card and the green name band (Ctrl + Tab leaves the picture). The three small windows below the picture show the card's corner, the gap and the band's corner at 4x.":
        "Klicke ins Bild und richte dann mit der Tastatur aus: Die Pfeiltasten verschieben um 1 Pixel (mit Strg um 10), Umschalt + Pfeile ändern die Größe, Alt + Links/Rechts ändern den Abstand zwischen den Karten, Tab wechselt zwischen der roten Karte und dem grünen Namensstreifen (Strg + Tab verlässt das Bild). Die 3 kleinen Fenster unter dem Bild zeigen die Ecke der Karte, den Abstand und die Ecke des Streifens 4-fach vergrößert.",
    "Calibrate the reward regions": "Belohnungsbereiche kalibrieren",
    "Use the measured values": "Gemessene Werte nehmen",
    "Remove your own reward-row values from config.toml, so the values measured for the program apply again.":
        "Entfernt deine eigenen Werte für die Belohnungsreihe aus config.toml, damit wieder die für das Programm gemessenen gelten.",
    "Adjusting:": "Verschieben:",
    "the red card": "die rote Karte",
    "the green name band": "den grünen Namensstreifen",
    "Gap between cards:": "Abstand zwischen den Karten:",
    "Cards on this screen:": "Karten auf diesem Bild:",
    "Capture the game window": "Spielfenster aufnehmen",
    "Load a screenshot...": "Bild laden...",
    "Start from the current regions": "Von jetzigen Bereichen aus",
    "Put the red card, the gap and the green band where the regions in effect now lie, to fit them from there.":
        "Legt die rote Karte, den Abstand und den grünen Streifen dorthin, wo die jetzt geltenden Bereiche liegen, zum Ausrichten von dort aus.",
    "Read the names": "Namen lesen",
    "Crop the name regions out of this picture and read them, so the regions can be checked here rather than mid-mission.":
        "Schneidet die Namensbereiche aus diesem Bild aus und liest sie, damit du die Bereiche hier prüfst und nicht mitten in der Mission.",
    "Mark again": "Neu markieren",
    "Save": "Speichern",
    "Close": "Schließen",
    "No picture yet.": "Noch kein Bild.",
    'A picture comes from a relic run: do one, press {key} on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        'Ein Bild kommt aus einer Relikt-Mission: Spiele eine, drücke {key} auf dem Belohnungsbildschirm und komm hierher zurück. Der Dialog bietet das Bild dann als „Letzter Belohnungsbildschirm“ an.',
    'A picture comes from a relic run: do one, press your hotkey (see Setup) on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        'Ein Bild kommt aus einer Relikt-Mission: Spiele eine, drücke deine Taste (siehe Einrichtung) auf dem Belohnungsbildschirm und komm hierher zurück. Der Dialog bietet das Bild dann als „Letzter Belohnungsbildschirm“ an.',
    'Or, with Warframe open on a reward screen, "Capture the game window"; or "Load a screenshot..." of the game window alone.':
        'Oder nimm das Spielfenster auf („Spielfenster aufnehmen“), während Warframe einen Belohnungsbildschirm zeigt, oder lade mit „Bild laden...“ ein Bildschirmfoto nur vom Spielfenster.',
    "Calibrating is only needed when the names come out wrong. The default regions are measured for a 16:9 window.":
        "Kalibrieren ist nur nötig, wenn die Namen falsch herauskommen. Die Standardbereiche sind für ein 16:9-Fenster gemessen.",
    "Use the last reward screen ({age})": "Letzter Belohnungsbildschirm ({age})",
    "it could not be read at all": "er ließ sich gar nicht lesen",
    "{recognised} of {total} names were recognised":
        "{recognised} von {total} Namen wurden erkannt",
    "The last reward screen the hotkey read ({age}; {how}). It is the whole game window, kept in memory only.":
        "Der letzte Belohnungsbildschirm, den die Taste gelesen hat ({age}; {how}). Es ist das ganze Spielfenster, nur im Arbeitsspeicher.",
    "Game not found": "Spiel nicht gefunden",
    "No window of class {name} is open.\n\nOpen Warframe on a reward screen, or load a screenshot instead.":
        "Kein Fenster der Klasse {name} ist offen.\n\nÖffne Warframe auf einem Belohnungsbildschirm oder lade stattdessen ein Bildschirmfoto.",
    "Capture failed": "Aufnahme fehlgeschlagen",
    "The game window, captured just now.": "Das Spielfenster, gerade aufgenommen.",
    "A screenshot of a reward screen": "Bildschirmfoto eines Belohnungsbildschirms",
    "Images (*.png *.jpg *.jpeg *.bmp);;All files (*)":
        "Bilder (*.png *.jpg *.jpeg *.bmp);;Alle Dateien (*)",
    "Image too large": "Bild zu groß",
    "Not an image": "Kein Bild",
    "Could not read {path}.": "{path} ließ sich nicht lesen.",
    "Loaded from {path}.": "Geladen aus {path}.",
    "The game window is {window} and this picture is {picture}.":
        "Das Spielfenster hat {window} und dieses Bild {picture}.",
    "This picture is {picture}, which is not the shape of a game window (the game is not running, so it cannot be compared with it).":
        "Dieses Bild hat {picture}, das ist nicht die Form eines Spielfensters (das Spiel läuft nicht, deshalb ist kein Vergleich möglich).",
    "{problem} The regions are measured as fractions of the game window, so the picture must show the game and nothing else — not the whole desktop, not a second monitor, not a window frame. Take the screenshot of the game window alone, or use the last reward screen instead.":
        "{problem} Die Bereiche werden als Anteile des Spielfensters gemessen, deshalb darf das Bild nur das Spiel zeigen — nicht den ganzen Desktop, keinen zweiten Monitor, keinen Fensterrahmen. Fotografiere nur das Spielfenster oder nimm stattdessen den letzten Belohnungsbildschirm.",
    "Mark the leftmost reward card": "Markiere die Belohnungskarte ganz links",
    "Drag a box around the whole first reward on the left - artwork and name, without the coloured bar below it. The name band (green) and the other cards (orange) appear at once; then fit them with the keys.":
        "Ziehe einen Rahmen um die ganze erste Belohnung links - Bild und Name, ohne den farbigen Balken darunter. Der Namensstreifen (grün) und die anderen Karten (orange) erscheinen sofort; richte sie dann mit den Tasten aus.",
    "Fit it, then save": "Ausrichten, dann speichern",
    "{key}: yours {value}, measured {builtin}":
        "{key}: bei dir {value}, gemessen {builtin}",
    "The tool is using your own calibration from config.toml, not the measured values:\n{lines}":
        "Das Programm nimmt deine eigene Kalibrierung aus config.toml, nicht die gemessenen Werte:\n{lines}",
    "Use the measured values?": "Gemessene Werte nehmen?",
    "These lines are removed from [regions.reward] in\n{path}:\n\n{lines}":
        "Diese Zeilen werden aus [regions.reward] entfernt, in\n{path}:\n\n{lines}",
    "A tile width of {value} of the window is unusual. Four tiles should span roughly half the screen.":
        "Eine Kartenbreite von {value} des Fensters ist ungewöhnlich. 4 Karten sollten etwa den halben Bildschirm einnehmen.",
    "The row would be centred at {value}, which is a long way off centre. Did the first box land on the leftmost tile?":
        "Die Mitte der Reihe läge bei {value}, das ist weit neben der Mitte. Liegt der erste Rahmen auf der Karte ganz links?",
    'The red frame is the first card, the orange ones the rest of the row, the green band is where the names are read (both lines of a wrapped name). Check the numbers below, then "Read the names" and save.':
        'Der rote Rahmen ist die erste Karte, die orangen sind der Rest der Reihe, im grünen Streifen werden die Namen gelesen (beide Zeilen eines umbrochenen Namens). Prüfe die Zahlen unten, dann „Namen lesen“ und speichern.',
    "card x {x}, y {y}, {w} x {h} px  ·  gap {gap} px  ·  name band y {band_y}, {band_height} px high  (picture {width} x {height})":
        "Karte x {x}, y {y}, {w} x {h} px  ·  Abstand {gap} px  ·  Namensstreifen y {band_y}, {band_height} px hoch  (Bild {width} x {height})",
    "Reading...": "Wird gelesen...",
    "Could not read: {error}": "Lesen fehlgeschlagen: {error}",
    "(nothing)": "(nichts)",
    "{problem}\n\nSave these regions anyway?":
        "{problem}\n\nDie Bereiche trotzdem speichern?",
    "Saved": "Gespeichert",
    "The reward regions are written to config.toml and are in effect now. Press the hotkey on a reward screen to check them.":
        "Die Belohnungsbereiche stehen in config.toml und gelten sofort. Drücke zum Prüfen die Taste auf einem Belohnungsbildschirm.",

    # -- the Fissures page ---------------------------------------------------
    "What is open right now, and which relic on your shelf is worth taking into it.":
        "Was gerade offen ist, und welches Relikt aus deinem Vorrat sich dafür lohnt.",
    "{hours} h {minutes}": "{hours} h {minutes}",
    "{minutes} min": "{minutes} Min.",
    "Every era": "Alle Ären",
    "All boards": "Alle Arten",
    "Open now": "Jetzt offen",
    "Open now — unavailable": "Jetzt offen — nicht verfügbar",
    "Open now — nothing current": "Jetzt offen — nichts Aktuelles",
    "The fissure board could not be read: {error}\n\nIt will be asked again in a couple of minutes. Everything else on this page comes from your own database and is unaffected.":
        "Die Liste der Risse ließ sich nicht abrufen: {error}\n\nIn ein paar Minuten wird erneut gefragt. Alles andere auf dieser Seite kommt aus deiner eigenen Datenbank und ist nicht betroffen.",
    "Reading the board…": "Liste wird abgerufen…",
    "No fissure is open right now.": "Gerade ist kein Riss offen.",
    "Era": "Ära",
    "Node": "Knoten",
    "Mission": "Mission",
    "Board": "Art",
    "Ends in": "Endet in",
    "Normal": "Normal",
    "Steel Path": "Stählerner Pfad",
    "Void Storms": "Void-Stürme",
    "Takes a relic of any era": "Nimmt ein Relikt jeder Ära",
    "Short run — ten reactant and out": "Kurze Mission — 10 Reaktant und raus",
    "Refresh the board": "Liste neu abrufen",
    "The service caches for two minutes, so asking faster than that returns the same answer.":
        "Der Dienst hält seine Antwort 2 Minuten vor; wer öfter fragt, bekommt dieselbe.",
    "Chance: how likely one opening gives you a part you still need. At Radiant: the same chance if the relic were refined to Radiant. Refining raises the chance of the rare part and lowers the common ones, so it helps only when what you need is the rare part.":
        "Chance: wie wahrscheinlich 1 Öffnung ein Teil bringt, das dir noch fehlt. Bei Strahlend: dieselbe Chance, wäre das Relikt auf Strahlend verfeinert. Verfeinern hebt die Chance auf das seltene Teil und senkt die auf die gewöhnlichen, es hilft also nur, wenn dir das seltene fehlt.",
    "Held": "Im Besitz",
    "Refinement": "Verfeinerung",
    "At Radiant": "Bei Strahlend",
    "What you want from it": "Was du daraus brauchst",
    "Vaulted — no more of these will drop": "Im Tresor — fällt nirgends mehr",
    "How likely one opening gives a part you still need.":
        "Wie wahrscheinlich 1 Öffnung ein Teil bringt, das dir noch fehlt.",
    "The chance of a part you still need if this relic were refined to Radiant.":
        "Die Chance auf ein fehlendes Teil, wäre dieses Relikt auf Strahlend verfeinert.",
    "The rare part you want goes from {now} to {after}.":
        "Beim seltenen Teil, das du brauchst, steigt sie von {now} auf {after}.",
    "+{count} more": "+{count} weitere",
    "Click a relic to see everything it drops":
        "Klicke auf ein Relikt, um alles zu sehen, was es hergibt",
    "no sources.fissures_url is configured": "sources.fissures_url ist nicht eingestellt",
    "{host} answered {code}": "{host} antwortete mit {code}",
    "{host} did not answer with JSON": "{host} hat nicht mit JSON geantwortet",
    "the fissure list came back empty": "die Liste der Risse kam leer zurück",
    "warframestat.us is behind - its board still lists a fissure that ended {minutes} minutes ago, so the fissures opened since are missing from it":
        "warframestat.us hängt nach - die Liste führt noch einen Riss, der vor {minutes} Minuten endete, seither geöffnete Risse fehlen",
    "warframestat.us is serving an expired board — its newest fissure ended {minutes} minutes ago":
        "warframestat.us liefert eine abgelaufene Liste — der neueste Riss endete vor {minutes} Minuten",

    # -- the Plan page -------------------------------------------------------
    "Ranked by vault status, then how close a set is, then ducats.":
        "Geordnet nach Tresor-Status, dann wie nah ein Set ist, dann Dukaten.",
    "Click an item to see what it needs and what drops it":
        "Klicke auf einen Gegenstand, um zu sehen, was er braucht und wo es fällt",
    "Nothing to plan yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.":
        "Noch nichts zu planen: Die Spieldaten sind nicht heruntergeladen. Öffne die Seite Einrichtung (unten links) und drücke „Spieldaten herunterladen“.",
    "Nothing to plan yet. Record your inventory on the Import page, or add items by hand under Collection → Add and correct.":
        "Noch nichts zu planen. Erfasse dein Inventar auf der Seite Import oder trage Gegenstände unter Sammlung → Hinzufügen und korrigieren von Hand ein.",
    "Mastered — {mastered} of {total} tracked items":
        "Gemeistert — {mastered} von {total} erfassten Gegenständen",
    "Mastery is kept when an item is sold, so this counts what has been levelled rather than what is held. The farming sections below leave mastered sets out; the missing-pieces list keeps them, dimmed.":
        "Die Meisterschaft bleibt, wenn du einen Gegenstand verkaufst; gezählt wird also, was du gelevelt hast, nicht was du besitzt. Die Abschnitte zum Farmen lassen gemeisterte Sets weg; die Liste der fehlenden Teile zeigt sie abgeblendet.",
    "Pieces you still need — {count}": "Dir fehlende Teile — {count}",
    "Pieces you still need — {shown} of {count}": "Dir fehlende Teile — {shown} von {count}",
    'Every part missing from a set you have started. Sorted by how close the set is, so the top of the list is what finishes something. Sets whose mastery is already banked are dimmed and sort last at equal distance. Filters combine — two chips means both, so "Vaulted" plus "Finishes a set" is the short list worth acting on.':
        'Jedes fehlende Teil eines angefangenen Sets. Geordnet danach, wie nah das Set ist: Oben steht, was etwas vollendet. Sets, deren Meisterschaft du schon hast, sind abgeblendet und stehen bei gleichem Abstand hinten. Filter wirken zusammen — 2 gewählte heißt beides, „Im Tresor“ plus „Macht ein Set voll“ ist also die kurze Liste, bei der sich Handeln lohnt.',
    "Every set you have started is complete.": "Jedes angefangene Set ist vollständig.",
    "Filter by item or part name": "Nach Gegenstand oder Teil filtern",
    "Finishes a set": "Macht ein Set voll",
    "Mastery still open": "Meisterschaft offen",
    "Vaulted": "Im Tresor",
    "Mastery already banked": "Meisterschaft schon geholt",
    "Everything": "Alles",
    "Part": "Teil",
    "Set": "Set",
    "Need": "Fehlt",
    "Vault": "Tresor",
    "Relics held": "Relikte im Besitz",
    "available": "verfügbar",
    "Category": "Kategorie",
    "Pieces": "Teile",
    "Built it?": "Gebaut?",
    "Built it": "Habe gebaut",
    "Take the pieces off the shelf and put a copy in the arsenal.":
        "Zieht die Teile aus dem Vorrat ab und legt ein Exemplar ins Arsenal.",
    "Click a set to see its pieces, or a heading to reorder them":
        "Klicke auf ein Set, um seine Teile zu sehen, oder auf eine Überschrift zum Sortieren",
    "No pieces of this set are recorded, so there is nothing for the foundry to take.":
        "Von diesem Set sind keine Teile erfasst, die Schmiede hat also nichts zu nehmen.",
    "The foundry takes these:\n\n{listing}\n\n{name} goes into the arsenal. Mastery comes later — a fresh build is rank 0 and the profile import notices when it reaches 30.":
        "Die Schmiede nimmt diese Teile:\n\n{listing}\n\n{name} kommt ins Arsenal. Die Meisterschaft kommt später — frisch gebaut ist Rang 0, und der Profil-Import merkt, wenn Rang 30 erreicht ist.",

    # -- kept pictures and the grid measurement ------------------------------
    "No pictures yet": "Noch keine Bilder",
    "{pictures}, {day}": "{pictures}, {day}",
    "{pictures}, {first} to {last}": "{pictures}, {first} bis {last}",
    "{missing} of {columns} columns carried no readable text in the sampled row":
        "{missing} von {columns} Spalten hatten in der geprüften Zeile keinen lesbaren Text",
    "column pitch varied by {spread:.0f}px across frames — the recording may be scaled inconsistently":
        "der Spaltenabstand schwankte zwischen den Bildern um {spread:.0f}px — die Aufnahme ist vielleicht uneinheitlich skaliert",

    # -- settings, overlays, updates, profile and pictures ------------------
    "All files (*)": "Alle Dateien (*)",
    "Dark": "Dunkel",
    "Light": "Hell",
    "Reward overlay": "Belohnungs-Overlay",
    "After you press the hotkey on the reward screen, the recommendation is drawn over the game itself: a frame and TAKE THIS on the card to take, and a few lines under the player names of every card (platinum price, ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick shows on it. It goes away with the reward screen, after 15 seconds at the latest. While it is shown, the desktop notification is not sent. The Rewards page stays as it is. The preview in this card shows the overlay in the chosen colours.":
        "Nachdem du auf dem Belohnungsbildschirm den Hotkey gedrückt hast, wird die Empfehlung direkt über das Spiel gezeichnet: ein Rahmen und NIMM DAS auf der Karte, die du nehmen sollst, und unter den Spielernamen jeder Karte ein paar Zeilen (Platinum-Preis, Dukaten, Meisterschaft, was fehlt) auf eigenem Grund. Klicke im Spiel die Karte an, die du nimmst, und darauf erscheint ein Haken. Das Overlay verschwindet mit dem Belohnungsbildschirm, spätestens nach 15 Sekunden. Solange es zu sehen ist, wird keine Desktop-Benachrichtigung geschickt. Die Seite Belohnungen bleibt, wie sie ist. Die Vorschau in dieser Karte zeigt das Overlay in den gewählten Farben.",
    "Show the recommendation over the game": "Empfehlung über dem Spiel anzeigen",
    "Count the card I click as my pick": "Die angeklickte Karte als meine Wahl zählen",
    "Count your own card (the leftmost) when you click none":
        "Deine eigene Karte (die linke) zählen, wenn du keine anklickst",
    "If the reward screen closes and you clicked no card, you get the reward of your own relic, the leftmost card, and it is recorded (undo on the Rewards page). Switch this off if you choose with the keyboard or a controller: the tool sees no click then.":
        "Schließt der Belohnungsbildschirm und hast du keine Karte angeklickt, bekommst du die Belohnung deines eigenen Relikts, die linke Karte, und sie wird eingetragen (rückgängig auf der Seite Belohnungen). Schalte das aus, wenn du mit Tastatur oder Controller wählst: Dann sieht das Programm keinen Klick.",
    "While the overlay is up, left clicks in the game are read to see which card you click. A tick shows on it, the last card you click counts, and it is recorded when the overlay goes away (undo on the Rewards page). Nothing is sent to the game and nothing is stored but the card.":
        "Solange das Overlay steht, werden Linksklicks im Spiel gelesen, um zu sehen, welche Karte du anklickst. Darauf erscheint ein Haken, die zuletzt angeklickte Karte zählt, und sie wird eingetragen, sobald das Overlay verschwindet (rückgängig auf der Seite Belohnungen). Ans Spiel wird nichts gesendet, und gespeichert wird nur die Karte.",
    "Colours": "Farben",
    "Red frame, green text": "Roter Rahmen, grüne Schrift",
    "Orange frame, blue text (colour-blind safe)":
        "Oranger Rahmen, blaue Schrift (für Farbenblinde)",
    "Theme {name}": "Design {name}",
    "Custom colours": "Eigene Farben",
    "The colours of the overlay, as the preview shows them. With Custom colours every part has a field of its own. Applies the next time the overlay is drawn. The colour for the best value of a line is also used on the Rewards page.":
        "Die Farben des Overlays, so wie die Vorschau sie zeigt. Bei Eigene Farben hat jeder Teil ein eigenes Feld. Gilt ab dem nächsten Zeichnen des Overlays. Die Farbe für den besten Wert einer Zeile gilt auch auf der Seite Belohnungen.",
    "Frame of the card to take": "Rahmen der Karte, die du nehmen sollst",
    "Best value of a line": "Bester Wert einer Zeile",
    "Best value of a line (also on the Rewards page)":
        "Bester Wert einer Zeile (auch auf der Seite Belohnungen)",
    "Also the colour of the best values on the Rewards page.":
        "Auch die Farbe der besten Werte auf der Seite Belohnungen.",
    "Other lines": "Übrige Zeilen",
    "Background of the lines": "Hintergrund der Zeilen",
    "Tick on your pick": "Haken auf deiner Wahl",
    "Preview with made-up cards, on a bright picture (left) and a dark one (right).":
        "Vorschau mit erfundenen Karten, links auf hellem und rechts auf dunklem Bild.",
    "Example Prime Blueprint": "Beispiel Prime Blaupause",
    "Sample Prime Barrel": "Muster Prime Lauf",
    "Practice Prime Systems": "Übung Prime Systeme",
    "Test Prime Receiver": "Test Prime Gehäuse",
    "Pick the colour in a dialog": "Farbe in einem Fenster wählen",
    "Show over the last reward screen": "Über dem letzten Belohnungsbildschirm zeigen",
    "Draws the last reading over the game window for 5 seconds, without checking that the reward screen is still up":
        "Zeichnet die letzte Lesung für 5 Sekunden über das Spielfenster, ohne zu prüfen, ob der Belohnungsbildschirm noch offen ist",
    "Palette grid": "Farbraster",
    "Lays a grid with the letters A to E and the numbers 1 to 18 over the colour palette in the Arsenal, so you can name a cell (for example B7) instead of counting. Put the palette on screen, press Start, then align the grid once; it stays where you lock it.":
        "Legt ein Raster mit den Buchstaben A bis E und den Zahlen 1 bis 18 über die Farbpalette im Arsenal, damit du ein Feld benennen kannst (zum Beispiel B7), statt abzuzählen. Öffne die Palette, drücke Start und richte das Raster einmal aus; es bleibt dort, wo du es fixierst.",
    "While aligning: drag the grid with the left mouse button. Drag the yellow square at the bottom right, or hold Shift while dragging, to change its size. The arrow keys move it by 1 pixel, with Shift they change the size; hold Ctrl for 10 pixels. Enter or a double click locks it where it is, Esc takes back what you changed.":
        "Beim Ausrichten: Ziehe das Raster mit der linken Maustaste. Ziehe das gelbe Quadrat unten rechts oder halte beim Ziehen die Umschalttaste, um die Größe zu ändern. Die Pfeiltasten verschieben es um 1 Pixel, mit Umschalt ändern sie die Größe; halte Strg für 10 Pixel. Eingabetaste oder Doppelklick fixiert es, wo es ist, Esc verwirft deine Änderung.",
    "Start": "Start",
    "Stop": "Stopp",
    "Unlock": "Lösen",
    "Align the grid again": "Das Raster erneut ausrichten",
    "Lock": "Fixieren",
    "Keep the grid where it is; clicks go through again":
        "Das Raster an seinem Platz lassen; Klicks gehen wieder durch",
    "Reset position": "Position zurücksetzen",
    "Forget the stored position and align the grid anew":
        "Die gespeicherte Position vergessen und das Raster neu ausrichten",
    "Cell names": "Feldnamen",
    "Write each cell's name into the cell": "Jedem Feld seinen Namen einschreiben",
    "Font size": "Schriftgröße",
    " pt": " pt",
    "Line opacity": "Deckkraft der Linien",
    "Could not save": "Speichern nicht möglich",
    "Use a colour like {example}.": "Nimm eine Farbe wie {example}.",
    "Hard to read on a light picture.": "Auf hellem Bild schwer lesbar.",
    "Hard to read on the background of the lines.":
        "Auf dem Hintergrund der Zeilen schwer lesbar.",
    "Close to the colour of the other lines: the best value will not stand out.":
        "Nah an der Farbe der übrigen Zeilen: Der beste Wert fällt dann nicht auf.",
    "Hard to read on the cards of the Rewards page.":
        "Auf den Karten der Seite Belohnungen schwer lesbar.",
    "Best values in this colour are hard to read on the cards of the Rewards page.":
        "Beste Werte in dieser Farbe sind auf den Karten der Seite Belohnungen schwer lesbar.",
    "The reward screen is gone.": "Der Belohnungsbildschirm ist weg.",
    "Time is up.": "Die Zeit ist um.",
    "Hidden.": "Ausgeblendet.",
    "Stopped.": "Beendet.",
    "Not shown.": "Nicht angezeigt.",
    "The overlay could not be shown.": "Das Overlay ließ sich nicht anzeigen.",
    "No reward screen has been read yet. Press the hotkey on one first.":
        "Noch kein Belohnungsbildschirm gelesen. Drücke zuerst den Hotkey auf einem.",
    "Not shown": "Nicht angezeigt",
    "The last reading found nothing to show.":
        "Die letzte Lesung hat nichts Anzeigbares gefunden.",
    "The game window was not found.": "Das Spielfenster wurde nicht gefunden.",
    "Showing for 5 seconds.": "Wird 5 Sekunden lang angezeigt.",
    "Aligning at {where}": "Wird ausgerichtet bei {where}",
    "The position could not be stored: {error}":
        "Die Position ließ sich nicht speichern: {error}",
    "Shown, locked at {where}": "Angezeigt, fixiert bei {where}",
    "Shown over the game.": "Über dem Spiel angezeigt.",
    "Rewards page": "Seite Belohnungen",
    "unavailable: {error}": "nicht verfügbar: {error}",
    "Log files: {folder} (one per week, the last {weeks} are kept)":
        "Logdateien: {folder} (eine pro Woche, die letzten {weeks} bleiben)",
    "Create report": "Bericht erstellen",
    "Open reports folder": "Berichtsordner öffnen",
    "Diagnostic reports: {folder} ({count} saved, the last {keep} are kept). One text file to pass on when something is wrong; nothing is sent.":
        "Diagnoseberichte: {folder} ({count} gespeichert, die letzten {keep} bleiben). Eine Textdatei zum Weitergeben, wenn etwas nicht stimmt; gesendet wird nichts.",
    "Written: {name}": "Geschrieben: {name}",
    "The report could not be written:\n{message}":
        "Der Bericht ließ sich nicht schreiben:\n{message}",
    "Cannot create {folder}:\n{error}": "{folder} lässt sich nicht anlegen:\n{error}",
    "Reward regions: measured values": "Belohnungsbereiche: gemessene Werte",
    "Reward regions: your own calibration in config.toml ({count} values)":
        "Belohnungsbereiche: deine eigene Kalibrierung in config.toml ({count} Werte)",
    "Detection failed": "Erkennung fehlgeschlagen",
    "Could not query X11 windows:\n{error}":
        "Die X11-Fenster ließen sich nicht abfragen:\n{error}",
    "No viewable windows found.": "Keine sichtbaren Fenster gefunden.",
    "Not a key name": "Kein Tastenname",
    "A piece your collection still needs": "Ein Teil, das deiner Sammlung noch fehlt",
    "Missing from a set you have not mastered yet, against a duplicate or a piece of a set you already mastered. Lines above this one weigh every reward, lines below it tell the two kinds apart as before.":
        "Fehlt in einem Set, das du noch nicht gemeistert hast, im Unterschied zu einem Duplikat oder einem Teil eines schon gemeisterten Sets. Zeilen darüber gewichten jede Belohnung, Zeilen darunter unterscheiden die beiden Arten wie bisher.",
    "Hard to get any other way": "Anders schwer zu bekommen",
    "Few or no relics left that drop it, and you hold few or none.":
        "Nur noch wenige oder keine Relikte geben es her, und du hast wenige oder keines.",
    "Taking it leaves the set with nothing missing.":
        "Nimmst du es, fehlt dem Set nichts mehr.",
    "How far the set already is": "Wie weit das Set schon ist",
    "More pieces of its set in hand beats fewer.":
        "Mehr Teile des Sets im Besitz zählen mehr als weniger.",
    "Item type": "Art des Gegenstands",
    "Warframe, weapon and so on, by the numbers below.":
        "Warframe, Waffe und so weiter, nach den Zahlen unten.",
    "Smaller set": "Kleineres Set",
    "Fewer pieces to collect for the same progress.":
        "Weniger Teile zu sammeln für denselben Fortschritt.",
    "Fewer relics drop it": "Weniger Relikte geben es her",
    "Harder to come back for later.": "Später schwerer zu bekommen.",
    "Rarer drop": "Seltenerer Fund",
    "Rare before uncommon before common.": "Selten vor ungewöhnlich vor gewöhnlich.",
    "More ducats": "Mehr Dukaten",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set (duplicates, pieces of a mastered set); above it for every reward.":
        "Unter „Ein Teil, das deiner Sammlung noch fehlt“ nur für Belohnungen, die keinem Set etwas bringen (Duplikate, Teile eines gemeisterten Sets); darüber für jede Belohnung.",
    "More platinum": "Mehr Platinum",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set; above it for every reward. A price counts once it is known, so the recommendation can still change a moment after the reading. Needs \"Look up platinum prices for the reward screen\".":
        "Unter „Ein Teil, das deiner Sammlung noch fehlt“ nur für Belohnungen, die keinem Set etwas bringen; darüber für jede Belohnung. Ein Preis zählt, sobald er bekannt ist, deshalb kann sich die Empfehlung kurz nach dem Lesen noch ändern. Braucht „Platinum-Preise für den Belohnungsbildschirm nachschlagen“.",
    "Platinum prices": "Platinum-Preise",
    "Look up platinum prices for the reward screen":
        "Platinum-Preise für den Belohnungsbildschirm nachschlagen",
    "Order of the recommendation": "Reihenfolge der Empfehlung",
    "When the Rewards page compares two options, the first line of this list that tells them apart decides. Line 1 matters most. Forma is always last.":
        "Vergleicht die Seite Belohnungen zwei Möglichkeiten, entscheidet die erste Zeile dieser Liste, die sie unterscheidet. Zeile 1 zählt am meisten. Forma steht immer zuletzt.",
    "Matters more": "Zählt mehr",
    "Matters less": "Zählt weniger",
    "Item type: 1 comes first. The same number means the same weight. A type that is not listed counts as Anything else.":
        "Art des Gegenstands: 1 kommt zuerst. Gleiche Zahl heißt gleiches Gewicht. Eine nicht aufgeführte Art zählt als Alles andere.",
    "Anything else": "Alles andere",
    "Reset to default": "Auf Standard zurücksetzen",
    "Quick missions": "Schnelle Missionen",
    "The Fissures page marks these mission types in green: short runs, ten reactant and out. Void Storms never count as quick.":
        "Die Seite Risse markiert diese Missionsarten grün: kurze Läufe, 10 Reaktant und raus. Void-Stürme zählen nie als schnell.",
    "Delete my inventory...": "Mein Inventar löschen...",
    "Delete everything...": "Alles löschen...",
    "Delete your inventory?": "Dein Inventar löschen?",
    "Delete my inventory": "Mein Inventar löschen",
    "Nothing deleted": "Nichts gelöscht",
    "The inventory could not be deleted:\n{error}":
        "Das Inventar ließ sich nicht löschen:\n{error}",
    "There was nothing to back up.": "Es gab nichts zu sichern.",
    "The backup is in the trash as {name}. To use it, drag it out of the trash into your home folder first.":
        "Die Sicherung liegt als {name} im Papierkorb. Um sie zu benutzen, ziehe sie zuerst aus dem Papierkorb in deinen persönlichen Ordner.",
    "The trash was not available; the backup is at\n{path}":
        "Der Papierkorb war nicht verfügbar; die Sicherung liegt unter\n{path}",
    "Inventory deleted": "Inventar gelöscht",
    'Deleted {holdings}, and {imports} import(s) from the history.\n\n{where}\n\nThe tracker starts again now.':
        'Gelöscht: {holdings}. Importe aus dem Verlauf: {imports}.\n\n{where}\n\nDas Programm startet jetzt neu.',
    "Update running": "Aktualisierung läuft",
    "The game data is being updated. Wait until it has finished, then delete.":
        "Die Spieldaten werden gerade aktualisiert. Warte, bis das fertig ist, und lösche dann.",
    "Delete everything?": "Alles löschen?",
    "Delete everything": "Alles löschen",
    "Not everything was deleted": "Nicht alles wurde gelöscht",
    "{error}\n\nThe tracker starts again now with what is left.":
        "{error}\n\nDas Programm startet jetzt mit dem neu, was übrig ist.",
    "How the tracker looks, the game data behind the recommendations, how a reward screen is captured and what counts as a quick fissure. First-time steps are on the Setup page.":
        "Wie das Programm aussieht, welche Spieldaten hinter den Empfehlungen stehen, wie ein Belohnungsbildschirm aufgenommen wird und was als schneller Riss zählt. Die ersten Schritte stehen auf der Seite Einrichtung.",
    "{source}   ·   Version {number}   ·   {build}   ·   {time}":
        "{source}   ·   Version {number}   ·   {build}   ·   {time}",
    "What's new": "Was ist neu",
    "Appearance": "Darstellung",
    "Capture": "Aufnahme",
    "Reset": "Zurücksetzen",
    "Theme": "Design",
    "Text size": "Textgröße",
    "{size} pt": "{size} pt",
    "Dismissed readings": "Verworfene Lesungen",
    "Forget all": "Alle vergessen",
    "Ask about these readings again on the next import.":
        "Beim nächsten Import wieder nach diesen Lesungen fragen.",
    "The database could not be read — use Update now below to rebuild it.":
        "Die Datenbank ließ sich nicht lesen — baue sie unten mit „Jetzt aktualisieren“ neu auf.",
    "{count} reading(s) dismissed during past imports":
        "Bei früheren Importen verworfene Lesungen: {count}",
    "none yet": "noch keine",
    "Dismissals cleared": "Verworfenes vergessen",
    "Forgot {count} dismissed reading(s). The next import will ask about them again.":
        "Vergessene verworfene Lesungen: {count}. Der nächste Import fragt wieder danach.",
    "config: {path}": "Konfiguration: {path}",
    "Reference data": "Spieldaten",
    "Checking...": "Wird geprüft...",
    "Update the reference data by itself, once a day":
        "Spieldaten einmal am Tag von selbst aktualisieren",
    "Update now": "Jetzt aktualisieren",
    "Force re-download": "Neu herunterladen erzwingen",
    "Manifests unchanged ({count} in index) — nothing to download.":
        "Spieldateien unverändert ({count} im Verzeichnis) — nichts herunterzuladen.",
    "Automatic (from the game's log)": "Automatisch (aus dem Spiel-Log)",
    "{language} (not tried on a real game)": "{language} (nicht an einem echten Spiel ausprobiert)",
    "Game language": "Spielsprache",
    "The game is set to": "Das Spiel steht auf",
    "This decides how the reward screen is read and how its rewards are named, not the language of the tracker's own texts. It applies to the next reading. The names of another language come with the next game data update.":
        "Davon hängt ab, wie der Belohnungsbildschirm gelesen wird und wie seine Belohnungen heißen, nicht die Sprache der Oberfläche. Gilt ab der nächsten Lesung. Die Namen einer anderen Sprache kommen mit der nächsten Aktualisierung der Spieldaten.",
    "Interface language": "Oberflächensprache",
    "The tracker is in": "Die Oberfläche ist auf",
    "Automatic (the system's language)": "Automatisch (Systemsprache)",
    "{language} (translated by machine, not proofread)":
        "{language} (maschinell übersetzt, nicht Korrektur gelesen)",
    "This decides the language of the tracker's own window, overlay and messages; the names of things in the game follow the game language below. It is read when the tracker starts.":
        "Davon hängt die Sprache von Fenster, Overlay und Meldungen ab; die Namen der Dinge im Spiel richten sich nach der Spielsprache darunter. Sie wird beim Programmstart gelesen.",
    "Restart now": "Jetzt neu starten",
    "After a restart the tracker is in {language}.":
        "Nach einem Neustart ist die Oberfläche auf {language}.",
    "The game data is being updated. Wait until it has finished, then restart.":
        "Die Spieldaten werden gerade aktualisiert. Warte, bis das fertig ist, und starte dann neu.",
    "Restart the tracker?": "Programm neu starten?",
    "What the Import page has read and not yet written is lost.":
        "Was die Seite Import gelesen und noch nicht gespeichert hat, geht verloren.",
    "Restart": "Neu starten",
    "the answer is larger than {limit} bytes":
        "die Antwort ist größer als {limit} Bytes",
    "set by the variable {name}, which wins over the setting":
        "durch die Variable {name} vorgegeben, die vor der Einstellung gilt",
    "chosen in Settings": "in den Einstellungen gewählt",
    "the system's language": "Sprache des Systems",
    "default, the system's language is none the tracker has":
        "Standard, die Sprache des Systems hat das Programm nicht",
    "Downloading {count} manifest(s)...":
        "Spieldateien werden heruntergeladen: {count}...",
    "In use: {language}.": "In Gebrauch: {language}.",
    "Program updates": "Programm-Updates",
    "Look for a new version of the tool by itself, once a day":
        "Einmal am Tag von selbst nach einer neuen Version des Programms sehen",
    "This asks GitHub, where the tool is published, for the number of the newest release - one request, nothing is sent about you, nothing is downloaded or installed. When there is a newer one, a notice with a link appears at the top of the window.":
        "Dafür wird GitHub, wo das Programm veröffentlicht ist, nach der Nummer der neuesten Version gefragt - eine einzige Anfrage, über dich wird nichts gesendet, nichts wird heruntergeladen oder installiert. Gibt es eine neuere, erscheint oben im Fenster ein Hinweis mit Link.",
    "Check for updates": "Nach Updates suchen",
    "Could not start a check.": "Die Suche ließ sich nicht starten.",
    "Version {version} is available (you have {current}). See the notice at the top of the window.":
        "Version {version} ist da (du hast {current}). Siehe den Hinweis oben im Fenster.",
    "You are up to date: {version}.": "Du bist auf dem neuesten Stand: {version}.",
    "Could not check: {message}.": "Suche fehlgeschlagen: {message}.",
    "Detect...": "Erkennen...",
    "{language} NAMES NOT UPDATED: {error}":
        "{language} NAMEN NICHT AKTUALISIERT: {error}",
    "Calibrate reward regions...": "Belohnungsbereiche kalibrieren...",
    "One dragged box on a screenshot of a reward screen, and the Rewards page knows where to look — with a test that reads the names back before you trust it.":
        "1 gezogener Rahmen auf dem Bildschirmfoto eines Belohnungsbildschirms, und die Seite Belohnungen weiß, wo sie hinsehen muss — mit einem Test, der die Namen zurückliest, bevor du dich darauf verlässt.",
    "Show the recommendation as a desktop notification":
        "Empfehlung als Desktop-Benachrichtigung anzeigen",
    "Save capture settings": "Aufnahme-Einstellungen speichern",
    "Building database...": "Datenbank wird gebaut...",
    "Reward pictures": "Belohnungsbilder",
    "Keep a picture of every reward screen":
        "Von jedem Belohnungsbildschirm ein Bild behalten",
    "Folder": "Ordner",
    "Choose folder...": "Ordner wählen...",
    "Open folder": "Ordner öffnen",
    "never": "nie",
    " days": " Tage",
    "Applying vault status from DE's drop tables...":
        "Tresor-Status wird aus den Drop-Tabellen von DE übernommen...",
    "One picture per reading, one folder per day, about 1.3 MB each at 4K. The pictures show the whole game window, so your squad's names are on them. Use them to look back at what was on the screen, or to measure the reading regions. Old day folders are moved to the trash when the program starts, but only those that hold nothing except these pictures.":
        "Ein Bild pro Lesung, ein Ordner pro Tag, bei 4K etwa 1,3 MB je Bild. Die Bilder zeigen das ganze Spielfenster, also auch die Namen deines Teams. Damit siehst du später nach, was auf dem Bildschirm stand, oder misst die Lesebereiche aus. Alte Tagesordner wandern beim Programmstart in den Papierkorb, aber nur solche, die nichts außer diesen Bildern enthalten.",
    "No folder chosen": "Kein Ordner gewählt",
    "Folder for the reward pictures": "Ordner für die Belohnungsbilder",
    "Could not open": "Öffnen nicht möglich",
    "VAULT STATUS NOT UPDATED: {error}": "TRESOR-STATUS NICHT AKTUALISIERT: {error}",
    "No reference data yet, or it could not be read. Update now will fetch and rebuild it.":
        "Noch keine Spieldaten, oder sie ließen sich nicht lesen. „Jetzt aktualisieren“ holt sie und baut sie neu auf.",
    "Reference data has never been downloaded. Click \"Update now\" to fetch the game's item and relic data before using the tool.":
        "Die Spieldaten wurden noch nie heruntergeladen. Klicke auf „Jetzt aktualisieren“, um die Gegenstands- und Reliktdaten des Spiels zu holen, bevor du das Programm benutzt.",
    "Last updated {stamp} — {age}. That is older than the configured {days}-day reminder; consider updating.":
        "Zuletzt aktualisiert {stamp} — {age}. Das ist älter als die eingestellte Erinnerung von {days} Tagen; du solltest aktualisieren.",
    "  note: {note}": "  Hinweis: {note}",
    "The line turns into a reminder after {days} days.":
        "Nach {days} Tagen wird aus der Zeile eine Erinnerung.",
    "The tool updates it by itself once a day.":
        "Das Programm aktualisiert sie einmal am Tag von selbst.",
    "Last updated {stamp} — {age}.": "Zuletzt aktualisiert {stamp} — {age}.",
    "Vault status refreshed {age}.": "Tresor-Status {age} aktualisiert.",
    "No database built yet.": "Noch keine Datenbank gebaut.",
    "automatic": "automatisch",
    "button": "Knopf",
    "forced re-download": "erzwungener Neu-Download",
    "Updates itself once a day, but only after the first download: that one is the button's.":
        "Aktualisiert sich einmal am Tag von selbst, aber erst nach dem ersten Herunterladen: Das startet nur der Knopf.",
    "Updates itself once a day; the next check is due now.":
        "Aktualisiert sich einmal am Tag von selbst; die nächste Prüfung ist jetzt fällig.",
    "Updates itself once a day; the next check comes after {time}.":
        "Aktualisiert sich einmal am Tag von selbst; die nächste Prüfung kommt nach {time}.",
    "Updating by itself is off.": "Das Aktualisieren von selbst ist aus.",
    "Last run {time} ({how}): {detail}": "Letzter Lauf {time} ({how}): {detail}",
    "The automatic update of {time} failed: {detail}.":
        "Die automatische Aktualisierung vom {time} ist fehlgeschlagen: {detail}.",
    "It tries again after {time}.": "Neuer Versuch nach {time}.",
    "new": "neu",
    "OK": "OK",
    "Uncheck all": "Alle abwählen",
    "Check all": "Alle auswählen",
    "Mark as mastered": "Als gemeistert markieren",
    "Mastery from your profile": "Meisterschaft aus deinem Profil",
    "{added} new — {total} mastered in total":
        "{added} neu — insgesamt {total} gemeistert",
    "Warframe’s profile records the affinity earned on every item the account has levelled, whether or not it is still owned — which is why this finds what a scan of the inventory cannot. The profile lists {total} item(s) at their rank cap. {already} of those are already marked here, so {added} would be added. {short} more have not reached their cap yet and are left alone.\n\nMastery cannot be un-set by a later scan, so it is worth a look before writing.":
        "Das Warframe-Profil führt zu jedem Gegenstand, den der Account gelevelt hat, die verdiente Affinität, ob er noch im Besitz ist oder nicht — deshalb findet sich hier, was ein Scan des Inventars nicht sehen kann. Gegenstände auf Höchstrang laut Profil: {total}. Davon hier schon markiert: {already}; neu dazu kämen: {added}. Noch nicht auf Höchstrang (bleiben unberührt): {short}.\n\nMeisterschaft lässt sich durch einen späteren Scan nicht zurücknehmen, deshalb lohnt ein Blick vor dem Schreiben.",
    "Item": "Gegenstand",
    "Affinity earned": "Verdiente Affinität",
    "{held} stored, {missing} still to fetch. They come from Warframe's own content host, one every tenth of a second, and only for things you hold — about {minutes} minute(s).":
        "{held} gespeichert, {missing} noch zu holen. Sie kommen vom Inhaltsserver von Warframe, eines je Zehntelsekunde, und nur für Dinge, die du hast — etwa {minutes} Min.",
    "{held} stored, nothing missing. Pictures are fetched only for things you did not hold before.":
        "{held} gespeichert, nichts fehlt. Geholt werden Bilder nur für Dinge, die du vorher nicht hattest.",
    "No pictures yet. Import an inventory first — pictures are fetched for what you hold, not for the whole game.":
        "Noch keine Bilder. Importiere zuerst ein Inventar — Bilder werden für das geholt, was du hast, nicht für das ganze Spiel.",
    "Automatic fetching is off.": "Das Holen von selbst ist aus.",
    "Next automatic run: after {time}, and after the next import":
        "Nächster Lauf von selbst: nach {time}, und nach dem nächsten Import",
    "Fetching pictures...": "Bilder werden geholt...",
    "Last run just now: {message}.": "Letzter Lauf gerade eben: {message}.",
    "Open the Inventory to see them.": "Öffne die Sammlung, um sie zu sehen.",
    "after an import": "nach einem Import",
    "reload": "Neuladen",
    "Item pictures": "Bilder der Gegenstände",
    "Fetch missing pictures by themselves": "Fehlende Bilder von selbst holen",
    "Fetch missing pictures now": "Fehlende Bilder jetzt holen",
    "Review...": "Ansehen...",
    "Find your id once: log in at warframe.com, press F12, open Storage (Firefox) or Application (Chrome), then Cookies, https://www.warframe.com, select the cookie \"user-info\" and copy \"user_id\" from its parsed value into the field above. If the server ever refuses the tool, copy the address, open it in your browser, save the page as a file and load it here.":
        "Deine ID findest du einmalig so: Melde dich auf warframe.com an, drücke F12, öffne Speicher (Firefox: Storage) oder Application (Chrome), dann Cookies, https://www.warframe.com, wähle das Cookie „user-info“ und kopiere „user_id“ aus seinem ausgewerteten Wert in das Feld oben. Weist der Server das Programm einmal ab, kopiere die Adresse, öffne sie im Browser, speichere die Seite als Datei und lade sie hier.",
    "Not fetched yet.": "Noch nicht geholt.",
    "no answer": "keine Antwort",
    "Last fetch {time} ({how}): {code} — {detail}":
        "Letzter Abruf {time} ({how}): {code} — {detail}",
    "Kept copy: {path}": "Gespeicherte Kopie: {path}",
    "Enter your account id to fetch automatically.":
        "Trage deine Account-ID ein, damit von selbst geholt wird.",
    "Next automatic fetch: after {time}": "Nächster Abruf von selbst: nach {time}",
    "{count} requests in the last 24 hours. Many requests in a short time have already made Warframe's server lock an address out of the game's login. Wait before fetching again.":
        "{count} Anfragen in den letzten 24 Stunden. Viele Anfragen in kurzer Zeit haben schon dazu geführt, dass der Warframe-Server eine Adresse vom Login des Spiels ausgesperrt hat. Warte, bevor du erneut abrufst.",
    "Fetching your profile...": "Dein Profil wird geholt...",
    "Enter a valid account id first (24 hex characters).":
        "Trage zuerst eine gültige Account-ID ein (24 Hexzeichen).",
    "Enter your account id first.": "Trage zuerst deine Account-ID ein.",
    "That is not an account id: it has 24 characters, only the digits 0 to 9 and the letters a to f.":
        "Das ist keine Account-ID: Sie hat 24 Zeichen, nur die Ziffern 0 bis 9 und die Buchstaben a bis f.",
    "Address copied. Open it in a browser, save what it shows as a file, then load that file here.":
        "Adresse kopiert. Öffne sie im Browser, speichere, was er zeigt, als Datei und lade diese Datei dann hier.",
    "The profile page you saved": "Die gespeicherte Profilseite",
    "Profile data (*.json *.txt *.html);;All files (*)":
        "Profildaten (*.json *.txt *.html);;Alle Dateien (*)",
    "{count} item(s) in the profile, nothing new — {already} already marked, {short} not yet at their rank cap.":
        "Gegenstände im Profil: {count}, nichts Neues — {already} schon markiert, {short} noch nicht auf Höchstrang.",
    "{done} of {total} tracked items are marked as mastered.":
        "{done} von {total} erfassten Gegenständen sind als gemeistert markiert.",
    "Mastery from your Warframe profile": "Meisterschaft aus deinem Warframe-Profil",
    "Account id — 24 hex characters": "ID, 24 Hexzeichen",
    "Copy address": "Adresse kopieren",
    "Load saved profile...": "Gespeichertes Profil laden...",
    "Fetch my profile once a day": "Mein Profil einmal am Tag holen",
    "Fetch my profile now": "Mein Profil jetzt holen",
    "the result could not be recorded: {error}":
        "das Ergebnis ließ sich nicht festhalten: {error}",
    "the answer could not be recorded: {error}":
        "die Antwort ließ sich nicht festhalten: {error}",
    "XTranslateCoordinates failed for window 0x{window}":
        "XTranslateCoordinates für Fenster 0x{window} fehlgeschlagen",
    "XQueryPointer failed": "XQueryPointer fehlgeschlagen",
    "cannot open X display (is DISPLAY set?)":
        "X-Display lässt sich nicht öffnen (ist DISPLAY gesetzt?)",
    "XGetImage failed for window 0x{window} at {x},{y} {width}x{height} (window is {full_width}x{full_height})":
        "XGetImage für Fenster 0x{window} bei {x},{y} {width}x{height} fehlgeschlagen (Fenster ist {full_width}x{full_height})",
    "That backup is damaged: entry {position} of '{key}' is incomplete or has a value of the wrong kind.":
        "Die Sicherung ist beschädigt: Eintrag {position} von '{key}' ist unvollständig oder hat einen Wert der falschen Art.",
    "That backup is damaged: '{key}' holds something that is not a name.":
        "Die Sicherung ist beschädigt: '{key}' enthält etwas, das kein Name ist.",
    "Could not read that file: {error}": "Die Datei ließ sich nicht lesen: {error}",
    "That file is not a backup written by this tool.":
        "Die Datei ist keine Sicherung dieses Programms.",
    "That file is larger than {size} MB, which no backup of this tool is.":
        "Die Datei ist größer als {size} MB, das ist keine Sicherung dieses Programms.",
    "The database did not take the backup: {error}":
        "Die Datenbank hat die Sicherung nicht angenommen: {error}",
    "That backup is damaged: '{key}' is not a list.":
        "Die Sicherung ist beschädigt: '{key}' ist keine Liste.",
    "That JSON is not an inventory backup.": "Dieses JSON ist keine Inventar-Sicherung.",
    "That backup is damaged: its format is not a number.":
        "Die Sicherung ist beschädigt: Ihr Format ist keine Zahl.",
    "That backup is format {version} and this build reads {format}. Update the tool rather than restoring it half-read.":
        "Die Sicherung hat Format {version}, diese Version liest {format}. Aktualisiere das Programm, statt sie halb gelesen wiederherzustellen.",
    "{filename} not available — its names cannot be dismissed":
        "{filename} fehlt — seine Namen lassen sich nicht verwerfen",
    "items": "Gegenstände",
    "parts": "Teile",
    "relics": "Relikte",
    "rewards": "Belohnungen",
    "textures": "Texturen",
    "mods": "Mods",
    "arcanes": "Arkana",
    "{count} component blueprints registered as aliases of their component":
        "{count} Komponenten-Blaupausen als Zweitname ihrer Komponente eingetragen",
    "{count} items built from a single blueprint got that blueprint registered as their one part":
        "{count} Gegenstände aus einer einzigen Blaupause haben diese als ihr 1 Teil bekommen",
    "{count} recipes produced an item with no resolvable name (e.g. {examples})":
        "{count} Rezepte ergeben einen Gegenstand ohne auflösbaren Namen (z. B. {examples})",
    "{count} non-set relic rewards added (Forma and friends — Forma alone drops from 2180 relics)":
        "{count} Relikt-Belohnungen außerhalb von Sets ergänzt (Forma und Co. — allein Forma fällt aus 2.180 Relikten)",
    "{count} reward targets did not resolve to a known part; most common: {examples}":
        "{count} Belohnungsziele ließen sich keinem bekannten Teil zuordnen; am häufigsten: {examples}",
    "{language} names: manifests unchanged.":
        "{language} Namen: Spieldateien unverändert.",
    "{language} names: downloading {count} manifest(s)...":
        "{language} Namen: Spieldateien werden heruntergeladen: {count}...",
    "{count} fetched": "{count} geholt",
    "{count} missing on the server": "{count} fehlen auf dem Server",
    "{count} could not be read": "{count} nicht lesbar",
    "{line}; stopped: {reason}": "{line}; abgebrochen: {reason}",
    "{line}; stopped by you": "{line}; von dir gestoppt",
    "updated": "aktualisiert",
    "manifests unchanged": "Spieldateien unverändert",
    "{count} manifest downloaded": "{count} Spieldatei heruntergeladen",
    "{count} manifests downloaded": "{count} Spieldateien heruntergeladen",
    "{head}, vault status refreshed": "{head}, Tresor-Status aktualisiert",
    "the page has no section {missing} - it is not the drop-table page this reads (sections found: {found})":
        "die Seite hat keinen Abschnitt {missing} - sie ist nicht die Drop-Tabellen-Seite, die hier gelesen wird (gefundene Abschnitte: {found})",
    "none": "keine",
    "the {section} section lists no relic - its table layout has changed":
        "der Abschnitt {section} nennt kein Relikt - der Aufbau seiner Tabelle hat sich geändert",
    "no reward table names a single relic - the table layout has changed or the page is incomplete":
        "keine Belohnungstabelle nennt auch nur ein Relikt - der Tabellenaufbau hat sich geändert oder die Seite ist unvollständig",
    "the database holds no relics yet - run a full update first":
        "die Datenbank enthält noch keine Relikte - führe zuerst eine vollständige Aktualisierung aus",
    "none of the {count} relics the page drops is in the database (e.g. {examples})":
        "keines der {count} Relikte, die laut Seite fallen, steht in der Datenbank (z. B. {examples})",
    "every one of the {count} relic names in the database would be available - that is not a drop table, refusing to write it":
        "alle {count} Reliktnamen der Datenbank wären verfügbar - das ist keine Drop-Tabelle, sie wird nicht übernommen",
    "{count} relic(s) drop according to the page but are not in the database yet - a full update loads them: {names}":
        "{count} Relikt(e) fallen laut Seite, stehen aber noch nicht in der Datenbank - eine vollständige Aktualisierung lädt sie: {names}",
    "{count} dropping relic(s) have no contents table on the page: {names}":
        "{count} fallende(s) Relikt(e) ohne Inhaltstabelle auf der Seite: {names}",
    "{count} relic name(s) in the database appear nowhere on the page and count as vaulted":
        "{count} Reliktname(n) der Datenbank kommen auf der Seite nirgends vor und gelten als im Tresor",
    "the page carries no 'Last Update' line; its date is unknown":
        "die Seite hat keine Zeile „Last Update“; ihr Datum ist unbekannt",
    "vault status left as it was (last refreshed {time} UTC)":
        "Tresor-Status unverändert (zuletzt aktualisiert {time} UTC)",
    "vault status left as it was (never refreshed)":
        "Tresor-Status unverändert (nie aktualisiert)",
    "sources.droptables_url is not set in {path}":
        "sources.droptables_url ist in {path} nicht gesetzt",
    "there is no database at {path} yet - run a full update":
        "unter {path} gibt es noch keine Datenbank - führe eine vollständige Aktualisierung aus",
    "download of {url} failed: {error}":
        "Herunterladen von {url} fehlgeschlagen: {error}",
    "the refused page is kept as {path}": "die abgewiesene Seite liegt unter {path}",
    "the refused page ({size} bytes) is too large to be kept":
        "die abgewiesene Seite ({size} Bytes) ist zu groß, um sie zu behalten",
    "drop tables kept at {path} (page dated {date})":
        "Drop-Tabellen unter {path} gespeichert (Stand der Seite {date})",
    "drop tables kept at {path}": "Drop-Tabellen unter {path} gespeichert",
    "the system's language, {why}": "die Sprache des Systems, {why}",
    "default, {why}": "Standard, {why}",
    "set in Settings": "in den Einstellungen gewählt",
    "the game log cannot be read": "das Log des Spiels lässt sich nicht lesen",
    "the game log names no language": "das Log des Spiels nennt keine Sprache",
    "default, the game log names {code}, which the tracker does not know":
        "Standard, das Log des Spiels nennt {code}, was das Programm nicht kennt",
    "from the game log": "aus dem Log des Spiels",
    "ENGLISH": "ENGLISCHE",
    "GERMAN": "DEUTSCHE",
    "FRENCH": "FRANZÖSISCHE",
    "SPANISH": "SPANISCHE",
    "ITALIAN": "ITALIENISCHE",
    "PORTUGUESE": "PORTUGIESISCHE",
    "POLISH": "POLNISCHE",
    "TURKISH": "TÜRKISCHE",
    "no OCR backend: 'tesseract' is missing ({hint})":
        "kein OCR-Backend: 'tesseract' fehlt ({hint})",
    "no OCR backend: install 'tesseract' and 'tesseract-data-eng', optionally 'tesserocr' for the faster in-process API":
        "kein OCR-Backend: installiere 'tesseract' und 'tesseract-data-eng', wahlweise 'tesserocr' für die schnellere Schnittstelle im Prozess",
    "no answer recorded": "keine Antwort festgehalten",
    "the server's copy is no newer than the one kept (from {time} UTC)":
        "die Kopie des Servers ist nicht neuer als die gespeicherte (von {time} UTC)",
    "HTTP 200, but {reason}": "HTTP 200, aber: {reason}",
    "HTTP 200, but could not save it: {error}":
        "HTTP 200, ließ sich aber nicht speichern: {error}",
    "nothing new — {already} already marked, {short} not yet at their rank cap":
        "nichts Neues — {already} schon markiert, {short} noch nicht auf Höchstrang",
    "{count} item(s) reached their rank cap — review them before they are marked":
        "Auf Höchstrang angekommen: {count} — sieh sie an, bevor sie markiert werden",
    "{count} newly mastered: {names}": "{count} neu gemeistert: {names}",
    "{names} (+{more} more)": "{names} (+{more} weitere)",
    "{message}; server copy from {time} UTC":
        "{message}; Kopie des Servers von {time} UTC",
    "That file is larger than {size} MB, which a profile is not.":
        "Die Datei ist größer als {size} MB, das ist kein Profil.",
    "That file is not the profile JSON.": "Die Datei ist nicht das Profil-JSON.",
    "That file": "Die Datei",
    "The answer": "Die Antwort",
    "{source} is empty. The profile address answers with nothing when given a player name instead of an account id — check the id.":
        "{source} ist leer. Die Profiladresse antwortet mit nichts, wenn sie statt einer Account-ID einen Spielernamen bekommt — prüfe die ID.",
    "{source} is not the profile JSON. Open the address in a browser and save the page it shows, not a screenshot of it.":
        "{source} ist nicht das Profil-JSON. Öffne die Adresse im Browser und speichere die angezeigte Seite, nicht ein Bildschirmfoto davon.",
    "{source} has no XPInfo section. It may be a different Warframe endpoint, or the profile may be private.":
        "{source} hat keinen Abschnitt XPInfo. Es kann ein anderer Warframe-Endpunkt sein, oder das Profil ist privat.",
    "The profile carries no levelling history.":
        "Das Profil enthält keinen Levelverlauf.",
    "no release is published yet": "es ist noch keine Version veröffentlicht",
    "version {version} is available": "Version {version} ist da",
    "up to date (latest release {version})":
        "auf dem neuesten Stand (neueste Version {version})",
    "the answer is not JSON": "die Antwort ist kein JSON",
    "the answer is not a release": "die Antwort ist keine Version",
    "the release has no version number as its tag":
        "die Version hat keine Versionsnummer als Tag",
    "the release has no web address of this project":
        "die Version hat keine Webadresse dieses Projekts",
    "unknown": "unbekannt",
    "Your parts, items, relics, mods, arcanes and mastery, with the import history and the dismissed readings. Settings, game data, prices and the riven history stay. A backup goes to the trash first, then the tracker starts again.":
        "Deine Teile, Gegenstände, Relikte, Mods, Arkana und die Meisterschaft, dazu der Importverlauf und die verworfenen Lesungen. Einstellungen, Spieldaten, Preise und der Riven-Verlauf bleiben. Zuerst geht eine Sicherung in den Papierkorb, dann startet das Programm neu.",
    "The inventory as above, the settings, the downloaded game data, the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the tracker starts again as on its first launch.":
        "Das Inventar wie oben, die Einstellungen, die heruntergeladenen Spieldaten, das gespeicherte Profil, die Logdateien, die Diagnoseberichte, Preise und der Riven-Verlauf. Die Dateien gehen in den Papierkorb, und das Programm startet wie beim ersten Mal.",
    "This deletes every part, item, relic, mod and arcane you own, all mastery, the import history and the dismissed readings.\n\nSettings, the downloaded game data, prices and the riven history stay.\n\nA backup of what is deleted goes to the trash first; \"Restore from a backup...\" on the Collection page, tab \"Add and correct\", reads it.\n\nThe tracker then starts again.":
        "Damit werden alle deine Teile, Gegenstände, Relikte, Mods und Arkana, die ganze Meisterschaft, der Importverlauf und die verworfenen Lesungen gelöscht.\n\nEinstellungen, heruntergeladene Spieldaten, Preise und der Riven-Verlauf bleiben.\n\nZuerst geht eine Sicherung des Gelöschten in den Papierkorb; „Aus Sicherung wiederherstellen...“ auf der Seite Sammlung, Reiter „Hinzufügen und korrigieren“, liest sie.\n\nDanach startet das Programm neu.",
    "This deletes your inventory and mastery, the import history, all settings (hotkey, reward regions, theme), the downloaded game data, the saved profile, the log files, the diagnostic reports, the prices and the riven history. The riven history cannot be downloaded again: the source only offers the current week.\n\nThe files go to the trash. Recordings and screenshots in your own folders stay, and so does the program itself.\n\nThe tracker then starts again as on its first launch.":
        "Damit werden dein Inventar und deine Meisterschaft, der Importverlauf, alle Einstellungen (Hotkey, Belohnungsbereiche, Design), die heruntergeladenen Spieldaten, das gespeicherte Profil, die Logdateien, die Diagnoseberichte, die Preise und der Riven-Verlauf gelöscht. Der Riven-Verlauf lässt sich nicht erneut herunterladen: Die Quelle liefert nur die aktuelle Woche.\n\nDie Dateien gehen in den Papierkorb. Aufnahmen und Bildschirmfotos in deinen eigenen Ordnern bleiben, ebenso das Programm selbst.\n\nDanach startet das Programm wie beim ersten Mal.",
    "Warframes": "Warframes",
    "Primary": "Primär",
    "Secondary": "Sekundär",
    "Melee": "Nahkampf",
    "Archwing": "Archwing",
    "Archgun": "Archgewehr",
    "Archmelee": "Archnahkampf",
    "Necramech": "Necramech",
    "Companion": "Begleiter",
    "Companion Weapon": "Begleiterwaffe",
    "Beast": "Bestie",
    # Import and inventory
    "accepted by the scan at {score} — Enter confirms, pick another only if the reading says otherwise":
        "vom Scan bei {score} angenommen — die Eingabetaste bestätigt, wähle nur etwas anderes, wenn der gelesene Text etwas anderes sagt",
    "{name} is already recognised on another tile — a second one is usually a skin named after it":
        "{name} ist schon auf einer anderen Kachel erkannt — eine zweite ist meist ein nach ihm benanntes Aussehen",
    "several names fit this reading equally well":
        "mehrere Namen passen gleich gut zu diesem Text",
    "the reading is too damaged to be sure":
        "der gelesene Text ist zu beschädigt, um sicher zu sein",
    "Record":
        "Aufnehmen",
    "Record one inventory tab at a time, scrolling slowly from top to bottom, or take a screenshot of each screen (on KDE Spectacle does both; the guide has the keys). The tabs to record are Warframes, Weapons, Companions (tick ONLY SELLABLE there), Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. Leave out the tab that shows everything: most of it is not tracked, and what resembles a tracked name there becomes a question in the review. Put the files of one import in a folder of their own. A tile seen several times is read several times, and the repetition corrects the reading.":
        "Nimm das Inventar Reiter für Reiter auf und scrolle dabei langsam von oben nach unten, oder mach von jeder Bildschirmseite ein Bildschirmfoto (unter KDE kann Spectacle beides; die Tasten stehen in der Anleitung). Aufgenommen werden die Reiter Warframes, Waffen, Begleiter (dort „NUR VERKÄUFLICH“ ankreuzen), Prime-Teile, Fahrzeuge, Archwing-Waffen, Necramechs und Relikte. Den Reiter, der alles zeigt, lässt du weg: Das meiste darin wird nicht erfasst, und was dort einem erfassten Namen ähnelt, wird zur Frage in der Prüfung. Lege die Dateien eines Imports in einen eigenen Ordner. Eine mehrfach gesehene Kachel wird mehrfach gelesen, und die Wiederholung berichtigt die Lesung.",
    "Scan":
        "Einlesen",
    "Reading a 4K recording takes a few minutes. Progress and a time estimate are shown throughout, and it can be cancelled without losing what was already read.":
        "Eine 4K-Aufnahme einzulesen dauert ein paar Minuten. Fortschritt und geschätzte Zeit werden laufend angezeigt, und du kannst abbrechen, ohne das schon Gelesene zu verlieren.",
    "Review":
        "Prüfen",
    "Uncertain readings are shown beside a picture of the tile they came from, grouped so each distinct reading is one decision rather than one per tile.":
        "Unsichere Lesungen stehen neben einem Bild der Kachel, von der sie stammen, und sind gruppiert: Jede verschiedene Lesung ist eine Entscheidung statt einer je Kachel.",
    "Nothing reaches the database until this step. The final table lists every change against what is currently recorded, and each row can be unticked.":
        "Bis zu diesem Schritt kommt nichts in die Datenbank. Die letzte Tabelle listet jede Änderung gegenüber dem Erfassten, und jede Zeile lässt sich abwählen.",
    "Choose recording...":
        "Aufnahme wählen...",
    "Every recording and screenshot in the folder, read as one import. One capture per category keeps cosmetics out of the scan, and cosmetics read as the Warframe they belong to are most of what ends up in the review queue.":
        "Alle Aufnahmen und Bildschirmfotos im Ordner, als ein Import gelesen. Eine Aufnahme je Kategorie hält Aussehen-Gegenstände aus dem Scan heraus, und Aussehen-Gegenstände, die als der zugehörige Warframe gelesen werden, sind das meiste, was in der Prüfung landet.",
    "No file selected.":
        "Keine Datei gewählt.",
    "Start scan":
        "Scan starten",
    "No recording has been applied yet — the inventory is empty or hand-entered.":
        "Noch keine Aufnahme übernommen — das Inventar ist leer oder von Hand eingetragen.",
    "Currently recorded from a recording: {parts} part(s) across {kinds} kind(s), {items} built item(s). Applying a new scan replaces these — a recording is a photo of the current state, not an addition to it.":
        "Derzeit aus einer Aufnahme erfasst: Teile: {parts}, verschiedene: {kinds}, gebaute Gegenstände: {items}. Ein neuer Scan ersetzt diese Zahlen — eine Aufnahme ist ein Bild des jetzigen Stands, keine Ergänzung dazu.",
    "These were read by an older version of the reader (revision {stored}, now {current}). Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Diese Zahlen hat eine ältere Version des Lesers gelesen (Revision {stored}, jetzt {current}). Vor allem die Stapelzahlen waren damals etwa so oft falsch wie richtig. Ein neuer Scan ersetzt sie.",
    "These were read by an older version of the reader. Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Diese Zahlen hat eine ältere Version des Lesers gelesen. Vor allem die Stapelzahlen waren damals etwa so oft falsch wie richtig. Ein neuer Scan ersetzt sie.",
    "Choose inventory recording":
        "Inventaraufnahme wählen",
    "Video files (*.mp4 *.mkv *.webm *.mov *.avi);;All files (*)":
        "Videodateien (*.mp4 *.mkv *.webm *.mov *.avi);;Alle Dateien (*)",
    "Choose a folder of captures":
        "Ordner mit Aufnahmen wählen",
    "Nothing to read":
        "Nichts zu lesen",
    "That folder holds no recordings or screenshots.\n\nLooked for: {suffixes}":
        "In diesem Ordner liegen weder Aufnahmen noch Bildschirmfotos.\n\nGesucht: {suffixes}",
    "Scanning...":
        "Liest ein...",
    "estimating…":
        "schätze…",
    "Cancel scan":
        "Scan abbrechen",
    "There are no item names to match tiles against, so this scan would read every tile and recognise none of them.\n\nOpen Setup, press Download game data, then scan.":
        "Es gibt keine Gegenstandsnamen, mit denen Kacheln verglichen werden könnten; dieser Scan würde jede Kachel lesen und keine erkennen.\n\nÖffne die Seite Einrichtung, drücke „Spieldaten herunterladen“ und starte dann den Scan.",
    "This game language cannot be read yet":
        "Diese Spielsprache kann noch nicht gelesen werden",
    "The game is set to {language}, and a recording of it cannot be read here yet:\n\n{problem}.":
        "Das Spiel ist auf {language} eingestellt, und eine Aufnahme davon kann hier noch nicht gelesen werden:\n\n{problem}.",
    "Scanning {path}":
        "Liest {path} ein",
    "{stage} — estimating…":
        "{stage} — schätze…",
    "{stage} — about {minutes} min left":
        "{stage} — noch etwa {minutes} Min.",
    "{stage} — about {seconds} s left":
        "{stage} — noch etwa {seconds} s",
    "Cancelling…":
        "Breche ab…",
    "stopping — the frame being read has to finish first":
        "halte an — das gerade gelesene Bild muss erst fertig werden",
    "Scan failed":
        "Scan fehlgeschlagen",
    "Could not open the review":
        "Die Prüfung konnte nicht geöffnet werden",
    "The scan finished but preparing the review failed:\n\n{error}\n\nThe scan itself is not lost — nothing has been written, and running it again after the fault is fixed will not cost anything else.":
        "Der Scan ist fertig, aber die Vorbereitung der Prüfung ist fehlgeschlagen:\n\n{error}\n\nDer Scan selbst ist nicht verloren — nichts wurde geschrieben, und ein neuer Lauf nach der Behebung des Fehlers kostet sonst nichts.",
    "No grid found":
        "Kein Raster gefunden",
    "Needs review":
        "Zu prüfen",
    "Accepted":
        "Angenommen",
    "Search a reading or a name":
        "Gelesenen Text oder Namen suchen",
    "Narrow the list to rows whose reading, answer or reason contains this text. The filter above still applies.":
        "Zeigt nur Zeilen, deren gelesener Text, Antwort oder Begründung diesen Text enthält. Der Filter darüber gilt weiter.",
    "↑↓ move  ·  Shift+↑↓ next/previous question  ·  Num 1-6 pick  ·  Num 0 ignore  ·  Num +/- or Ctrl+↑↓ count  ·  Enter next  ·  Esc back  ·  M type a name  ·  Space keep/drop  ·  click a tile to see where it came from":
        "↑↓ bewegen  ·  Umschalt+↑↓ nächste/vorige Frage  ·  Num 1-6 wählen  ·  Num 0 ignorieren  ·  Num +/- oder Strg+↑↓ Anzahl  ·  Eingabetaste weiter  ·  Esc zurück  ·  M Namen eintippen  ·  Leertaste behalten/verwerfen  ·  Klick auf eine Kachel zeigt ihre Herkunft",
    "Discard import":
        "Import verwerfen",
    "Throw this scan away. Nothing has been written yet.":
        "Verwirft diesen Scan. Geschrieben wurde noch nichts.",
    "Next question  (Enter)":
        "Nächste Frage  (Eingabetaste)",
    "Finish review":
        "Prüfung abschließen",
    "No tile in the recording could be read. Check that the capture shows the inventory screen and that the names are legible in it.":
        "Keine Kachel der Aufnahme konnte gelesen werden. Prüfe, ob die Aufnahme den Inventarbildschirm zeigt und die Namen darin lesbar sind.",
    "Nothing was recognised. {reason}":
        "Nichts erkannt. {reason}",
    "{sure} tile(s) read without a question, {asked} across {readings} reading(s) to answer. Every tile is in this list.":
        "Ohne Rückfrage gelesene Kacheln: {sure}. Zu beantworten: {asked} Kacheln, Lesungen: {readings}. Jede Kachel steht in dieser Liste.",
    "ignored":
        "ignoriert",
    "{left} question(s) left  ·  {rows} row(s) shown":
        "Offene Fragen: {left}  ·  angezeigte Zeilen: {rows}",
    "Every question answered  ·  {rows} row(s) shown":
        "Alle Fragen beantwortet  ·  angezeigte Zeilen: {rows}",
    "Choose again":
        "Neu auswählen",
    "Review anyway":
        "Trotzdem prüfen",
    "Discard this import?":
        "Diesen Import verwerfen?",
    "The scan and every decision made in the review will be thrown away. Nothing has been written to the database.":
        "Der Scan und alle Entscheidungen aus der Prüfung werden verworfen. In die Datenbank wurde nichts geschrieben.",
    "Unreviewed readings":
        "Ungeprüfte Lesungen",
    "This capture showed the following counts. Applying replaces the recorded count for each checked row with what was seen.":
        "Diese Aufnahme zeigte die folgenden Anzahlen. Beim Übernehmen ersetzt das Gesehene die erfasste Anzahl jeder angehakten Zeile.",
    "Apply":
        "Übernehmen",
    "Kind":
        "Art",
    "Name":
        "Name",
    "Currently recorded":
        "Bisher erfasst",
    "Write this":
        "Neu schreiben",
    "Write to database":
        "In die Datenbank schreiben",
    "Some typed names matched nothing":
        "Einige eingetippte Namen passen zu nichts",
    "These were typed by hand but do not match anything in the database, so they cannot be written:\n\n  {names}\n\nGo back and correct them, or leave them — everything else on this page is unaffected.":
        "Diese Namen wurden von Hand eingetippt, passen aber zu nichts in der Datenbank und können nicht geschrieben werden:\n\n  {names}\n\nGeh zurück und berichtige sie, oder lass sie — alles andere auf dieser Seite bleibt davon unberührt.",
    "{kind}, gone?{source}":
        "{kind}, weg?{source}",
    "{kind}, built":
        "{kind}, gebaut",
    "not mastered":
        "nicht gemeistert",
    "rank 30 seen":
        "Rang 30 gesehen",
    "Type a different number if the scan miscounted.":
        "Gib eine andere Zahl ein, wenn sich der Scan verzählt hat.",
    "{lowered} row(s) at the top would write 0 or less than is recorded ({gone} gone?, {built} built). Look at those first.":
        "Oben stehende Zeilen, die 0 oder weniger als erfasst schreiben würden: {lowered} (weg?: {gone}, gebaut: {built}). Sieh dir zuerst diese an.",
    "Rows marked \"gone?\" were recorded before and are absent from this capture. They are proposed as 0 and left unchecked: absence is weaker evidence than presence, since a category you did not capture looks exactly like one you sold. A part being built in the foundry is missing from every capture too: if you know it is there, leave the row unchecked. Rows from your own hand entries or relic picks are marked.":
        "Mit „weg?“ markierte Zeilen waren vorher erfasst und fehlen in dieser Aufnahme. Sie werden mit 0 vorgeschlagen und bleiben abgewählt: Fehlen ist ein schwächerer Beleg als Vorhandensein, denn eine nicht aufgenommene Kategorie sieht genau so aus wie eine verkaufte. Auch ein Teil, das gerade in der Schmiede verbaut wird, fehlt in jeder Aufnahme: Weißt du, dass es dort ist, lass die Zeile abgewählt. Zeilen aus deinen Handeinträgen oder Reliktwahlen sind gekennzeichnet.",
    " (by hand)":
        " (von Hand)",
    " (picked)":
        " (Reliktwahl)",
    " (test)":
        " (Test)",
    " (profile)":
        " (Profil)",
    "{category} parts":
        "{category}-Teile",
    "built {category} items":
        "gebaute {category}-Gegenstände",
    "Too few tiles to judge: {groups}. Nothing there is proposed as gone.":
        "Zu wenige Kacheln für ein Urteil: {groups}. Dort wird nichts als weg vorgeschlagen.",
    "{missing} of {total} recorded {group} are absent from this capture. If the recording did not reach the end of the tab, leave them unticked.":
        "In dieser Aufnahme fehlen {missing} von {total} erfassten Einträgen ({group}). Falls die Aufnahme nicht bis zum Ende des Reiters ging, lass sie abgewählt.",
    "{missing} of {total} recorded {group} ({share}) are absent from this capture — too many to be sales, so they are left alone. Capture that tab again if they really are gone.":
        "In dieser Aufnahme fehlen {missing} von {total} erfassten Einträgen ({group}, {share}) — zu viele, um Verkäufe zu sein, deshalb bleiben sie unberührt. Nimm den Reiter erneut auf, wenn sie wirklich weg sind.",
    "Import applied":
        "Import übernommen",
    "Wrote {written} record(s), {moved} of them a change.\n\nRecorded as import #{journal}. The Import page lists it with what it moved, and can take it back.":
        "Geschriebene Einträge: {written}, davon Änderungen: {moved}.\n\nAls Import #{journal} festgehalten. Die Seite Import zeigt, was er geändert hat, und kann ihn zurücknehmen.",
    "set mastered":
        "Set gemeistert",
    "Its recipe asks for {needed}, but the set is built and nothing else is built from it":
        "Das Rezept verlangt {needed}, aber das Set ist gebaut und nichts anderes wird daraus gebaut",
    "Its recipe asks for {needed}, but the set is mastered and nothing else is built from it":
        "Das Rezept verlangt {needed}, aber das Set ist gemeistert und nichts anderes wird daraus gebaut",
    "Its recipe asks for {needed}":
        "Das Rezept verlangt {needed}",
    "Inventory":
        "Inventar",
    "Progress":
        "Fortschritt",
    "Duplicates":
        "Doppelte",
    "Add and correct":
        "Hinzufügen und korrigieren",
    "Nothing tracked has parts or a finished copy recorded yet. Use Collection → Add and correct, or import a recording on the Import page.":
        "Von den erfassten Gegenständen hat noch keiner Teile oder ein fertiges Exemplar. Nutze Sammlung → Hinzufügen und korrigieren oder importiere eine Aufnahme auf der Seite Import.",
    "Parts held":
        "Teile vorhanden",
    "Built":
        "Gebaut",
    "Double-click a row to see what the set still needs, or click a heading to reorder the list.":
        "Doppelklick auf eine Zeile zeigt, was dem Set noch fehlt; Klick auf eine Überschrift sortiert die Liste um.",
    "These numbers were read by an older version":
        "Diese Zahlen hat eine ältere Version gelesen",
    "Stack counts in particular: a fixed piece of tile artwork used to be read as a count on things that do not stack, so a Warframe can appear here four times over. Re-import the recording to replace them — nothing else needs doing.":
        "Vor allem Stapelzahlen: Ein fester Teil der Kachelgrafik wurde früher bei Dingen, die sich nicht stapeln, als Anzahl gelesen, sodass ein Warframe hier 4-mal stehen kann. Importiere die Aufnahme neu, um die Zahlen zu ersetzen — sonst ist nichts zu tun.",
    "sets complete":
        "Sets vollständig",
    "sets partial":
        "Sets teilweise",
    "copies built":
        "gebaute Exemplare",
    "items touched":
        "Gegenstände erfasst",
    "Nothing recorded yet":
        "Noch nichts erfasst",
    "The inventory only knows what you tell it. The game shows what is in your pockets and never what you have already built, so a part you spent looks the same as one you never had. There are two ways to fill it in:\n\n1. Add entries by hand under Collection → Add and correct — quick for a handful of items you already know you have or have built.\n\n2. Record a screen capture of your inventory and read it in on the Import page — the way to capture everything at once, including duplicates and quantities.\n\nAn empty list here is not a bug: it means nothing has been recorded, not that you own nothing.":
        "Das Inventar weiß nur, was du ihm sagst. Das Spiel zeigt, was du in der Tasche hast, und nie, was du schon gebaut hast; ein verbautes Teil sieht deshalb aus wie eines, das du nie hattest. Es gibt zwei Wege, es zu füllen:\n\n1. Trage Einträge unter Sammlung → Hinzufügen und korrigieren von Hand ein — schnell für eine Handvoll Gegenstände, von denen du schon weißt, dass du sie hast oder gebaut hast.\n\n2. Nimm den Bildschirm mit deinem Inventar auf und lies die Aufnahme auf der Seite Import ein — so wird alles auf einmal erfasst, auch Doppelte und Anzahlen.\n\nEine leere Liste hier ist kein Fehler: Sie bedeutet, dass nichts erfasst ist, nicht, dass du nichts besitzt.",
    "Parts free to trade — extras worth ducats":
        "Frei handelbare Teile — Überschüsse, die Dukaten wert sind",
    "Duplicate built items — check before you sell":
        "Doppelt gebaute Gegenstände — vor dem Verkaufen prüfen",
    "No part is held beyond what its set needs.":
        "Kein Teil ist öfter vorhanden, als sein Set braucht.",
    "You have":
        "Du hast",
    "Kept back":
        "Behalten",
    "Spare":
        "Übrig",
    "Why":
        "Warum",
    "Ducats each":
        "Dukaten",
    "Sellable value":
        "Gesamt",
    "No duplicate built items recorded yet.":
        "Noch keine doppelt gebauten Gegenstände erfasst.",
    "{name} (needs {needed}x)":
        "{name} (braucht {needed}x)",
    "still needed for {names} — do not sell blindly":
        "noch gebraucht für {names} — nicht blind verkaufen",
    "not needed elsewhere — safe ducat fodder":
        "sonst nicht gebraucht — sicheres Dukatenfutter",
    "Verdict":
        "Urteil",
    "Add or update an entry":
        "Eintrag hinzufügen oder ändern",
    "Name, e.g. {part} or {relic}": "Name, z. B. {part} oder {relic}",
    "How many you hold in total, not how many to add":
        "Wie viele du insgesamt hast, nicht wie viele dazukommen",
    "How many you hold at this rank, not how many to add":
        "Wie viele du auf diesem Rang hast, nicht wie viele dazukommen",
    "Save as:":
        "Speichern als:",
    "Choose...":
        "Wählen...",
    "Built item":
        "Gebauter Gegenstand",
    "Type a part, a finished item or a relic; the form works out which. The number is the new total, not an addition: found a third Lith Q3 and holding two, enter 3. A count of 0 removes the entry. Built items are worth entering: the game cannot show you what you have already spent parts on. A relic without a refinement in brackets is taken as {intact} — write it as it reads on the tile, e.g. {relic}.":
        "Tippe ein Teil, einen fertigen Gegenstand oder ein Relikt ein; das Formular erkennt, was es ist. Die Zahl ist der neue Gesamtbestand, kein Zuschlag: Hast du ein drittes Lith Q3 gefunden und hattest 2, gib 3 ein. Eine Anzahl von 0 entfernt den Eintrag. Gebaute Gegenstände lohnt es einzutragen: Das Spiel kann dir nicht zeigen, wofür du Teile schon verbraucht hast. Ein Relikt ohne Verfeinerung in Klammern gilt als {intact} — schreib es so, wie es auf der Kachel steht, z. B. {relic}.",
    "Mastery":
        "Meisterschaft",
    "Item, e.g. Rhino Prime":
        "Gegenstand, z. B. Rhino Prime",
    "Mastery is kept when an item is sold, so an import can set this but never take it back. Anything levelled and sold before the first scan has to be entered here.":
        "Meisterschaft bleibt, wenn ein Gegenstand verkauft wird; ein Import kann sie deshalb setzen, aber nie zurücknehmen. Alles, was vor dem ersten Scan gelevelt und verkauft wurde, musst du hier eintragen.",
    "Mastery for items you levelled and sold is imported from your Warframe profile — on the Import page.":
        "Meisterschaft für gelevelte und verkaufte Gegenstände wird aus deinem Warframe-Profil importiert — auf der Seite Import.",
    "Recorded by source":
        "Erfasst nach Herkunft",
    "Remove everything from this source":
        "Alles aus dieser Herkunft entfernen",
    "Backup":
        "Sicherung",
    "Save a backup...":
        "Sicherung speichern...",
    "Restore from a backup...":
        "Aus Sicherung wiederherstellen...",
    "Parts, built items, mastery, relics, mods, arcanes and the readings you have dismissed — everything you put in, and nothing that can be rebuilt from the manifests. Restoring replaces what is recorded.":
        "Teile, gebaute Gegenstände, Meisterschaft, Relikte, Mods, Arkana und die verworfenen Lesungen — alles, was du eingetragen hast, und nichts, was sich aus den Spieldaten neu erzeugen lässt. Beim Wiederherstellen wird das Erfasste ersetzt.",
    "Save the inventory":
        "Inventar speichern",
    "Backup (*.json);;All files (*)":
        "Sicherung (*.json);;Alle Dateien (*)",
    "Could not write it: {error}":
        "Konnte nicht geschrieben werden: {error}",
    'Saved {holdings} and {dismissed} dismissed reading(s) to {path}.':
        'Gespeichert nach {path}. {holdings}. Verworfene Lesungen: {dismissed}.',
    "A backup written by this tool":
        "Eine von diesem Programm geschriebene Sicherung",
    "at an unknown time":
        "zu unbekannter Zeit",
    'Recorded now: {holdings}.':
        'Jetzt erfasst: {holdings}.',
    "This backup is from before mods and arcanes were kept; yours stay as they are.":
        "Diese Sicherung stammt aus der Zeit vor Mods und Arkana; deine bleiben, wie sie sind.",
    'In the backup: {holdings}, written {time}.':
        'In der Sicherung: {holdings}, geschrieben: {time}.',
    "Nothing was restored. {reason}":
        "Nichts wurde wiederhergestellt. {reason}",
    'Restored {holdings} and {dismissed} dismissed reading(s).':
        'Wiederhergestellt: {holdings}. Verworfene Lesungen: {dismissed}.',
    "Type the name of an item first.":
        "Gib zuerst den Namen eines Gegenstands ein.",
    "No item called {name}.":
        "Kein Gegenstand namens {name}.",
    "{name} is now mastered.":
        "{name} ist jetzt gemeistert.",
    "{name} is now not mastered.":
        "{name} ist jetzt nicht gemeistert.",
    "{done} of {total} tracked items.":
        "Gemeistert: {done} von {total} erfassten Gegenständen.",
    "From {source}.":
        "Aus {source}.",
    ("kind", "part"):
        "Teil",
    ("kind", "built item"):
        "gebauter Gegenstand",
    ("kind", "relic"):
        "Relikt",
    ("kind", "mod"):
        "Mod",
    ("kind", "arcane"):
        "Arkanum",
    "{name} is not counted: Forma, Kuva and the like are not inventory.":
        "{name} wird nicht gezählt: Forma, Kuva und Ähnliches gehören nicht zum Inventar.",
    "Did you mean: {names}?":
        "Meintest du: {names}?",
    "Enter a name first.":
        "Gib zuerst einen Namen ein.",
    "{name} is both a part and a built item. Choose which one under Save as.":
        "{name} ist sowohl ein Teil als auch ein gebauter Gegenstand. Wähle unter Speichern als, welches gemeint ist.",
    "Nothing called {name}.":
        "Nichts namens {name}.",
    "{label}: built x{count}":
        "{label}: gebaut x{count}",
    "On record: {label} ({kind}) — {held}. Save writes the number on the right, so use the arrow to add one.":
        "Erfasst: {label} ({kind}) — {held}. Speichern schreibt die Zahl rechts; mit dem Pfeil kommt also eines dazu.",
    'Remove everything listed as {where}?':
        'Alles mit der Herkunft {where} entfernen?',
    "Removed":
        "Entfernt",
    'Removed {holdings}.':
        'Entfernt: {holdings}.',
    "Nothing recorded yet.":
        "Noch nichts erfasst.",
    "read from a recording":
        "aus einer Aufnahme gelesen",
    "from your Warframe profile":
        "aus deinem Warframe-Profil",
    "recorded after a relic run":
        "nach einem Relikt-Lauf festgehalten",
    "entered by hand":
        "von Hand eingetragen",
    "read from a file":
        "aus einer Datei gelesen",
    "restored by an undo":
        "durch Zurücknehmen wiederhergestellt",
    "written by the self-test":
        "vom Selbsttest geschrieben",
    "Spare parts — {total} ducats from {copies} part(s) of {kinds} kind(s)":
        "Übrige Teile — {total} Dukaten, Teile: {copies}, verschiedene: {kinds}",
    "{total} part(s) across {rows} kind(s) — {where}":
        "Teile: {total}, verschiedene: {rows} — {where}",
    "{total} built item(s) across {rows} kind(s) — {where}":
        "Gebaute Gegenstände: {total}, verschiedene: {rows} — {where}",
    "{total} mod(s) and arcane(s) across {rows} kind(s) — {where}":
        "Mods und Arkana: {total}, verschiedene: {rows} — {where}",
    "{rows} item(s) marked as mastered, none held — {where}":
        "Als gemeistert markierte Gegenstände ohne Exemplar: {rows} — {where}",
    "Unticked readings are not written":
        "Abgewählte Lesungen werden nicht geschrieben",
    "How many of these you actually have":
        "Wie viele davon du wirklich hast",
    "Wrong?":
        "Falsch?",
    "Show the alternatives for this reading":
        "Zeigt die Alternativen für diese Lesung",
    "read \"{reading}\"":
        "gelesen „{reading}“",
    "What past imports wrote":
        "Was frühere Importe geschrieben haben",
    "Take this import back":
        "Diesen Import zurücknehmen",
    "Read as":
        "Gelesen als",
    "Was":
        "Alt",
    "Now":
        "Neu",
    "Change":
        "Änderung",
    "#{id}  ·  {time}  ·  {changed} change(s) of {rows}":
        "#{id}  ·  {time}  ·  Änderungen: {changed} von {rows}",
    "(taken back)":
        "(zurückgenommen)",
    "{tiles} tile(s) read, {questions} needed review. From {source}.":
        "Gelesene Kacheln: {tiles}, davon zu prüfen: {questions}. Quelle: {source}.",
    "Already taken back. The table still shows what the import wrote.":
        "Schon zurückgenommen. Die Tabelle zeigt weiter, was der Import geschrieben hatte.",
    "Take import #{id} back?":
        "Import #{id} zurücknehmen?",
    "Import taken back":
        "Import zurückgenommen",
    "read as \"{reading}\"":
        "gelesen als „{reading}“",
    "\"{reading}\"":
        "„{reading}“",
    "Ignore — this tile is not a second one":
        "Ignorieren — diese Kachel ist kein zweites Exemplar",
    "Ignore — not a tracked item":
        "Ignorieren — kein erfasster Gegenstand",
    "Manual:":
        "Eigene Eingabe:",
    "a name — a relic may carry its refinement, e.g. {relic}":
        "Name, Relikt auch mit Verfeinerung, z. B. {relic}",
    "How many:":
        "Anzahl:",
    "How many of this you actually have":
        "Wie viele davon du wirklich hast",
    "matches a known item":
        "passt zu einem bekannten Gegenstand",
    "will be written as “{name}”":
        "wird geschrieben als „{name}“",
    "no such name — did you mean “{name}”?":
        "diesen Namen gibt es nicht — meintest du „{name}“?",
    "no such name — this will not be written":
        "diesen Namen gibt es nicht — das wird nicht geschrieben",
    "Click to see where this came from":
        "Klick zeigt, woher das stammt",
    "Click to see this tile full size":
        "Klick zeigt diese Kachel in voller Größe",
    "Where this came from":
        "Woher das stammt",
    "Close  (Esc)":
        "Schließen  (Esc)",
    ("kind", "item"):
        "Gegenstand",
    ("kind", "mastery"):
        "Meisterschaft",
    ("category", "warframe"):
        "Warframe",
    ("category", "primary"):
        "Primär",
    ("category", "secondary"):
        "Sekundär",
    ("category", "melee"):
        "Nahkampf",
    ("category", "archwing"):
        "Archwing",
    ("category", "archgun"):
        "Archgewehr",
    ("category", "archmelee"):
        "Archnahkampf",
    ("category", "necramech"):
        "Necramech",
    ("category", "companion"):
        "Begleiter",
    ("category", "companion_weapon"):
        "Begleiterwaffe",
    ("category", "beast"):
        "Bestie",
    ("category", "amp"):
        "Amp",
    ("category", "weapon"):
        "Waffe",
    ("category", "special"):
        "Sonderfall",
    ("category", "other"):
        "Sonstiges",
    ("category", "component_only"):
        "nur Komponente",
    ("category", "reward_other"):
        "andere Belohnung",
    ("category", "unknown"):
        "unbekannt",
    "the {language} names of the game are not downloaded yet: update the game data, then read the recording again":
        "die Namen des Spiels auf {language} sind noch nicht heruntergeladen: Aktualisiere die Spieldaten und lies die Aufnahme dann erneut",
    "the {language} names of the things that are not tracked are missing: update the game data, or they may be read as tracked ones":
        "die Namen auf {language} für Dinge, die nicht erfasst werden, fehlen: Aktualisiere die Spieldaten, sonst werden sie womöglich als erfasste gelesen",
    "{file} is {width}x{height} pixels, more than the limit of {limit} ([inventory] max_image_pixels in the config).":
        "{file} hat {width}x{height} Pixel, mehr als die Grenze von {limit} ([inventory] max_image_pixels in der Konfiguration).",
    "{file} is too large: {error}":
        "{file} ist zu groß: {error}",
    "column fit too weak (score {score}) — is this an inventory recording?":
        "Spaltenraster zu schwach (Wert {score}) — ist das eine Inventaraufnahme?",
    "too few populated rows to estimate the row pitch":
        "zu wenige belegte Zeilen, um den Zeilenabstand zu schätzen",
    "row fit weak (score {score})":
        "Zeilenraster schwach (Wert {score})",
    ("scan stage", "re-reading names"):
        "Namen neu lesen",
    ("scan stage", "checking repeats"):
        "Doppelte prüfen",
    ("scan stage", "reading stack counts"):
        "Stapelzahlen lesen",
    ("scan stage", "reading"):
        "Lesen",
    "cancelled":
        "abgebrochen",
    "{stage} {done}, estimating...":
        "{stage} {done}, schätze...",
    "{minutes}:{seconds} left":
        "noch {minutes}:{seconds}",
    "{seconds}s left":
        "noch {seconds}s",
    "{stage} {percent}  ({done}/{total}, {words} words, {left})":
        "{stage} {percent}  ({done}/{total}, Wörter: {words}, {left})",
    "this tile's own name reads \"{own}\", which is longer than \"{page}\" — the picture says which":
        "der eigene Name dieser Kachel liest sich „{own}“, länger als „{page}“ — das Bild entscheidet",
    "the tile reads as the blueprint of {name}, not the built item — the picture says which":
        "die Kachel liest sich als Blaupause von {name}, nicht als gebauter Gegenstand — das Bild entscheidet",
    "no rank was read under the name, so this may be the blueprint of {name} — the picture says which":
        "unter dem Namen wurde kein Rang gelesen, es kann also die Blaupause von {name} sein — das Bild entscheidet",
    "this tile's own name reads \"{own}\", the page pass read \"{page}\" — the picture says which":
        "der eigene Name dieser Kachel liest sich „{own}“, der Seitendurchlauf las „{page}“ — das Bild entscheidet",
    "the stack count read differently in different frames ({counts}) — {value} is what most of them said":
        "die Stapelzahl wurde in verschiedenen Bildern unterschiedlich gelesen ({counts}) — {value} sagen die meisten",
    "{name} has a Prime version, and a reading that lost the word would look exactly like this":
        "{name} hat eine Prime-Version, und eine Lesung, der das Wort fehlt, sähe genau so aus",
    "the reading does not clearly carry the word {word}":
        "der gelesene Text trägt das Wort {word} nicht klar",
    "folder: {videos} recording(s) and {pictures} screenshot(s)":
        "Ordner: Aufnahmen: {videos}, Bildschirmfotos: {pictures}",
    ("scan stage", "sampling"):
        "Sichten",
    "cancelled after {frames} frames — the partial result is still usable":
        "nach {frames} Bildern abgebrochen — das Teilergebnis ist weiter brauchbar",
    "this import shows the tab {tab}, which lists the whole inventory: record one tab at a time instead":
        "Dieser Import zeigt den Reiter {tab}, der das ganze Inventar auflistet: besser je Reiter eine Aufnahme",
    "tile grid remembered from an earlier scan: {rows}px rows, {columns}px columns":
        "Kachelraster aus einem früheren Scan übernommen: Zeilen {rows}px, Spalten {columns}px",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s) (spread {spread}px)":
        "Kachelraster am Bild gemessen: Zeilen {rows}px, Spalten {columns}px, aus {frames} Bildern (Streuung {spread}px)",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s)":
        "Kachelraster am Bild gemessen: Zeilen {rows}px, Spalten {columns}px, aus {frames} Bildern",
    ("scan stage", "sweeping the grid"):
        "Raster absuchen",

    # -- collection, ducats, rivens, trading, item window, market -----------
    "Everything recorded: what is held, what each set needs, and what drops it.":
        "Alles Erfasste: was du hast, was jedes Set braucht und woher es fällt.",
    "Items":
        "Gegenstände",
    "Relics":
        "Relikte",
    "Everything you can hand to the kiosk without costing a set a piece. Checked against every recipe first.":
        "Alles, was du am Dukaten-Kiosk abgeben kannst, ohne dass einem Set ein Teil fehlt. Vorher gegen jedes Rezept geprüft.",
    "{item} (needs {count}x)":
        "{item} (braucht {count}x)",
    "{ducats} in spare parts":
        "{ducats} in übrigen Teilen",
    "{ducats} in mastered sets":
        "{ducats} in gemeisterten Sets",
    "Nothing spare on the shelf.":
        "Nichts übrig im Vorrat.",
    "{ducats} of those ducats sit in pieces that also form whole mastered sets below. Trade the parts or sell the set — not both, so they count once here.":
        "{ducats} dieser Dukaten stecken in Teilen, die unten auch ganze gemeisterte Sets ergeben. Tausche die Teile ein oder verkaufe das Set — nicht beides, deshalb zählen sie hier nur einmal.",
    "Copies a set no longer has a claim on. A recipe holds its count back while the set is still worth building; once its mastery is banked, the whole holding is surplus — unless the item is itself a piece of something not yet mastered, which keeps its own pieces on the shelf.":
        "Exemplare, die kein Set mehr braucht. Ein Rezept hält seine Anzahl zurück, solange sich der Bau des Sets noch lohnt; ist die Meisterschaft gutgeschrieben, ist der ganze Bestand übrig — außer der Gegenstand ist selbst ein Teil von etwas noch nicht Gemeistertem, dann bleiben seine Teile im Vorrat.",
    "Spare part":
        "Übriges Teil",
    "Each":
        "Je",
    "Total":
        "Summe",
    "Click a part to see its set, a heading to reorder, or the last column once it has left the shelf":
        "Klicke auf ein Teil, um sein Set zu sehen, auf eine Überschrift zum Sortieren oder auf die letzte Spalte, sobald es weg ist",
    "{held} held, {kept} kept back for the recipe":
        "{held} im Besitz, {kept} für das Rezept zurückgehalten",
    "The set is complete and mastered — it is offered whole further down as well, and it is worth more to a player than to the kiosk":
        "Das Set ist vollständig und gemeistert — weiter unten steht es auch als Ganzes, und einem Spieler ist es mehr wert als dem Kiosk",
    "Its set is built, and a built item is not traded, so nothing is kept back. Mastery comes from levelling the one you built.":
        "Das Set ist gebaut, und gebaute Gegenstände werden nicht gehandelt, deshalb wird nichts zurückgehalten. Meisterschaft bringt das Leveln des gebauten Exemplars.",
    "Its set is mastered, so nothing is kept back. Check you will not want to build one for its own sake.":
        "Das Set ist gemeistert, deshalb wird nichts zurückgehalten. Prüfe, ob du nicht doch eines für dich selbst bauen willst.",
    "No mastered set is sitting complete on the shelf.":
        "Kein gemeistertes Set liegt vollständig im Vorrat.",
    "Click a set to see it, a heading to reorder, or the last column once it has left the shelf":
        "Klicke auf ein Set, um es zu sehen, auf eine Überschrift zum Sortieren oder auf die letzte Spalte, sobald es weg ist",
    "Built more than once — {count}":
        "Mehrfach gebaut — {count}",
    "Finished items you hold several of. Whether one is spare depends on what else eats it, which is the column on the right.":
        "Fertige Gegenstände, die du mehrfach hast. Ob eines übrig ist, hängt davon ab, was es sonst noch verbraucht; das steht in der rechten Spalte.",
    "Click an item to see it, a heading to reorder, or the last column once one has left the shelf":
        "Klicke auf einen Gegenstand, um ihn zu sehen, auf eine Überschrift zum Sortieren oder auf die letzte Spalte, sobald eines weg ist",
    "Nothing is kept back: its set is already built, and a built item is not traded. Building another would earn no mastery.":
        "Nichts wird zurückgehalten: Das Set ist schon gebaut, und gebaute Gegenstände werden nicht gehandelt. Ein weiterer Bau brächte keine Meisterschaft.",
    "Nothing is kept back: its set is already mastered, so the recipe has no further claim. Building one again would mean farming the pieces afresh.":
        "Nichts wird zurückgehalten: Das Set ist schon gemeistert, das Rezept hat keinen Anspruch mehr. Für einen neuen Bau müsstest du die Teile neu farmen.",
    "Nothing is kept back — this is the whole holding.":
        "Nichts wird zurückgehalten — das ist der ganze Bestand.",
    "It’s gone":
        "Ist weg",
    "Gone?":
        "Weg?",
    "Careful: {names} is built out of this. Selling one may cost you that set.":
        "Vorsicht: {names} wird daraus gebaut. Verkaufst du eines, kann dir das Set fehlen.",
    "Mastery is kept.":
        "Die Meisterschaft bleibt.",
    "No pieces of this set are recorded, so there is nothing to take off the shelf.":
        "Von diesem Set sind keine Teile erfasst, es gibt also nichts aus dem Vorrat zu nehmen.",
    "These come off the shelf:\n\n{listing}\n\nMastery is kept — the points were banked at rank 30.":
        "Das verlässt den Vorrat:\n\n{listing}\n\nDie Meisterschaft bleibt — die Punkte wurden mit Rang 30 gutgeschrieben.",
    "(bid {price}p)":
        "(Gebot {price}p)",
    "Search items...":
        "Gegenstände suchen...",
    "Mastered":
        "Gemeistert",
    "Not mastered":
        "Nicht gemeistert",
    "Select an item to see its set composition, ducat values and which relics drop each piece.":
        "Wähle einen Gegenstand, um die Teile des Sets, ihre Dukaten und die Relikte zu jedem Teil zu sehen.",
    "{name}   built":
        "{name}   gebaut",
    "No matches.":
        "Keine Treffer.",
    "No set pieces recorded for this item — it may be built from a blueprint and raw materials only.":
        "Für diesen Gegenstand sind keine Teile eines Sets erfasst — vielleicht wird er nur aus einer Blaupause und Rohstoffen gebaut.",
    "Needed":
        "Benötigt",
    "{held}  (need {count} more)":
        "{held}  (es fehlen {count})",
    "Relics dropping {name}":
        "Relikte mit {name}",
    "No relic data.":
        "Keine Relikt-Daten.",
    "{relic}   ·   you hold {held}":
        "{relic}   ·   du hast {held}",
    "{relic}   ·   none held":
        "{relic}   ·   keines im Besitz",
    "Search relics, e.g. Axi H3...":
        "Relikte suchen, z. B. Axi H3...",
    "Select a relic to see what it drops and whether it is vaulted.":
        "Wähle ein Relikt, um zu sehen, was es hergibt und ob es im Tresor ist.",
    "(vaulted)":
        "(im Tresor)",
    "({count} different relics share this name)":
        "({count} verschiedene Relikte tragen diesen Namen)",
    "VAULTED":
        "IM TRESOR",
    "{share} of sources vaulted":
        "{share} der Quellen im Tresor",
    "Library":
        "Bibliothek",
    "What rivens for a weapon actually trade for — DE's weekly numbers for PC, real trades rather than listings. The roll dominates any single price; these are ballpark figures.":
        "Wofür Rivens einer Waffe wirklich gehandelt werden — die wöchentlichen Zahlen von DE für PC, abgeschlossene Verkäufe statt Angebote. Der Wurf bestimmt jeden Einzelpreis; das hier sind Richtwerte.",
    "This week could not be fetched: {error}":
        "Diese Woche konnte nicht geholt werden: {error}",
    "The week's riven prices could not be fetched: {error}\n\nThe next attempt happens on the next program start. The data changes once a week, so nothing is missed by waiting.":
        "Die Riven-Preise der Woche konnten nicht geholt werden: {error}\n\nDer nächste Versuch folgt beim nächsten Programmstart. Die Daten ändern sich einmal pro Woche, durch Warten geht also nichts verloren.",
    "Reading the week…":
        "Woche wird gelesen…",
    "No data yet — the first successful weekly fetch fills this page.":
        "Noch keine Daten — der erste erfolgreiche Wochenabruf füllt diese Seite.",
    "Weapons":
        "Waffen",
    "The stored weeks hold no weapon rows.":
        "Die gespeicherten Wochen enthalten keine Waffenzeilen.",
    "Filter by weapon name":
        "Nach Waffenname filtern",
    "Every type":
        "Alle Arten",
    "Weapon":
        "Waffe",
    "Type":
        "Art",
    "Median unrolled":
        "Median ungerollt",
    "Median rolled":
        "Median gerollt",
    "Max rolled":
        "Max. gerollt",
    "Trades":
        "Verkäufe",
    "Click a weapon for its week-by-week history, or a heading to reorder the list":
        "Klicke auf eine Waffe für ihren Verlauf Woche für Woche oder auf eine Überschrift zum Sortieren",
    "Faint rows have two trades or fewer on record — a rumour, not a price. Trades reads week / all stored weeks.":
        "Blasse Zeilen haben höchstens 2 erfasste Verkäufe — ein Gerücht, kein Preis. „Verkäufe“ heißt: diese Woche / alle gespeicherten Wochen.",
    "Weapons — {shown} of {total}":
        "Waffen — {shown} von {total}",
    "Weapons — {total}":
        "Waffen — {total}",
    "Veiled":
        "Verschleiert",
    "What an unopened riven of each type went for this week — the baseline under every unveiled number above.":
        "Zu welchem Preis ein ungeöffnetes Riven jeder Art diese Woche wegging — die Untergrenze für alle Zahlen oben.",
    "Avg":
        "Schnitt",
    "Median":
        "Median",
    "Min–Max":
        "Min.–Max.",
    "{type} riven  ·  history grows locally — a week the tool never saw stays a gap":
        "{type}-Riven  ·  der Verlauf wächst lokal — eine Woche, die das Programm nie gesehen hat, bleibt eine Lücke",
    "Week":
        "Woche",
    "Trades unrolled":
        "Verkäufe ungerollt",
    "Avg rolled":
        "Schnitt gerollt",
    "Min–Max rolled":
        "Min.–Max. gerollt",
    "Stddev rolled":
        "Streuung gerollt",
    "Trades rolled":
        "Verkäufe gerollt",
    "Jan":
        "Jan.",
    "Feb":
        "Feb.",
    "Mar":
        "März",
    "Apr":
        "Apr.",
    ("month", "May"):
        "Mai",
    "Jun":
        "Juni",
    "Jul":
        "Juli",
    "Aug":
        "Aug.",
    "Sep":
        "Sept.",
    "Oct":
        "Okt.",
    "Nov":
        "Nov.",
    "Dec":
        "Dez.",
    "{month} {day}":
        "{day}. {month}",
    "Prime sets you are missing parts of, as a message for the trading chat.":
        "Prime-Sets, denen dir Teile fehlen, als Nachricht für den Handelschat.",
    "Prime parts no set of yours needs, as a message for the trading chat.":
        "Prime-Teile, die keines deiner Sets braucht, als Nachricht für den Handelschat.",
    "Sets missing at most":
        "Sets mit höchstens",
    "parts (0 = no limit)":
        "fehlenden Teilen (0 = keine Grenze)",
    "Cheapest seller asks at most":
        "Günstigster Verkäufer verlangt höchstens",
    "platinum (0 = no limit)":
        "Platinum (0 = keine Grenze)",
    "Only sets I have not mastered":
        "Nur noch nicht gemeisterte Sets",
    "Vaulted only":
        "Nur im Tresor",
    "Include parts without a price":
        "Teile ohne Preis mitnehmen",
    "Trade for":
        "Tausch gegen",
    "Message":
        "Nachricht",
    "Copy message":
        "Nachricht kopieren",
    "Save as CSV...":
        "Als CSV speichern...",
    "Save as HTML...":
        "Als HTML speichern...",
    "Open in browser":
        "Im Browser öffnen",
    "Save as CSV opens in a spreadsheet; Save as HTML makes a page to look at, print or send. Open in browser writes that page to {path}, replacing it each time.":
        "„Als CSV speichern“ ergibt eine Datei für eine Tabellenkalkulation; „Als HTML speichern“ eine Seite zum Ansehen, Drucken oder Verschicken. „Im Browser öffnen“ schreibt diese Seite nach {path} und ersetzt sie jedes Mal.",
    "Could not save the setting: {error}":
        "Die Einstellung konnte nicht gespeichert werden: {error}",
    "Stock last changed: {stock}. Mastery last imported: {mastery}. Import first if either is old.":
        "Bestand zuletzt geändert: {stock}. Meisterschaft zuletzt importiert: {mastery}. Ist eines davon alt, importiere zuerst.",
    "never recorded":
        "nie erfasst",
    "not recorded yet":
        "noch nicht erfasst",
    "Got one":
        "Habe eins",
    "No part matches the filters.":
        "Kein Teil passt zu den Filtern.",
    "Count":
        "Anzahl",
    "Needs":
        "Braucht",
    "Got it?":
        "Bekommen?",
    "Nothing to copy: no part matches the filters.":
        "Nichts zu kopieren: Kein Teil passt zu den Filtern.",
    "Click an item to see its set, a heading to reorder, or the last column once it is booked":
        "Klicke auf einen Gegenstand, um sein Set zu sehen, auf eine Überschrift zum Sortieren oder auf die letzte Spalte, um es zu buchen",
    "{price}p · {age}":
        "{price}p · {age}",
    "Could not write {path}: {error}":
        "{path} konnte nicht geschrieben werden: {error}",
    "Save the list as CSV":
        "Liste als CSV speichern",
    "CSV (*.csv);;All files (*)":
        "CSV (*.csv);;Alle Dateien (*)",
    "Save the list as a web page":
        "Liste als Webseite speichern",
    "Web page (*.html);;All files (*)":
        "Webseite (*.html);;Alle Dateien (*)",
    "Saved the page to {path}.":
        "Seite nach {path} gespeichert.",
    "Opened {path}":
        "{path} geöffnet",
    "Copied ({count} characters). Paste it into the chat.":
        "Kopiert ({count} Zeichen). Füge es in den Chat ein.",
    "Copied":
        "Kopiert",
    "{date} ({age})":
        "{date} ({age})",
    "Piece":
        "Teil",
    "needs {pieces}":
        "braucht {pieces}",
    "{need}   (+{count} spare)":
        "{need}   (+{count} übrig)",
    "Every piece is here — this set can be built.":
        "Alle Teile sind da — dieses Set kann gebaut werden.",
    "Relics that drop the missing pieces. \"Held\" counts what is in your inventory, at the refinement it is stored at — a relic you own is a relic you can open whether or not it still drops.":
        "Relikte, die die fehlenden Teile hergeben. „Im Besitz“ zählt, was in deinem Inventar liegt, in der gespeicherten Verfeinerung — ein Relikt, das du hast, kannst du öffnen, ob es noch fällt oder nicht.",
    "Double-click a relic to see everything it drops":
        "Doppelklick auf ein Relikt zeigt alles, was es hergibt",
    "{held} of {total} pieces held":
        "{held} von {total} Teilen im Besitz",
    "built x{count}":
        "gebaut x{count}",
    "{count} (1 kept)":
        "{count} (1 behalten)",
    "0 (1 to keep)":
        "0 (1 zu behalten)",
    ("list", "and"):
        "und",
    "Keep one {item} for myself, not for crafting {parents}":
        "1x {item} für mich behalten, nicht für den Bau von {parents}",
    "With the box ticked the tool counts one {item} more than {parents} needs, and holds that many sets of pieces back.":
        "Ist der Haken gesetzt, zählt das Programm 1x {item} mehr, als für {parents} nötig ist, und hält entsprechend viele Sätze Teile zurück.",
    "Keep one {item} for myself, not for crafting the items built from it":
        "1x {item} für mich behalten, nicht für den Bau der Gegenstände, die daraus entstehen",
    "With the box ticked the tool counts one {item} more than the items built from it needs, and holds that many sets of pieces back.":
        "Ist der Haken gesetzt, zählt das Programm 1x {item} mehr, als für die daraus gebauten Gegenstände nötig ist, und hält entsprechend viele Sätze Teile zurück.",
    "No price here is newer than {age}.":
        "Kein Preis hier ist neuer als {age}.",
    "Refreshing is paused: warframe.market refused a request less than {age} ago.":
        "Das Aktualisieren ist angehalten: warframe.market hat vor weniger als {age} eine Anfrage abgelehnt.",
    "{count} request(s) at two a second — about {seconds} second(s).":
        "Anfragen: {count}, 2 pro Sekunde — etwa {seconds} s.",
    "Look up platinum prices ({count})":
        "Platinum-Preise nachschlagen ({count})",
    "Platinum prices are current":
        "Platinum-Preise sind aktuell",
    "{cost} Prices fetched in the last {age} are not asked again, except {count} that an older version of the tracker stored.":
        "{cost} Preise aus den letzten {age} werden nicht erneut abgefragt, außer denen, die eine ältere Version des Trackers gespeichert hat ({count}).",
    "{cost} Prices fetched in the last {age} are not asked again.":
        "{cost} Preise aus den letzten {age} werden nicht erneut abgefragt.",
    "Refresh all prices ({count})":
        "Alle Preise aktualisieren ({count})",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone, except {count} that an older version of the tracker stored.":
        "{cost} Fragt erneut, obwohl ein Preis {age} lang als aktuell gilt; einer, der vor weniger als {recent} geprüft wurde, bleibt, außer denen, die eine ältere Version des Trackers gespeichert hat ({count}).",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone.":
        "{cost} Fragt erneut, obwohl ein Preis {age} lang als aktuell gilt; einer, der vor weniger als {recent} geprüft wurde, bleibt.",
    "Every price here was checked less than {age} ago.":
        "Jeder Preis hier wurde vor weniger als {age} geprüft.",
    "Nothing here is traded on warframe.market.":
        "Nichts davon wird auf warframe.market gehandelt.",
    "Stopped: warframe.market refused a request in the meantime.":
        "Angehalten: warframe.market hat inzwischen eine Anfrage abgelehnt.",
    "Fetching the market's item list…":
        "Gegenstandsliste des Markts wird geholt…",
    "Asking warframe.market… {done} of {total}":
        "warframe.market wird gefragt… {done} von {total}",
    "No refresh for {age}.":
        "{age} lang kein Aktualisieren.",
    "warframe.market has not been asked yet.":
        "warframe.market wurde noch nicht gefragt.",
    "Prices from warframe.market, checked {dates}.":
        "Preise von warframe.market, geprüft {dates}.",
    "the index is larger than {count} bytes":
        "der Index ist größer als {count} Bytes",
    "warframe.market is rate-limiting this connection ({code}).":
        "warframe.market bremst diese Verbindung aus ({code}).",
    "warframe.market refused the request ({code}).":
        "warframe.market hat die Anfrage abgelehnt ({code}).",
    "warframe.market answered {code}":
        "warframe.market antwortete mit {code}",
    "warframe.market sent something that is not JSON":
        "warframe.market schickte etwas, das kein JSON ist",
    "warframe.market sent no list of orders":
        "warframe.market schickte keine Liste von Angeboten",
    "the item list came back empty":
        "die Gegenstandsliste kam leer zurück",
    "nothing in warframe.market's item list matches the stored game data":
        "nichts in der Gegenstandsliste von warframe.market passt zu den gespeicherten Spieldaten",
    ("dative", "{count} days"):
        "{count} Tagen",
    "{count} days":
        "{count} Tage",
    "the riven file did not parse: {error}":
        "die Riven-Datei ließ sich nicht lesen: {error}",
    "no sources.riven_prices_url is configured":
        "sources.riven_prices_url ist nicht eingestellt",
    "the riven file parsed to {count} rows where a week has ~800 — refusing to store it":
        "die Riven-Datei ergab {count} Zeilen, eine Woche hat ~800 — wird nicht gespeichert",
    "the riven file is not readable text: {error}":
        "die Riven-Datei ist kein lesbarer Text: {error}",
    "{first} to {last}":
        "{first} bis {last}",
    "Companions":
        "Begleiter",
    "Companion Weapons":
        "Begleiterwaffen",
    "Arch-Gun":
        "Archgewehr",
    "Parts (same ducat value)":
        "Teile (gleicher Dukatenwert)",
    "Platinum":
        "Platinum",
    "Parts or platinum":
        "Teile oder Platinum",
    "{days} d ago":
        "vor {days} T.",
    "needs {n}x {item}":
        "braucht {n}x {item}",
    "{path} is not a folder of your own that only you can open":
        "{path} ist kein eigener Ordner, den nur du öffnen kannst",
    # -- added with the fixes of the click-through of 1.7 -------------------
    '{total} part(s) across {rows} kind(s)':
        'Teile: {total}, verschiedene: {rows}',
    '{total} built item(s) across {rows} kind(s)':
        'Gebaute Gegenstände: {total}, verschiedene: {rows}',
    '{total} mod(s) and arcane(s) across {rows} kind(s)':
        'Mods und Arkana: {total}, verschiedene: {rows}',
    '{total} relic(s) across {rows} kind(s)':
        'Relikte: {total}, verschiedene: {rows}',
    '{rows} item(s) marked as mastered':
        'Als gemeistert markiert: {rows}',
    '{total} relic(s) across {rows} kind(s) — {where}':
        'Relikte: {total}, verschiedene: {rows} — {where}',
    'the inventory has been deleted since':
        'das Inventar wurde seitdem gelöscht',
    'The reading failed: {detail}':
        'Die Lesung ist fehlgeschlagen: {detail}',
    '"Read the names" recognised no name in these regions.':
        '„Namen lesen“ hat in diesen Bereichen keinen Namen erkannt.',
    'Nothing was recognised':
        'Nichts erkannt',
    'No weapon matches the filter.':
        'Keine Waffe passt zum Filter.',
    'Warframe probably uses this key itself. A key the game leaves alone, such as a function key, is safer.':
        'Diese Taste benutzt Warframe vermutlich selbst. Eine Taste, die das Spiel nicht belegt, etwa eine Funktionstaste, ist sicherer.',
    # -- words for a first-time user --
    'parts with ducats':
        'Teile mit Dukatenwert',
    'set pieces':
        'Set-Teile',
    'rewards not matched':
        'nicht zugeordnete Belohnungen',
    'look-alike names':
        'Verwechslungsnamen',
    "names in the game's language":
        'Namen in der Spielsprache',
    'relics the page lists as dropping':
        'Relikte, die laut der Seite droppen',
    'relic names known':
        'bekannte Reliktnamen',
    'names available':
        'erhältliche Namen',
    'could not reach {host}; check your internet connection':
        '{host} ist nicht erreichbar; prüfe deine Internetverbindung',
    'could not reach the server; check your internet connection':
        'der Server ist nicht erreichbar; prüfe deine Internetverbindung',
    'something went wrong inside the tracker; the log file says more':
        'im Programm ist etwas schiefgegangen; Näheres steht in der Logdatei',
    'create a report: Settings, tab Rewards':
        'erstelle einen Bericht: Einstellungen, Reiter Belohnungen',
    '{key} is not a known key name':
        '{key} ist kein bekannter Tastenname',
    'does not load ({hint})':
        'lädt nicht ({hint})',
    'Building the item list from {count} downloaded file(s)…':
        'Die Gegenstandsliste wird aus {count} heruntergeladenen Datei(en) gebaut…',
    'Item list built — {total} name(s) to match against. Vault status is not in it; Setup fetches that.':
        'Gegenstandsliste fertig — {total} Name(n) zum Abgleichen. Der Tresor-Status ist nicht dabei; den holt die Einrichtung.',
    'No game data yet — open Setup and press Download game data.':
        'Noch keine Spieldaten — öffne die Einrichtung und drücke „Spieldaten herunterladen“.',
    'Could not build the item list: {message} — open Setup and press Download game data.':
        'Die Gegenstandsliste ließ sich nicht bauen: {message} — öffne die Einrichtung und drücke „Spieldaten herunterladen“.',
    'Remove these lines and use the measured values?':
        'Diese Zeilen entfernen und die gemessenen Werte verwenden?',
    'Wrong picture?':
        'Falsches Bild?',
    'The kiosk pays {ducats} ducats. You have {held} now and {after} afterwards. {fate}':
        'Der Kiosk zahlt {ducats} Dukaten. Du hast jetzt {held}, danach {after}. {fate}',
    'You have {held} now and {after} afterwards. Mastery is kept.':
        'Du hast jetzt {held}, danach {after}. Die Meisterschaft bleibt.',
    'Every piece held and the mastery already banked. Building these earns no points, so the pieces are worth more at the kiosk than in the foundry — and the whole set is worth more to another player than to the kiosk.':
        'Alle Teile da und die Meisterschaft schon gutgeschrieben. Der Bau bringt keine Punkte, deshalb sind die Teile am Kiosk mehr wert als in der Schmiede — und das ganze Set ist einem anderen Spieler mehr wert als dem Kiosk.',
    'Marked as gone: {count} × {name}. You now have {after}.':
        'Als weg eingetragen: {count} × {name}. Du hast jetzt {after}.',
    'Marked as gone: 1 {name} set.':
        'Als weg eingetragen: 1 Set {name}.',
    'Mark as gone?':
        'Als weg eintragen?',
    'Mark 1 built {name} as gone?':
        '1 gebautes {name} als weg eintragen?',
    'Mark set as gone?':
        'Set als weg eintragen?',
    'Mark 1 {name} set as gone?':
        '1 Set {name} als weg eintragen?',
    'The first figure is the lowest asking price; "bid" is the highest offer of a buyer.':
        'Die erste Zahl ist der niedrigste verlangte Preis; „Gebot“ ist das höchste Angebot eines Käufers.',
    'No open fissure matches the buttons above.':
        'Kein offener Riss passt zu den Knöpfen darüber.',
    'No relic of yours is of the era you picked.':
        'Keins deiner Relikte gehört zur gewählten Ära.',
    'No relics are recorded yet. Record your relics on the Import page, or add them under Collection → Add and correct.':
        'Noch sind keine Relikte erfasst. Erfasse sie auf der Seite Import oder füge sie unter Sammlung → Hinzufügen und korrigieren ein.',
    'None of your relics drops a part you are missing.':
        'Keins deiner Relikte lässt ein Teil fallen, das dir fehlt.',
    'The letter and the number after a part: how rare it is in this relic, and the chance to get it from one opening.':
        'Buchstabe und Zahl hinter einem Teil: wie selten es in diesem Relikt ist und wie groß die Chance ist, es bei einem Öffnen zu bekommen.',
    'No game data yet. Every tile would match nothing and the review would come back empty — open Setup and press Download game data first. It reuses what is already downloaded.':
        'Noch keine Spieldaten. Keine Kachel würde passen und die Prüfung bliebe leer — öffne zuerst die Einrichtung und drücke „Spieldaten herunterladen“. Schon Heruntergeladenes wird wiederverwendet.',
    'Whole inventory recorded':
        'Ganzes Inventar aufgenommen',
    'This import shows the tab {tab}, which lists your whole inventory. The tool does not track most of what is on it, and the review will ask you many questions. Better record one tab at a time: the first step on this page lists them.\n\nReview it anyway?':
        'Dieser Import zeigt den Reiter {tab}, der dein ganzes Inventar auflistet. Das meiste darin erfasst das Programm nicht, und in der Prüfung kommen viele Rückfragen. Nimm besser je Reiter eine Aufnahme auf: Der erste Schritt auf dieser Seite nennt die Reiter.\n\nTrotzdem prüfen?',
    'Discard the scan?':
        'Scan verwerfen?',
    'There is nothing to match tiles against yet — open Setup and press Download game data first.':
        'Es gibt noch nichts, womit Kacheln abgeglichen werden können — öffne zuerst die Einrichtung und drücke „Spieldaten herunterladen“.',
    'No game data yet':
        'Noch keine Spieldaten',
    'There is no game data yet, so no tile could match anything — open Setup, press Download game data, and scan again.':
        'Es gibt noch keine Spieldaten, deshalb konnte keine Kachel passen — öffne die Einrichtung, drücke „Spieldaten herunterladen“ und scanne erneut.',
    'No inventory was found in this recording. Record one tab of the inventory per recording or screenshot, as the guide says under "Record your inventory".':
        'In dieser Aufnahme wurde kein Inventar gefunden. Nimm je Aufnahme oder Bildschirmfoto einen Reiter des Inventars auf, wie in der Anleitung unter „Dein Inventar erfassen“ beschrieben.',
    'Continue without them?':
        'Ohne sie weitermachen?',
    'Mark as not mastered':
        'Als nicht gemeistert',
    'Restore this backup?':
        'Sicherung einspielen?',
    'Replace what is recorded with the backup?':
        'Den erfassten Bestand durch die Sicherung ersetzen?',
    '{label}: removed':
        '{label}: entfernt',
    'Remove this source?':
        'Quelle entfernen?',
    'Mastery cannot be re-scanned, so save a backup first if you are unsure.':
        'Die Meisterschaft lässt sich nicht neu einscannen, speichere also vorher eine Sicherung, wenn du unsicher bist.',
    'No relics yet. Use the Import page.':
        'Noch keine Relikte. Nutze die Seite Import.',
    'No game data yet. Open Setup.':
        'Noch keine Spieldaten. Öffne die Einrichtung.',
    'Drawings over the game window. Mouse clicks go through them to the game, and nothing is sent to it. While the reward overlay is up, the tool looks at the heading of the reward screen to know when to take it away, and at your left clicks if it counts your pick.':
        'Zeichnungen über dem Spielfenster. Mausklicks gehen durch sie ins Spiel, und an das Spiel wird nichts gesendet. Solange das Belohnungs-Overlay steht, sieht das Programm auf die Überschrift des Belohnungsbildschirms, um zu wissen, wann es das Overlay wegnimmt, und auf deine Linksklicks, falls es deine Wahl mitzählt.',
    "All back to the theme's colours":
        'Alle auf die Farben des Designs',
    "Back to the theme's colour":
        'Farbe des Designs',
    'No piece matches the filter and the buttons above.':
        'Kein Teil passt zum Filter und zu den Knöpfen darüber.',
    'Every piece held and the mastery still owed. Building these is the shortest way to move the number at the top of the page.':
        'Alle Teile da, und die Meisterschaft fehlt noch. Diese zu bauen ist der kürzeste Weg, die Zahl oben auf der Seite zu heben.',
    'Marked as built: 1 {name}. The parts it took came off your inventory.':
        'Als gebaut eingetragen: 1 {name}. Die verbauten Teile sind von deinem Inventar abgezogen.',
    'Mark as built?':
        'Als gebaut eintragen?',
    'Mark 1 {name} as built?':
        '1 {name} als gebaut eintragen?',
    'game window name {window_class}   ·   hotkey {hotkey}':
        'Fenstername des Spiels {window_class}   ·   Hotkey {hotkey}',
    'not found — nothing matches {window_class}. "Detect..." (Settings, tab Capture) lists what is open.':
        'nicht gefunden — nichts passt zu {window_class}. Was offen ist, zeigt „Erkennen...“ (Einstellungen, Reiter Aufnahme).',
    'Press the hotkey on a reward screen and the tool switches to this page, with the four options ranked. Its window does not come to the front by itself.':
        'Drücke die Taste auf einem Belohnungsbildschirm, dann wechselt das Programm auf diese Seite und ordnet die 4 Möglichkeiten. Sein Fenster kommt nicht von selbst nach vorn.',
    'Key name, e.g. F8':
        'Tastenname, z. B. F8',
    'Game window name':
        'Fenstername des Spiels',
    'Move pictures to the trash after':
        'Bilder in den Papierkorb nach',
    'No window name':
        'Kein Fenstername',
    'Written to {path}.\nThe hotkey and the window name are in use from now on; no restart is needed.':
        'Nach {path} geschrieben.\nHotkey und Fenstername gelten ab sofort; ein Neustart ist nicht nötig.',
    '"{key}" is not a key name the tool knows (it wants names such as F8, PAUSE or BACKSLASH). Use "Choose a key..." and press the key instead.':
        '„{key}“ ist kein Tastenname, den das Programm kennt (erwartet werden Namen wie F8, PAUSE oder BACKSLASH). Nimm „Taste wählen...“ und drücke die Taste.',
    'Game window name is empty, so nothing was saved. It is the name the desktop knows the game\'s window by, and without it no screen can be read. With Warframe running, "Detect..." lists the open windows: double-click the game\'s.':
        'Der Fenstername des Spiels ist leer, deshalb wurde nichts gespeichert. Unter diesem Namen kennt der Desktop das Spielfenster, und ohne ihn lässt sich kein Bildschirm lesen. Läuft Warframe, listet „Erkennen...“ die offenen Fenster: Doppelklicke das des Spiels.',
    'Delete your inventory now?':
        'Dein Inventar jetzt löschen?',
    'Delete everything now?':
        'Jetzt alles löschen?',
    'Restart now?':
        'Jetzt neu starten?',
    'Something is missing: {detail}. "Create report" (Settings, tab Rewards) lists every part.':
        'Etwas fehlt: {detail}. „Bericht erstellen“ (Einstellungen, Reiter Belohnungen) listet jedes Teil auf.',
    'Choose file...':
        'Datei wählen...',
    'There is no X display, so the game window cannot be looked for. Warframe runs through XWayland on a Wayland desktop; if this stays, "Create report" (Settings, tab Rewards) tells more.':
        'Es gibt kein X-Display, deshalb lässt sich das Spielfenster nicht suchen. Auf einem Wayland-Desktop läuft Warframe über XWayland; bleibt das so, sagt „Bericht erstellen“ (Einstellungen, Reiter Belohnungen) mehr.',
    'No keyboard device can be read, although the "input" group is active. Is a keyboard connected? "Create report" (Settings, tab Rewards) lists what the tool sees.':
        'Kein Tastaturgerät ist lesbar, obwohl die Gruppe „input“ aktiv ist. Ist eine Tastatur angeschlossen? „Bericht erstellen“ (Einstellungen, Reiter Belohnungen) zeigt, was das Programm sieht.',
    'The message and the web page are written in English, because other players read them.':
        'Die Nachricht und die Webseite sind auf Englisch, weil andere Spieler sie lesen.',
    'Booked: 1 × {name}. You now have {count}.':
        'Eingetragen: 1 × {name}. Du hast jetzt {count}.',
    'Undone. You have {count} × {name} again.':
        'Rückgängig gemacht. Du hast wieder {count} × {name}.',
    'You are not missing a part of any Prime set.':
        'Dir fehlt kein Teil eines Prime-Sets.',
    'No spare Prime part: every part you hold is still needed by a set of yours.':
        'Kein Prime-Teil übrig: Jedes deiner Teile braucht noch eins deiner Sets.',
    'Nothing was undone: the number of {name} has changed since.':
        'Nichts rückgängig gemacht: Die Anzahl von {name} hat sich inzwischen geändert.',
    'You have {held} now and {after} afterwards.':
        'Du hast jetzt {held}, danach {after}.',
    'Mark 1 {name} as gone?':
        '1 {name} als weg eintragen?',
    'Adds 1 of this part to your stock; Undo above takes it back.':
        'Fügt deinem Bestand 1 dieses Teils hinzu; „Rückgängig“ oben nimmt es zurück.',
    'Undo':
        'Rückgängig',
    'Takes this one booking back':
        'Nimmt diese eine Buchung zurück',
    'Nothing to show yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.':
        'Noch nichts zu zeigen: Die Spieldaten sind nicht heruntergeladen. Öffne die Einrichtung (unten links) und drücke „Spieldaten herunterladen“.',
    'Nothing to show yet: no inventory is recorded. Record it on the Import page, or add items by hand under Collection → Add and correct.':
        'Noch nichts zu zeigen: Es ist kein Inventar erfasst. Erfasse es auf der Seite Import oder trage Dinge von Hand unter Sammlung → Hinzufügen und korrigieren ein.',
    'Take import back?':
        'Import zurücknehmen?',
    'Choose a key...':
        'Taste wählen...',
    'The lookup failed: {error}':
        'Die Abfrage ist fehlgeschlagen: {error}',
    'Next automatic run: within {minutes} minutes if pictures are missing, and after the next import':
        'Nächster automatischer Lauf: innerhalb von {minutes} Minuten, falls Bilder fehlen, und nach dem nächsten Import',
    'Marks everything this account has ever levelled to its rank cap, including items levelled and sold long ago. A scan cannot see those — nothing about them is on screen. With your account id in and the switch below on, the tool fetches your profile by itself, once a day.':
        'Markiert alles, was dieser Account je auf Höchstrang gebracht hat, auch längst gelevelte und verkaufte Gegenstände. Ein Scan kann die nicht sehen — von ihnen steht nichts auf dem Bildschirm. Steht deine Konto-ID drin und ist der Schalter darunter an, holt das Programm dein Profil von selbst, einmal am Tag.',
    'Next automatic fetch: within {minutes} minutes':
        'Nächster automatischer Abruf: innerhalb von {minutes} Minuten',
    'This relic is not in the game data.':
        'Dieses Relikt steht nicht in den Spieldaten.',
    ('riven', 'Rifle'):
        'Gewehr',
    ('riven', 'Shotgun'):
        'Schrotgewehr',
    ('riven', 'Pistol'):
        'Pistole',
    ('riven', 'Melee'):
        'Nahkampf',
    ('riven', 'Archgun'):
        'Archgewehr',
    ('riven', 'Companion Weapon'):
        'Begleiterwaffe',
    ('mission', 'Capture'):
        'Gefangennahme',
    ('mission', 'Extermination'):
        'Auslöschung',
    "Rank 0":
        "Rang 0",
    "Max rank":
        "Rang max",
    # -- the rotation through the prices of mods and arcanes --
    "Prices of mods and arcanes":
        "Preise von Mods und Arkana",
    "Fetch the prices of mods and arcanes by itself":
        "Preise von Mods und Arkana von selbst holen",
    "While the tracker is open it asks warframe.market by itself, one request for each mod or arcane, what you hold first. Prices of Prime parts still come only when you press a button or the reward hotkey.":
        "Solange der Tracker offen ist, fragt er warframe.market von selbst, eine Anfrage je Mod oder Arkanum, zuerst für das, was du hast. Preise der Prime-Teile kommen weiter nur, wenn du einen Knopf oder die Belohnungstaste drückst.",
    "Requests a minute, at most":
        "Höchstens so viele Anfragen je Minute",
    "Ask for a price again after":
        "Einen Preis neu holen nach",
    "{current} of {total} prices are current.":
        "{current} von {total} Preisen sind aktuell.",
    "warframe.market's item list has no mods or arcanes stored yet.":
        "In der Gegenstandsliste von warframe.market sind noch keine Mods und Arkana gespeichert.",
    "Switched off.":
        "Ausgeschaltet.",
    "Asking warframe.market now.":
        "Fragt gerade warframe.market.",
    "Paused: warframe.market refused a request less than {age} ago.":
        "Pause: warframe.market hat vor weniger als {age} eine Anfrage abgelehnt.",
    "Waiting until {time}: the last request got no answer or failed.":
        "Wartet bis {time} Uhr: Die letzte Anfrage blieb ohne Antwort oder schlug fehl.",
    "Waiting while a page looks up prices.":
        "Wartet, solange eine Seite Preise holt.",
    "Asking for them one after the other.":
        "Holt sie einen nach dem anderen.",
    "Waiting: the requests for the rest failed; they are asked again after {age}.":
        "Wartet: Die Anfragen für den Rest schlugen fehl; sie werden nach {age} wiederholt.",
    "Resting: no price is old enough to ask for again.":
        "Ruht: Kein Preis ist alt genug, um ihn neu zu holen.",
    "Last fetched: {name}, {when}.":
        "Zuletzt geholt: {name}, {when}.",
    # -- the pages Mods and Arcanes under Collection ------------------------
    "Mods": "Mods",
    "Arcanes": "Arkana",
    "Mod": "Mod",
    "Arcane": "Arkanum",
    # -- the pages Mods and Arcanes under Trading --
    'Copies you can give away: of each mod, everything but one at its highest rank.':
        'Exemplare, die du abgeben kannst: von jedem Mod alles außer 1 auf dem höchsten Rang.',
    'Arcanes you can give away: what goes beyond a full stack of the highest rank.':
        'Arkana, die du abgeben kannst: was über einen vollen Stapel des höchsten Rangs hinausgeht.',
    'Mods you do not have and warframe.market trades.':
        'Mods, die du nicht hast und die auf warframe.market gehandelt werden.',
    'Arcanes below a full stack of the highest rank, and how many unranked copies are still needed.':
        'Arkana unter einem vollen Stapel des höchsten Rangs, und wie viele Exemplare ohne Rang noch fehlen.',
    'warframe.market’s list of mods and arcanes is not here yet. It comes by itself while the tracker is open, or press the button above.':
        'Die Liste der Mods und Arkana von warframe.market ist noch nicht da. Sie kommt von selbst, solange der Tracker offen ist, oder du drückst den Knopf oben.',
    'No mod is missing.':
        'Es fehlt kein Mod.',
    'Every arcane is at a full stack.':
        'Jedes Arkanum hat einen vollen Stapel.',
    'Nothing is recorded yet. Enter what you hold on the {page} page under Collection, or read a file in with the command “wf upgrades import FILE”.':
        'Noch nichts eingetragen. Trag deinen Bestand unter Sammlung auf der Seite {page} ein, oder lies eine Datei mit dem Befehl „wf upgrades import FILE“ ein.',
    'Everything spare is under {price}p.':
        'Alles Übrige liegt unter {price}p.',
    'No spare mod: of what warframe.market trades, you hold no copy you could give away.':
        'Kein Mod übrig: Von dem, was auf warframe.market gehandelt wird, hast du kein Exemplar zum Abgeben.',
    'No spare arcane: nothing goes beyond a full stack.':
        'Kein Arkanum übrig: Nichts geht über einen vollen Stapel hinaus.',
    'No price for these rows yet. Prices come by themselves while the tracker is open, or press the button below.':
        'Für diese Zeilen gibt es noch keinen Preis. Preise kommen von selbst, solange der Tracker offen ist, oder du drückst den Knopf darunter.',
    'No price for these rows yet. Press the button below to ask for them.':
        'Für diese Zeilen gibt es noch keinen Preis. Drück den Knopf darunter, um sie abzufragen.',
    'Together: {platinum}p. Rows with too few offers are not counted.':
        'Zusammen: {platinum}p. Zeilen mit zu wenigen Angeboten zählen nicht mit.',
    'Which card is gone?':
        'Welche Karte ist weg?',
    'Hide them':
        'Ausblenden',
    'Show them':
        'Einblenden',
    'Fetch the market’s item list':
        'Gegenstandsliste des Markts holen',
    'Prices fetched in the last {age} are not asked again.':
        'Preise, die in den letzten {age} geholt wurden, werden nicht erneut abgefragt.',
    'Worth':
        'Wert',
    'Not counted in the total: too few offers for a market price.':
        'Zählt nicht in die Summe: zu wenige Angebote für einen Marktpreis.',
    'The message is written in English, because other players read it.':
        'Die Nachricht ist auf Englisch, weil andere Spieler sie lesen.',
    'Save as a text file...':
        'Als Textdatei speichern...',
    'Save the message as a text file':
        'Nachricht als Textdatei speichern',
    'Markdown (*.md);;All files (*)':
        'Markdown (*.md);;Alle Dateien (*)',
    'Saved the message to {path}.':
        'Nachricht nach {path} gespeichert.',
    "Double-click a row to correct what you hold of it.":
        "Doppelklick auf eine Zeile, um deinen Bestand davon zu korrigieren.",
    "A ranked arcane counts as the unranked copies it holds.":
        "Ein Arkanum mit Rang zählt als die Stücke ohne Rang, die in ihm stecken.",
    ("special of a mod", "Requiem"): "Requiem",
    ("special of a mod", "Riven"): "Riven",
    ("special of a mod", "Operator"): "Operator",
    ("special of a mod", "Conclave"): "Conclave",
    ("special of a mod", "flawed"): "fehlerhaft",
    ("special of a mod", "hidden"): "versteckt",
    ("special of a mod", "variant"): "Variante",
    "{owned} of {total} owned": "{owned} von {total} im Besitz",
    "{owned} of {total} collected": "{owned} von {total} gesammelt",
    "read {date}": "gelesen am {date}",
    "Nothing is recorded yet. Double-click a row to enter what you hold, or read a file in with the command “wf upgrades import FILE”.":
        "Noch ist nichts erfasst. Trag mit Doppelklick auf eine Zeile ein, was du hast, oder lies eine Datei mit dem Befehl „wf upgrades import FILE“ ein.",
    "Owned": "Im Besitz",
    "Missing": "Fehlt",
    "Search mods...": "Mods suchen...",
    "Search arcanes...": "Arkana suchen...",
    "Max": "Max",
    "Have": "Bestand",
    "Copies": "Stück",
    "To max rank": "Bis Rang max",
    "rank not known": "Rang unbekannt",
    "×{count} (charges)": "×{count} (Ladungen)",
    "charges": "Ladungen",
    "Rank {rank}": "Rang {rank}",
    "{count} more": "noch {count}",
    "done": "fertig",
    "done, {count} spare": "fertig, {count} übrig",
    "checked {date}": "geprüft am {date}",
    "{count} mod(s) and arcane(s)": "{count} Mod(s) und Arkana",
    ("mod type", "Warframe"): "Warframe",
    ("mod type", "Primary"): "Primär",
    ("mod type", "Secondary"): "Sekundär",
    ("mod type", "Melee"): "Nahkampf",
    ("mod type", "Stance"): "Haltung",
    ("mod type", "Aura"): "Aura",
    ("mod type", "Sentinel"): "Wächter",
    ("mod type", "Kavat"): "Kavat",
    ("mod type", "Kubrow"): "Kubrow",
    ("mod type", "Helminth Charger"): "Helminth Charger",
    ("mod type", "Archwing"): "Archwing",
    ("mod type", "Arch-Gun"): "Archgewehr",
    ("mod type", "Arch-Melee"): "Arch-Nahkampf",
    ("mod type", "Railjack"): "Railjack",
    ("mod type", "Parazon"): "Parazon",
    ("mod type", "Requiem"): "Requiem",
    ("mod type", "Riven"): "Riven",
    ("mod type", "Operator"): "Operator",
    ("mod type", "Conclave"): "Konklave",
    ("mod type", "Flawed"): "Fehlerhaft",
    ("mod type", "Hidden"): "Versteckt",
    ("mod type", "Variant"): "Variante",
}

PLURALS: dict = {
    ("{n} row(s) will be put back as they were.",
     "{n} row(s) will be put back as they were."):
        ("{n} Zeile wird wiederhergestellt.", "{n} Zeilen werden wiederhergestellt."),
    ("{n} row(s) will be left alone: changed since this import.",
     "{n} row(s) will be left alone: changed since this import."):
        ("{n} Zeile bleibt, wie sie ist: seit diesem Import geändert.",
         "{n} Zeilen bleiben, wie sie sind: seit diesem Import geändert."),
    ("{n} row(s) already stand as before this import.",
     "{n} row(s) already stand as before this import."):
        ("{n} Zeile steht schon wie vor diesem Import.",
         "{n} Zeilen stehen schon wie vor diesem Import."),
    ("{n} mastery mark(s) will be kept: another import recorded them too.",
     "{n} mastery mark(s) will be kept: another import recorded them too."):
        ("{n} Meisterschaftsmarke bleibt: Ein anderer Import hat sie auch erfasst.",
         "{n} Meisterschaftsmarken bleiben: Ein anderer Import hat sie auch erfasst."),
    ("{n} day ago", "{n} days ago"): ("vor {n} Tag", "vor {n} Tagen"),
    ("{n} relic still drops it", "{n} relics still drop it"):
        ("noch in {n} Relikt", "noch in {n} Relikten"),
    ("Open next — {n} relic(s) can drop something you need",
     "Open next — {n} relic(s) can drop something you need"):
        ("Als Nächstes öffnen — {n} Relikt kann etwas Fehlendes hergeben",
         "Als Nächstes öffnen — {n} Relikte können etwas Fehlendes hergeben"),
    ("Open next — {shown} of {n} relic(s) can drop something you need",
     "Open next — {shown} of {n} relic(s) can drop something you need"):
        ("Als Nächstes öffnen — {shown} von {n} Relikt kann etwas Fehlendes hergeben",
         "Als Nächstes öffnen — {shown} von {n} Relikten können etwas Fehlendes hergeben"),
    ("Open now — {n} fissure(s)", "Open now — {n} fissure(s)"):
        ("Jetzt offen — {n} Riss", "Jetzt offen — {n} Risse"),
    ("Ready to build — {n} complete set(s)", "Ready to build — {n} complete set(s)"):
        ("Bereit zum Bauen — {n} vollständiges Set", "Bereit zum Bauen — {n} vollständige Sets"),
    ("1 picture, {size} MB", "{n} pictures, {size} MB"):
        ("1 Bild, {size} MB", "{n} Bilder, {size} MB"),
    ("{n} recording", "{n} recordings"):
        ("{n} Aufnahme",
         "{n} Aufnahmen"),
    ("{n} screenshot", "{n} screenshots"):
        ("{n} Bildschirmfoto",
         "{n} Bildschirmfotos"),
    ("{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of.", "{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of."):
        ("{n} Teil ging in die Schmiede: Diese Aufnahme zeigt fertige Gegenstände, die die letzte nicht zeigte, und ein Bau verbraucht sein Rezept. Wähle ab, was du doppelt hattest.",
         "{n} Teile gingen in die Schmiede: Diese Aufnahme zeigt fertige Gegenstände, die die letzte nicht zeigte, und ein Bau verbraucht sein Rezept. Wähle ab, was du doppelt hattest."),
    ("{n} tiles", "{n} tiles"):
        ("{n} Kachel",
         "{n} Kacheln"),
    ("{n} row(s) put back as they were.", "{n} row(s) put back as they were."):
        ("{n} Zeile wieder wie vorher.",
         "{n} Zeilen wieder wie vorher."),
    ("\"{reading}\"  —  {n} tile(s)", "\"{reading}\"  —  {n} tile(s)"):
        ("„{reading}“  —  {n} Kachel",
         "„{reading}“  —  {n} Kacheln"),
    ("{n} tiles claim to be this relic and they cannot all be right — the pictures say which", "{n} tiles claim to be this relic and they cannot all be right — the pictures say which"):
        ("{n} Kachel behauptet, dieses Relikt zu sein, und nicht alle können recht haben — die Bilder entscheiden",
         "{n} Kacheln behaupten, dieses Relikt zu sein, und nicht alle können recht haben — die Bilder entscheiden"),
    ("{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake.", "{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake."):
        ("{n} der verschiedenen Teile ist frei, weil sein Set schon gemeistert ist (unten markiert). Vom Kiosk kommt nichts zurück, schau also noch einmal hin, falls du doch eines für dich selbst bauen willst.",
         "{n} der verschiedenen Teile sind frei, weil ihr Set schon gemeistert ist (unten markiert). Vom Kiosk kommt nichts zurück, schau also noch einmal hin, falls du doch eines für dich selbst bauen willst."),
    ("Mastered sets — {total} ducats from {n} set(s)", "Mastered sets — {total} ducats from {n} set(s)"):
        ("Gemeisterte Sets — {total} Dukaten aus {n} Set",
         "Gemeisterte Sets — {total} Dukaten aus {n} Sets"),
    ("Week of {first} – {last}, published {published} · {n} week collected", "Week of {first} – {last}, published {published} · {n} weeks collected"):
        ("Woche {first} – {last}, veröffentlicht {published} · {n} Woche gesammelt",
         "Woche {first} – {last}, veröffentlicht {published} · {n} Wochen gesammelt"),
    ("{n} more set(s) miss more than {limit} parts; 0 lists them all.", "{n} more set(s) miss more than {limit} parts; 0 lists them all."):
        ("{n} weiterem Set fehlen mehr als {limit} Teile; 0 zeigt alle.",
         "{n} weiteren Sets fehlen mehr als {limit} Teile; 0 zeigt alle."),
    ("Saved {n} row(s) to {path}.", "Saved {n} row(s) to {path}."):
        ("{n} Zeile nach {path} gespeichert.",
         "{n} Zeilen nach {path} gespeichert."),
    ("{n} price(s) here are older than {age}.", "{n} price(s) here are older than {age}."):
        ("{n} Preis hier ist älter als {age}.",
         "{n} Preise hier sind älter als {age}."),
    ("{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again.", "{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again."):
        ("{n} Preis hier wurde von einer älteren Version des Trackers gespeichert; eine Abfrage holt ihn neu.",
         "{n} Preise hier wurden von einer älteren Version des Trackers gespeichert; eine Abfrage holt sie neu."),
    ("First fetches warframe.market's item list once: {n} part(s) are not in the stored one.", "First fetches warframe.market's item list once: {n} part(s) are not in the stored one."):
        ("Holt zuerst einmal die Gegenstandsliste von warframe.market: {n} Teil fehlt in der gespeicherten.",
         "Holt zuerst einmal die Gegenstandsliste von warframe.market: {n} Teile fehlen in der gespeicherten."),
    ("{count} of {n} parts have no price yet; Look up platinum prices asks for them.", "{count} of {n} parts have no price yet; Look up platinum prices asks for them."):
        ("Noch ohne Preis: {count} von {n} Teil; „Platinum-Preise nachschlagen“ fragt danach.",
         "Noch ohne Preis: {count} von {n} Teilen; „Platinum-Preise nachschlagen“ fragt danach."),
    ("{count} of {n} parts are not traded on warframe.market.", "{count} of {n} parts are not traded on warframe.market."):
        ("Nicht auf warframe.market gehandelt: {count} von {n} Teil.",
         "Nicht auf warframe.market gehandelt: {count} von {n} Teilen."),
    ("{count} of {n} parts had no seller on warframe.market at the last lookup.", "{count} of {n} parts had no seller on warframe.market at the last lookup."):
        ("Bei der letzten Abfrage ohne Verkäufer auf warframe.market: {count} von {n} Teil.",
         "Bei der letzten Abfrage ohne Verkäufer auf warframe.market: {count} von {n} Teilen."),
    ("{count} hour", "{count} hours"):
        ("{count} Stunde",
         "{count} Stunden"),
    ("dative", "{count} hour", "{count} hours"):
        ("{count} Stunde",
         "{count} Stunden"),
    # -- added with the fixes of the click-through of 1.7 -------------------
    ('{n} row(s) left alone: changed since this import.', '{n} row(s) left alone: changed since this import.'):
        ('{n} Zeile unverändert gelassen: seit diesem Import geändert.',
         '{n} Zeilen unverändert gelassen: seit diesem Import geändert.'),
    ('{n} row(s) already stood as before this import.', '{n} row(s) already stood as before this import.'):
        ('{n} Zeile stand schon wie vor diesem Import.',
         '{n} Zeilen standen schon wie vor diesem Import.'),
    ('{n} mastery mark(s) kept: another import recorded them too.', '{n} mastery mark(s) kept: another import recorded them too.'):
        ('{n} Meisterschaftsmarke bleibt: ein anderer Import hat sie auch erfasst.',
         '{n} Meisterschaftsmarken bleiben: ein anderer Import hat sie auch erfasst.'),
    # -- words for a first-time user --
    ('inventory import {n} day old', 'inventory import {n} days old'):
        ('Inventar-Import {n} Tag alt', 'Inventar-Import {n} Tage alt'),
    ('mastery import {n} day old', 'mastery import {n} days old'):
        ('Meisterschafts-Import {n} Tag alt', 'Meisterschafts-Import {n} Tage alt'),
    ('vault status {n} day old', 'vault status {n} days old'):
        ('Tresor-Status {n} Tag alt', 'Tresor-Status {n} Tage alt'),
    ('{n} copy stays for its recipe.', '{n} copies stay for its recipe.'):
        ('{n} Stück bleibt fürs Rezept.', '{n} Stück bleiben fürs Rezept.'),
    ('Mark {n} spare {name} as gone?', 'Mark all {n} spare {name} as gone?'):
        ('{n} übriges {name} als weg eintragen?', 'Alle {n} übrigen {name} als weg eintragen?'),
    ('{n} reading was never opened and will be skipped rather than guessed at.', '{n} readings were never opened and will be skipped rather than guessed at.'):
        ('{n} Lesung wurde nie geöffnet und wird übersprungen, statt geraten zu werden.', '{n} Lesungen wurden nie geöffnet und werden übersprungen, statt geraten zu werden.'),
    ('It is your only spare copy. What its set still needs stays on the shelf.', '1 of your {n} spare copies goes. What its set still needs stays on the shelf.'):
        ('Es ist dein einziges übriges Stück. Was sein Set noch braucht, bleibt im Regal.', '1 deiner {n} übrigen Stücke geht. Was das Set noch braucht, bleibt im Regal.'),
    ("{n} copy", "{n} copies"): ("{n} Stück", "{n} Stück"),
    ("{price}p (only {n} offer)", "{price}p (only {n} offers)"):
        ("{price}p (nur {n} Angebot)", "{price}p (nur {n} Angebote)"),
    ("only {n} offer", "only {n} offers"):
        ("nur {n} Angebot", "nur {n} Angebote"),
    # -- the pages Mods and Arcanes under Trading --
    ('Old prices: {n} row here was checked more than {age} ago, the oldest on {date}. Do not take it for today’s price.', 'Old prices: {n} rows here were checked more than {age} ago, the oldest on {date}. Do not take them for today’s prices.'):
        ('Alte Preise: {n} Zeile hier wurde vor mehr als {age} geprüft, die älteste am {date}. Das ist kein heutiger Preis.', 'Alte Preise: {n} Zeilen hier wurden vor mehr als {age} geprüft, die älteste am {date}. Das sind keine heutigen Preise.'),
    ('{n} row here shows a price that came with the program, checked {dates}.', '{n} rows here show a price that came with the program, checked {dates}.'):
        ('{n} Zeile hier zeigt einen Preis, der mit dem Programm kam, geprüft {dates}.', '{n} Zeilen hier zeigen einen Preis, der mit dem Programm kam, geprüft {dates}.'),
    ('{n} copy under {price}p is listed as well.', '{n} copies under {price}p are listed as well.'):
        ('{n} Exemplar unter {price}p steht mit in der Liste.', '{n} Exemplare unter {price}p stehen mit in der Liste.'),
    ('{n} more copy under {price}p', '{n} more copies under {price}p'):
        ('{n} weiteres Exemplar unter {price}p', '{n} weitere Exemplare unter {price}p'),
    ('{n} full stack {price}p', '{n} full stacks {price}p each'):
        ('{n} voller Stapel {price}p', '{n} volle Stapel je {price}p'),
}
