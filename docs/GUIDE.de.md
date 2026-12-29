# Warframe Tracker

Diese Anleitung gibt es auch auf Englisch (`GUIDE.pdf`).

Ein Linux-Programm für Warframe, das eine Frage schnell beantwortet: **Welche
Belohnung soll ich nehmen?**

Am Ende eines Void-Riss-Laufs gibt dir das Spiel 15 Sekunden, um eine von bis
zu 4 Belohnungen zu wählen. Drücke eine Taste, und das Programm liest diesen
Bildschirm. Es ordnet die Möglichkeiten nach dem, was du schon besitzt: Macht
das Teil ein Set voll, lohnt es sich für Dukaten, bekommst du es auch anders.
Die Antwort erscheint im Fenster des Programms und, über den
Belohnungsbildschirm gezeichnet, im Spiel.

![Der Belohnungsbildschirm eines Void-Riss-Laufs im Spiel, mit vier Belohnungen zur Auswahl. Die Spielernamen sind geschwärzt.](guide-de/reward-screen.png)

Das ist der Belohnungsbildschirm im Spiel (die Spielernamen sind für diese
Anleitung geschwärzt). Einen Tastendruck später hat das Programm ihn gelesen:

![Die Seite Belohnungen nach dem Druck auf die Taste bei diesem Bildschirm: Ein grünes Band nennt die beste Belohnung, und je eine Karte pro Belohnung nennt die Gründe.](guide-de/rewards-result.png)

Diese Anleitung ist für Leute, die neu bei Linux sind. Sie beginnt mit dem
Archiv, das du bekommen oder heruntergeladen hast, und endet bei deinem ersten
Belohnungsbildschirm und deinem Inventar im Programm. Jedes Fachwort wird beim
ersten Mal erklärt. Wenn du nicht weiterkommst, lies **Fehler finden** weiter
unten und frage die Person, die dir das Programm gegeben hat, oder die Stelle,
von der du es heruntergeladen hast.

## Was du brauchst

- **Ein Linux auf Arch-Basis** (ein Linux, das Programme mit dem Befehl
  `pacman` installiert). Getestet wurde es unter Garuda Linux mit der
  Oberfläche KDE Plasma (Version 6.7, unter Wayland, der neueren Art, wie
  Linux Fenster zeichnet). Reines Arch und EndeavourOS benutzen dieselben
  Pakete und sollten funktionieren. Ausprobiert hat das noch niemand. Für ein
  Linux ohne `pacman`, etwa Bazzite, sieh unter **Systeme ohne pacman** im
  Abschnitt **Installieren** nach.
- **Warframe über Steam** (Steam führt Windows-Spiele unter Linux mit einem
  Teil namens Proton aus), mit der **Spielsprache auf Englisch, Deutsch,
  Französisch, Spanisch, Italienisch, Portugiesisch, Polnisch oder Türkisch**.
  Ein Spiel in einer dieser Sprachen wird auf dem Belohnungsbildschirm und beim
  Import des Inventars gelesen, und Teile und Relikte heißen so, wie das Spiel
  sie nennt (siehe **Spielsprache** unten). Welches Relikt deins war, kommt in
  jeder Sprache außer Englisch aus einer schwächeren Zeile im Log des Spiels.
  Im laufenden Spiel wurde das
  Programm bisher nur mit englischem Spiel benutzt; ein deutsches Spiel wurde
  an Bildern und Aufnahmen gelesen und ist im laufenden Spiel noch nicht
  ausprobiert. Die anderen 6 wurden nur an Bildern aus öffentlichen Videos
  gemessen: Der Belohnungsbildschirm wurde dort gut gelesen, das Inventar
  deutlich schlechter.
- **Das Spiel in einem Fenstermodus**, nicht im exklusiven Vollbild. Das
  Programm liest das Fenster des Spiels, und dafür muss es ein Fenster finden.
  Suche die Anzeigeart in den Grafikoptionen des Spiels und wähle eine
  Einstellung mit Fenster oder randlos. Der genaue Wortlaut im Menü des Spiels
  ist hier nicht festgehalten. Exklusives Vollbild wurde nicht ausprobiert.
- **Ein Spielfenster im Format 16:9** (zum Beispiel 1920x1080 oder
  3840x2160). Die Stellen, die das Programm auf dem Belohnungsbildschirm liest,
  wurden bei 16:9 ausgemessen. Das Lesen des Inventars wurde mit 4K-Bildern
  geschrieben und getestet. Bei 1920x1080 wurde es mit verkleinerten
  4K-Bildern und mit zwei echten Aufnahmen der Ansicht **Verkaufen** eines
  deutschen Spiels getestet, nicht mit echten 1080p-Aufnahmen der englischen
  Reiter des Inventars. Wenn es viele Namen falsch liest, sag der Person, die
  dir das Programm gegeben hat, oder der Stelle, von der du es heruntergeladen
  hast, Bescheid.
- **Eine Internetverbindung** für den ersten Download der Spieldaten, für
  spätere Aktualisierungen davon, für die Liste der Risse, die wöchentlichen
  Riven-Preise, die Preise von Mods und Arkana und ein paar freiwillige
  Abfragen (siehe **Was das Programm
  über das Netz sendet**).
- **1 oder 2 Monitore.** Siehe den nächsten Abschnitt.

### Ein Monitor oder zwei

Das Programm ist ein gewöhnliches Fenster. Es springt nie von selbst nach
vorne, weil dir das mitten in einer Mission die Tastatur wegnehmen würde.

- **Mit 2 Monitoren** legst du das Programm auf den zweiten. Es aktualisiert
  sich, wenn du den Hotkey drückst, und du siehst die Antwort sofort.
- **Mit 1 Monitor** liegt das Fenster des Programms hinter dem Spiel. Nachdem
  du den Hotkey gedrückt hast, musst du innerhalb der 15 Sekunden selbst dorthin
  wechseln, zum Beispiel mit Alt+Tab (der üblichen Tastenkombination zum
  Wechseln der Fenster), oder du schaust nach der Mission hinein. Nichts holt es
  für dich nach vorne. Dieser Aufbau mit einem Monitor wurde noch nicht
  getestet, sieh ihn also als unbewiesen an.

## Installieren

Du hast eine Datei namens `warframe-tracker.tar.gz` bekommen. Das ist ein
**Archiv**: eine Datei, die viele Dateien enthält, ähnlich einer Zip-Datei.

Darin liegen diese Anleitung als `GUIDE.de.pdf` und die Liste der Änderungen als
`PATCHNOTES.de.pdf`, beide auch auf Englisch (`GUIDE.pdf`, `PATCHNOTES.pdf`).
Das Installationsprogramm spricht Deutsch, wenn das System auf Deutsch
eingestellt ist, und sonst Englisch.

### 1. Archiv speichern und entpacken

1. Speichere die Datei in deinem **Ordner** `Downloads` (ein Ordner ist ein Ort,
   der Dateien enthält).
2. Öffne den Dateimanager. Unter KDE heißt er **Dolphin**.
3. Klicke mit der rechten Maustaste auf das Archiv, wähle **Entpacken** und
   dann **Hierher entpacken**. Daneben erscheint ein neuer Ordner namens
   `warframe-tracker`.
4. Verschiebe den Ordner dorthin, wo du ihn behalten willst, zum Beispiel in
   deinen persönlichen Ordner (den Dolphin als **Persönlicher Ordner** zeigt,
   benannt nach deinem Benutzer). Das Installationsprogramm merkt sich, wo der
   Ordner liegt, also **verschiebe ihn später nicht, ohne das
   Installationsprogramm noch einmal zu starten**.

**Download prüfen** (die Minute lohnt sich). Die Release-Seite, von der du das
Archiv hast, zeigt seine **SHA-256**, eine lange Reihe aus Buchstaben und
Ziffern, die für jede Datei anders ist. Tippe in einem Terminal Folgendes ein
und drücke die Eingabetaste:

```
cd ~/Downloads
sha256sum warframe-tracker.tar.gz
```

Die Reihe, die es ausgibt, muss dieselbe sein wie auf der Release-Seite. Ist sie
es nicht, führe nichts aus dem Archiv aus: Lösche es und lade es neu herunter.

### 2. Ein Terminal in diesem Ordner öffnen

Ein **Terminal** ist ein Fenster, in das du Befehle tippst und sie mit der
Eingabetaste ausführst. Das Installationsprogramm wird dort gestartet, weil es
dich nach deinem Passwort fragen muss.

1. Öffne in Dolphin den Ordner `warframe-tracker`.
2. Klicke mit der rechten Maustaste auf eine leere Stelle im Ordner und wähle
   **Terminal hier öffnen**.

Es öffnet sich ein Fenster mit einer Textzeile, die auf dich wartet. Dort
tippst du.

Findest du diesen Menüeintrag nicht, öffne das Programm **Konsole** (unter KDE:
Alt+Leertaste drücken, `konsole` eintippen, Eingabetaste) und tippe `cd ` und
dahinter den Ordner, zum Beispiel `cd ~/warframe-tracker`, dann die
Eingabetaste. `cd` heißt „wechsle in diesen Ordner“, und `~` steht für deinen
persönlichen Ordner.

### 3. Das Installationsprogramm starten

Tippe Folgendes ein und drücke die Eingabetaste:

```
./install.sh
```

Das Installationsprogramm macht 4 Dinge:

1. Es installiert die fehlenden **Pakete**. Ein Paket ist ein fertiges Programm
   oder eine fertige Programmbibliothek, die Linux für dich installiert. Nur
   dieser Schritt braucht `sudo`, das einen Befehl mit Administratorrechten
   ausführt. Es fragt nach deinem Passwort. **Während du das Passwort tippst,
   wird nichts angezeigt.** Das ist normal. Tippe es ein und drücke die
   Eingabetaste. Danach fragt `pacman` eventuell „Installation fortsetzen?
   [J/n]“. Drücke die Eingabetaste.
2. Wenn du noch nicht in der **input-Gruppe** bist, fragt es **„(dein Name)
   jetzt in die Gruppe input aufnehmen? [j/N]“**. Tippe `j` und drücke die
   Eingabetaste. Die **input-Gruppe** ist eine Liste von Benutzern, denen Linux
   erlaubt, die Tastatur direkt zu lesen. Das Programm braucht das, um deinen
   Hotkey zu hören, während Warframe die Tastatur hat. Wer in der Gruppe ist,
   dessen Programme können Tastendrücke lesen. Das Programm lauscht nur auf
   seine eine Taste und, solange das Belohnungs-Overlay steht, auf Linksklicks
   der Maus; es hält nichts fest außer der Karte, die du gewählt hast (siehe
   **Was das Programm über das Netz sendet**).
3. Es legt einen Menüeintrag namens „Warframe Tracker“ an (in der Gruppe
   „Spiele“).
4. Es legt zwei kurze Befehle an, `wf` und `wf-gui`, die du in einem Terminal
   eintippen kannst. Sie funktionieren nach der Anmeldung im nächsten Schritt.

Am Ende fragt es **„Warframe Tracker jetzt starten? [J/n]“**. Drücke die
Eingabetaste, um ihn zu starten, oder tippe `n`, um ihn später zu starten.

Du kannst `./install.sh` jederzeit erneut starten. Es macht nur, was fehlt.

Wenn „Permission denied“ (Zugriff verweigert) erscheint, tippe stattdessen
`bash install.sh`.

**Doppelklick auf `install.sh`** geht auch. Wähle **Starten**, wenn Dolphin
fragt. Das Installationsprogramm öffnet selbst ein Terminalfenster und lässt es
offen, bis du die Eingabetaste drückst, damit du lesen kannst, was es getan hat.

### 4. Einmal abmelden und wieder anmelden

Die Gruppe `input` gilt erst ab deiner nächsten Anmeldung. **Melde dich einmal
vom Desktop ab und wieder an** (ein Neustart tut es auch). Bis dahin kann der
Hotkey die Tastatur nicht hören. Die Seite Einrichtung des Programms zeigt, ob
sie schon gilt.

Beim Abmelden werden alle Programme geschlossen, auch das Spiel, also mach das
vor dem Spielen. Hast du das Programm am Ende der Installation gestartet,
kannst du vorher auf der Seite Einrichtung **Spieldaten herunterladen** drücken
(Karte 1 unten). Für die Wahl des Hotkeys (Karte 3) brauchst du die neue
Anmeldung.

### Später starten

Unter KDE: Drücke **Alt+Leertaste** (das öffnet KRunner, das Suchfeld von KDE),
tippe `warframe tracker` ein, prüfe, dass der markierte Eintrag „Warframe
Tracker“ ist und nicht das Spiel, und drücke die Eingabetaste. Auf anderen
Oberflächen öffnest du das Anwendungsmenü und suchst unter **Spiele** nach
„Warframe Tracker“. Oder tippe `wf-gui` in einem Terminal.

### Systeme ohne pacman (der tragbare Download)

Manche Linux-Systeme haben kein `pacman` oder lassen dich das System nicht
ändern (Bazzite und andere „atomare“ Systeme). Für sie gibt es ein zweites,
größeres Archiv, `warframe-tracker-portable-x86_64.tar.gz`. Es bringt sein
eigenes Python, die Python-Pakete und die Texterkennung (tesseract, mit den 8
Sprachen, die das Programm liest) mit, sodass das Installationsprogramm nichts auf deinem System
installiert. Es braucht einen 64-Bit-Prozessor von Intel oder AMD.

**Dieser Download ist neu.** Er wurde in einer Kopie des Systems Bazzite ohne
Bildschirm ausprobiert. Der Hotkey, das Lesen des Spielfensters, die Overlays
über dem Spiel und die Benachrichtigungen wurden nicht auf einem echten
Bazzite-Rechner ausprobiert.

Folge den Schritten oben, mit diesen Unterschieden:

- Die Datei hat den längeren Namen. Der Ordner, den sie entpackt, heißt trotzdem
  `warframe-tracker`.
- `./install.sh` fragt nach keinen Paketen. Es prüft nur, ob das System hat, was
  das Programm von ihm ausleiht, und gibt für alles Fehlende eine Zeile
  `WARNUNG` aus.
- Für die **input-Gruppe** führt es `ujust add-user-to-input-group add` aus, wenn
  das System `ujust` hat (Bazzite hat es). Es fragt eventuell nach deinem
  Passwort. Danach einmal ab- und wieder anmelden, wie oben.
- Um die Frage zur input-Gruppe ohne Terminal zu beantworten, starte
  `./install.sh --add-input-group`. Es fügt dich ohne Rückfrage hinzu, nimm es
  also nur, wenn du mit dem einverstanden bist, was unter **Das
  Installationsprogramm starten**, Punkt 2, über die Gruppe steht.

Zum Aktualisieren entpackst du das neue tragbare Archiv und startest daraus
`./install.sh`, wie unter **Aktualisieren** beschrieben. Zum Entfernen startest
du `./install.sh --uninstall` und verschiebst dann den Ordner
`warframe-tracker` in den Papierkorb; das Installationsprogramm gibt aus, was
du sonst noch entfernen kannst. Beim Aktualisieren nimm wieder das tragbare
Archiv, nicht das kleinere.

## Erster Start: die Seite Einrichtung

Das Programm öffnet sich auf der Seite **Einrichtung**, solange ein nötiger
Schritt noch offen ist. Die Seite zeigt, was es braucht, eine Karte je Schritt,
mit einem Statuswort rechts, etwa **Fertig**, **Offen**, **Hinweis**,
**Wartet** oder **Nicht gefunden**. Die ersten 3 Schritte sind nötig. Die
anderen helfen nur. Arbeite die Seite von oben nach unten ab.

Der Knopf **Anleitung öffnen** oben öffnet diese Anleitung als PDF
(`GUIDE.de.pdf` im Programmordner).

![Die Seite Einrichtung beim ersten Start: 3 nötige Schritte sind offen, und jede Karte hat einen Knopf.](guide-de/setup-first-start.png)

Die Karten wechseln nach und nach auf **Fertig**. Auf dieser Seite sind
Spieldaten und Taste schon da, und sie wartet auf die Anmeldung, mit der der
Tastaturzugriff gilt:

![Die Seite Einrichtung auf halbem Weg: zwei Karten sind fertig, eine wartet auf eine neue Anmeldung.](guide-de/setup-part-way.png)

### Karte 1: Spieldaten

Das Programm braucht die Namen aller Gegenstände und Relikte, um einen
Belohnungsbildschirm zu erkennen. Drücke **Spieldaten herunterladen**. Es holt
sie von Digital Extremes (den Machern von Warframe) und baut eine lokale
Datenbank (eine Datei auf deinem Rechner, die die Daten enthält). Beobachte das
Log unter dem Knopf, bis dort **Fertig.** steht. Später steht auf dem Knopf
**Spieldaten aktualisieren**.

![Karte 1 mit dem Knopf Spieldaten herunterladen.](guide-de/card-data.png)

### Karte 2: Zugriff auf die Tastatur

Diese Karte zeigt, ob das Programm die Tastatur lesen darf. Wenn du auf die
Frage zur input-Gruppe `j` geantwortet und dich neu angemeldet hast, steht dort
**Fertig**.

- Steht dort, dass du in der Gruppe bist, die Sitzung aber älter ist, dann melde
  dich einmal ab und wieder an.
- Zeigt die Karte einen Befehl, fehlt die Gruppe. Drücke **Kopieren**, öffne ein
  Terminal, füge den Befehl ein (in Konsole: Strg+Umschalt+V) und drücke die
  Eingabetaste. Er fragt nach deinem Passwort. Dann melde dich einmal ab und
  wieder an. Die Karte zeigt im Befehl deinen eigenen Benutzernamen; das Bild
  unten zeigt `player`.

![Karte 2, wenn die Gruppe fehlt: ein Befehl zum Ausführen und ein Knopf zum Kopieren.](guide-de/card-input-missing.png)

![Karte 2, wenn du der Gruppe beigetreten bist, dich aber noch nicht neu angemeldet hast.](guide-de/card-input-pending.png)

### Karte 3: Hotkey

Der **Hotkey** ist die Taste, die du auf dem Belohnungsbildschirm drückst. Nimm
eine, die du beim Spielen erreichst und die weder das Spiel noch dein Desktop
benutzt. Beispiele: F8, Pause, Rollen (Scroll Lock). Hat deine Tastatur keine
davon (manche Laptops), geht auch jede andere Taste, die du nie benutzt. Das
Programm lauscht nur auf die Taste. Das Spiel bekommt sie trotzdem.

1. Drücke **Taste wählen...**. Auf der Karte steht „Drücke jetzt die Taste, die du
   benutzen willst. Esc bricht ab.“
2. Drücke die gewünschte Taste. Die Karte zeigt ihren Namen, zum Beispiel `F8`,
   und speichert sie. Den technischen Namen der Taste musst du nicht kennen.
3. Jetzt steht auf der Karte „F8 ist gespeichert. Drücke sie jetzt, um zu
   prüfen, ob sie ankommt.“ Drücke dieselbe Taste noch einmal. Dann steht dort
   **F8 empfangen. Diese Taste kommt an.**

Esc bricht die Wahl ab. Du kannst jederzeit eine andere Taste wählen, sie gilt
sofort, ohne Neustart. **Taste testen** wiederholt die Prüfung später. Wählst
du eine Taste, die Warframe vermutlich selbst benutzt (Umschalt, Strg, Alt, ein
Buchstabe, eine Ziffer, Leertaste, Eingabe oder Tab), wird sie trotzdem
gespeichert, und die Karte sagt das.

Die Prüfung auf dieser Karte geht mit jedem Fenster im Vordergrund, auch mit dem
des Programms. Beim Lesen eines Belohnungsbildschirms ist das anders: Dort tut
die Taste nur etwas, während das Warframe-Fenster die Tastatur hat. An anderer
Stelle gedrückt, wird sie ignoriert.

![Karte 3, die auf einen Tastendruck wartet.](guide-de/card-hotkey-waiting.png)

![Karte 3, nachdem die Taste gehört wurde: F8 empfangen.](guide-de/card-hotkey-received.png)

### Karte 4: Spiel-Log (EE.log)

Warframe schreibt beim Laufen eine Logdatei namens `EE.log`. Sie sagt dem
Programm, welche Relikte dein Team geöffnet hat, damit es die möglichen Namen
eingrenzen kann, und welches Relikt du selbst ausgerüstet hast, damit das
richtige aus deinem Vorrat abgezogen wird. Diese Karte ist nicht nötig, hilft
aber.

- **Fertig** zeigt die gefundene Datei.
- **Woanders gefunden** heißt: Die Datei liegt nicht dort, wo die Einstellungen
  sie erwarten, aber das Programm hat sie an einem anderen Ort gefunden, an dem
  Steam Spiele ablegt: auf einem anderen Laufwerk oder in der Flatpak-Version von
  Steam (Steam, anders installiert). Drücke **Diese Datei nehmen**.
- **Nicht gefunden** heißt: Sie ist nirgends, wo das Programm gesucht hat. Starte
  das Spiel einmal, denn es schreibt die Datei beim Laufen. Steht dort dann noch
  **Nicht gefunden**, wähle die Datei selbst mit **Datei wählen...**.

![Karte 4 mit gefundenem Log.](guide-de/card-log.png)

### Karte 5: Spielfenster

Diese Karte prüft nur, ob das Programm das Warframe-Fenster findet. Dafür muss
das Spiel laufen. **Läuft nicht** ist in Ordnung, bis du das Spiel startest.
Sobald es läuft, steht dort **Fertig** und die Größe des Fensters.

![Karte 5, während das Spiel nicht läuft.](guide-de/card-window-absent.png)

![Karte 5, während das Spiel läuft.](guide-de/card-window-found.png)

### Karte 6: Erster Belohnungsbildschirm

Die Karten 1 bis 3 sind alles, was du brauchst, um einen Belohnungsbildschirm zu
lesen. Diese Karte zeigt das Ergebnis vom letzten Mal, als du den Hotkey auf
einem Belohnungsbildschirm gedrückt hast: wie viele Namen erkannt wurden. Bis
dahin steht dort **Wartet**. Kamen die Namen falsch heraus, bietet sie einen
Knopf an (siehe **Dein erster Belohnungsbildschirm**).

![Karte 6, bevor ein Belohnungsbildschirm gelesen wurde.](guide-de/card-reward-waiting.png)

### Karte 7: Dein Inventar

Das Programm ordnet Belohnungen danach, was du besitzt, also muss es dein
Inventar kennen. Diese Karte zeigt, was der letzte Import gefunden hat, und
einen Knopf zur Seite Import (siehe **Dein Inventar erfassen**). Bis du
importiert hast, steht dort **Noch nicht**.

![Karte 7 nach einem Import: die Anzahlen und ein Knopf zum erneuten Importieren.](guide-de/card-inventory-held.png)

Sind die 3 nötigen Schritte erledigt, wird die Zeile oben grün und sagt dir, was
als Nächstes zu tun ist.

![Die Seite Einrichtung, wenn alles erledigt ist.](guide-de/setup-done.png)

Auf der Seite **Belohnungen** steht **Noch nicht bereit**, bis die nötigen
Schritte erledigt sind, und es gibt dort den Knopf **Einrichtung öffnen**, der
dich hierher zurückbringt.

![Die Seite Belohnungen, bevor die Einrichtung fertig ist.](guide-de/rewards-not-ready.png)

## Dein erster Belohnungsbildschirm

Das ist ein guter erster Test für den Hotkey. Nützlich wird die Rangfolge erst,
wenn das Programm weiß, was du besitzt: Bis du dein Inventar erfasst hast
(nächstes Kapitel), sieht für das Programm jedes Teil fehlend aus.

1. **Lass das Programm laufen** und starte Warframe in einem Fenstermodus. Ist
   das Programm bereit, steht auf der Seite Belohnungen **Bereit** und dein
   Hotkey.

    ![Die Seite Belohnungen, bereit und auf einen Lauf wartend.](guide-de/rewards-ready.png)

2. Spiele eine Void-Riss-Mission mit einem Relikt. (Die Seite Risse zeigt die
   Missionen, die gerade offen sind.)
3. Wenn am Ende der Mission der **Belohnungsbildschirm** erscheint, drücke
   deinen Hotkey. Du hast etwa 15 Sekunden.
4. Sieh dir die Seite **Belohnungen** des Programms an (siehe **Ein Monitor oder
   zwei**).

Die Seite zeigt ein grünes Band, **NIMM 1 — Name** für die beste Möglichkeit,
und je eine Karte pro Belohnung mit den Gründen. Die Wörter auf den Karten
bedeuten:

| Auf der Karte | Bedeutung |
| --- | --- |
| `3/4 Teile` | Du hast 3 der 4 Teile dieses Sets. |
| `MACHT SET VOLL` | Dieses Teil ist das letzte, das dem Set fehlt. |
| `FEHLT` | Du hast dieses Teil nicht. |
| `IM BESITZ ×2` | Du hast von diesem Teil schon 2. |
| `GEBAUT` | Du hast den Gegenstand schon gebaut. |
| `noch nicht gemeistert` / `schon gemeistert` | Ob das Leveln dieses Gegenstands noch Meisterschaftspunkte bringt. |
| `45 Dukaten` | Was das Teil am Dukaten-Kiosk wert ist. |
| `Platinum: 15` | Was Verkäufer auf warframe.market, einer Handelsseite, dafür verlangen (siehe unten). Dahinter sagt `oft verkauft` oder `selten verkauft`, wie viel das Teil dort gehandelt wird. |
| `deine Relikte: ~30%` | Die Chance, dass dir das Öffnen der Relikte, die du hast, dieses Teil gibt. |
| `KNAPP`, `SONST NIRGENDS` | Das Teil ist schwer oder gar nicht auf anderem Weg zu bekommen, zum Beispiel weil seine Relikte im Tresor sind (sie fallen nicht mehr). |
| `im Tresor` | Kein Relikt, das noch fällt, gibt dieses Teil, ob du es hast oder nicht. |

Auf jedem Bildschirm sind der höchste Platinum-Preis, die meisten Dukaten und
die kleinste Chance aus deinen Relikten in der Farbe geschrieben, die für den
besten Wert einer Zeile eingestellt ist (Grün, solange du auf der Seite
**Overlays** keine andere wählst, siehe **Belohnungs-Overlay**). So siehst du,
welche Karte jeweils vorn liegt, auch wenn es nicht die empfohlene ist.

![Die Seite Belohnungen mit einem Ergebnis.](guide-de/rewards-result.png)

Steht im Band **NEU LESEN**, konnte das Programm den Bildschirm nicht lesen, und
die Zeile darunter sagt, warum. Die Karten des vorigen Bildschirms verschwinden,
damit keine alte Antwort darunter stehen bleibt. Drücke den Hotkey noch einmal,
solange der Belohnungsbildschirm noch da ist.

**Der Platinum-Preis.** Zuerst kommt die Empfehlung. Dann fragt das Programm
warframe.market nach den Preisen, die es noch nicht hat, einen nach dem anderen,
und trägt sie ein, wenn die Antworten ankommen, meist innerhalb weniger
Sekunden. Ein Preis, den das Programm in den letzten 7 Tagen geholt hat, ist
sofort da. Der Preis zählt auch in der Empfehlung (siehe **So entscheidet die
Empfehlung**): Kommt ein Preis an und ist nun eine andere Karte die bessere,
wandern das grüne Band und der Rahmen dorthin. Die beiden Karten sagen dann, was
passiert ist: Auf der jetzt empfohlenen steht **neu: wegen Platinum-Preis**, auf
der zuerst empfohlenen **zuerst empfohlen**. Über dem Spiel stehen dieselben
Wörter in einem kleinen Kasten unter den Zeilen dieser Karten, und um die erste
bleibt ein dünner gestrichelter Rahmen; wandert die Empfehlung zu ihr zurück,
verschwindet das alles. Sobald du gesagt hast, welche Karte du genommen hast,
bewegt sich nichts mehr. Die Zahl ist die mittlere (der
Median) aus bis zu 5 Angeboten von Verkäufern, die gerade online sind, damit ein
einziges sehr billiges Angebot sie nicht bestimmt. Statt einer Zahl kann in der
Zeile stehen:

| Auf der Karte | Bedeutung |
| --- | --- |
| `Platinum: wird geholt` | Die Antwort ist noch nicht da. |
| `Platinum: kein Verkäufer` | Das Teil wird dort gehandelt, aber als das Programm zuletzt fragte, hat niemand verkauft. |
| `Platinum: nicht handelbar` | warframe.market handelt es nicht, zum Beispiel Forma. |
| `Platinum: Markt nicht erreichbar` | Das Programm hat gefragt und keine brauchbare Antwort bekommen, zum Beispiel weil keine Verbindung besteht. Unten steht, wann ein zweiter Druck hilft. |
| `Platinum: Abfragen pausiert` | warframe.market hat vor Kurzem eine Anfrage abgelehnt, deshalb fragt das Programm vorerst nichts (siehe **Platinum-Preise**). |

Hinter der Zahl kann die Zeile sagen, wie oft das Teil dort gehandelt wird:
`Platinum: 7  ·  oft verkauft` für etwa das oberste Viertel der Prime-Teile (37
Verkäufe am Tag oder mehr), `Platinum: 3  ·  selten verkauft` für etwa das
unterste Fünftel (weniger als 9 am Tag), dazwischen nichts. Gezählt wird der
Durchschnitt der letzten 30 Tage, die warframe.market zeigt. Das Programm holt
diese Zahl erst, wenn alle Preise da sind, mit einer Anfrage je Teil, behält die Zahl so
lange wie einen Preis, und in der Empfehlung zählt sie nicht. Die Grenzen und
der Schalter sind `market_often_sold_per_day`, `market_rarely_sold_per_day` und
`market_trade_counts` im Abschnitt `[sources]` der Konfigurationsdatei.

Nach **Markt nicht erreichbar** kannst du den Hotkey noch einmal drücken,
solange der Bildschirm da ist, und das Programm fragt noch einmal. Das tut es
nicht, wenn die Seite nur für dieses Teil mit einem Fehler geantwortet hat oder
wenn sich die Liste der Gegenstände der Seite nicht holen ließ: Dann lässt der
Belohnungsbildschirm das 6 Stunden lang in Ruhe. **Platinum-Preise
nachschlagen** auf Dukaten, Ich suche oder Ich biete fragt trotzdem, wenn das
Teil auf der Liste steht.

Eine Karte, deren Name nicht erkannt wurde, hat keine Preiszeile. Um die Preise
auszuschalten, öffne die Einstellungen, Reiter **Belohnungen**, Gruppe
**Platinum-Preise**, und entferne den Haken bei **Platinum-Preise für den
Belohnungsbildschirm nachschlagen**. Es gilt ab dem nächsten Druck auf den
Hotkey.

Die Empfehlung wird auch über das Spiel selbst gezeichnet (siehe
**Belohnungs-Overlay** unten). Ist das ausgeschaltet oder kann das Programm sie
nicht zeichnen, erscheint sie stattdessen als Benachrichtigung auf dem Desktop
(zum Beispiel `NIMM 2 — Gauss Prime Blueprint`, darunter die Merkmale der Karte,
ohne Preise), damit du sie siehst, ohne das Fenster zu wechseln. Sie wird einmal
geschickt: Ein Preis, der später ankommt, ändert die Seite **Belohnungen**, nicht die Benachrichtigung. Solange das Overlay zu sehen ist, wird keine
Benachrichtigung geschickt. Ein Lesen, das fehlschlug oder keinen Namen fand,
zeigt stattdessen **Belohnungsbildschirm nicht lesbar**. Zum Ausschalten
entfernst du unter Einstellungen, Aufnahme, den Haken bei **Empfehlung als
Desktop-Benachrichtigung anzeigen**.

Unter KDE braucht das eine Einstellung. Standardmäßig hält KDE
Benachrichtigungen zurück, solange ein Vollbildfenster den Fokus hat, und das
randlose Fenster des Spiels zählt als solches. Öffne die
**Systemeinstellungen** → **Benachrichtigungen**, und entferne unter
**„Nicht stören“-Modus**, **Automatisch aktivieren**, den Haken bei **Während
eine Vollbildanwendung fokussiert ist**. Solange er gesetzt ist, weisen ein
Hinweis unter Einstellungen, Reiter Aufnahme, und eine Zeile in `wf doctor`
darauf hin.

### So entscheidet die Empfehlung

Das Programm vergleicht die Möglichkeiten Frage für Frage, und die erste Frage,
die zwei Möglichkeiten unterscheidet, entscheidet. Standardmäßig kommen die
Fragen in dieser Reihenfolge:

1. Ist es ein Teil, das dir noch für ein Set fehlt, das du noch nicht
   gemeistert hast? (Ein Doppelstück oder ein Teil eines schon gemeisterten
   Sets kommt danach.)
2. Ist es schwer auf anderem Weg zu bekommen?
3. Macht es ein Set voll?
4. Wie weit ist sein Set?
5. Welche Art von Gegenstand ist es? Standardmäßig kommt ein Warframe vor einem
   Archwing, einem Begleiter, einem Necramech und allem anderen.
6. Ist sein Set kleiner?
7. Geben weniger Relikte es her?
8. Ist es seltener?
9. Ist es mehr Dukaten wert?
10. Verkauft es sich für mehr Platinum?

Bei dieser Reihenfolge gelten die Fragen 2 bis 8 nur für ein Teil, das dir noch
fehlt, und die Fragen 9 und 10 nur für eine Möglichkeit, die keinem Set etwas
bringt (ein Doppelstück oder ein Teil eines schon gemeisterten Sets). Eine
Möglichkeit, für die eine Frage nicht gilt, kommt nach denen, für die sie gilt.
Unter Möglichkeiten, die keinem Set etwas bringen, entscheiden zuerst die
Dukaten, dann der Platinum-Preis, dann ein Teil, das du nicht hast, vor einem
Doppelstück, dann die Art des Gegenstands. Forma kommt immer zuletzt.

Die Platinum-Frage nimmt den Preis auf der Karte. Solange eine Karte keine Zahl
zeigt, zählt er als 0. Weil sie die letzte Frage ist, zählt sie nur zwischen zwei
Möglichkeiten, die bei allem davor gleich sind. Ist dir Platinum wichtiger,
schiebe **Mehr Platinum** in den Einstellungen nach oben. Ist das Nachschlagen
der Preise ausgeschaltet, entscheidet diese Frage nie etwas.

Schiebst du eine Frage über Frage 1, zählt sie für jede Möglichkeit: Mit
Dukaten an erster Stelle gewinnt die Karte mit den meisten Dukaten, ob du sie
noch brauchst oder nicht, und mit der Art an erster Stelle schlägt ein Warframe,
den du schon hast, ein Waffenteil, das dir fehlt. Mit Frage 1 an letzter Stelle
ist die ganze Liste eine einzige Reihenfolge.

Unter **Einstellungen**, Reiter **Belohnungen**, lässt dich die Karte
**Reihenfolge der Empfehlung** das ändern. Die Pfeile schieben eine Frage nach
oben oder unten (die oberste Zeile zählt am meisten). Jede Art von Gegenstand
hat eine Zahl, 1 zuerst, und dieselbe Zahl bedeutet dasselbe Gewicht. **Auf
Standard zurücksetzen** holt die Reihenfolge oben zurück. Eine Änderung gilt ab
dem nächsten Belohnungsbildschirm.

### Sag dem Programm, was du genommen hast

Drücke **Genommen** auf der Karte der Belohnung, die du im Spiel gewählt hast
(der Knopf zeigt auch die Nummer der Karte, zum Beispiel `Genommen   (1)`). Du
kannst den Namen auch in das Feld unter den Karten tippen. Ohne das Spiel zu
verlassen, kannst du stattdessen **die Karte anklicken, die du nimmst** (siehe
Belohnungs-Overlay unten): Die Wahl wird festgehalten, wenn die Zeichnung
verschwindet. Das Programm trägt das Teil dann in dein Inventar ein und zieht
das benutzte Relikt aus deinem Vorrat ab. Kamen mehrere Relikte dieses Namens in
Frage, fragt es, welches. Klickst du gar keine Karte an, wird deine eigene
Karte, die linke, festgehalten (siehe Belohnungs-Overlay unten). Eine Wahl, die
weder bestätigt noch so festgehalten wird, lässt dein Inventar um eins zu
niedrig, und beim nächsten Lauf erinnert dich die Seite daran. Eine
per Klick festgehaltene Wahl erscheint auf der Seite wie eine per Knopf, mit
demselben Weg, sie zurückzunehmen.

### Nur wenn die Namen falsch herauskommen: kalibrieren

Das Programm sucht die Namen der Belohnungen an festen Stellen, ausgemessen an
einem 16:9-Fenster. Bei den meisten **klappt das einfach. Kalibriere nur, wenn
die Namen falsch sind**, auf einem Belohnungsbildschirm, den du selbst lesen
kannst.

Sind sie falsch, bieten die Seite Belohnungen und Karte 6 der Einrichtung **Mit
diesem Bild kalibrieren** an. Es öffnet sich ein Dialog, der schon den
Belohnungsbildschirm von deinem letzten Druck auf den Hotkey enthält.

1. Ziehe einen Rahmen um die ganze erste Belohnung links, mit Bild und Name
   (nicht den farbigen Balken darunter). Nimm wenn möglich einen Bildschirm mit
   4 Belohnungen. Sofort zeigt der Dialog den Rest der Reihe: Die Karte, die du
   gezogen hast, hat einen **roten** Rahmen, die anderen Karten sind
   blass**orange**, und der **grüne** Streifen auf deiner Karte ist, wo die
   Namen gelesen werden. Unter dem Bild sagt **Karten auf diesem Bild:**, wie
   viele Belohnungen die Reihe hat (der Dialog nimmt das aus der letzten
   Lesung).
2. Richte es mit der Tastatur aus. Klicke zuerst ins Bild, dann:
    - **Pfeiltasten** verschieben die rote Karte um 1 Pixel, **Strg +
      Pfeiltasten** um 10.
    - **Umschalt + Pfeiltasten** ändern ihre Größe (Links/Rechts die Breite,
      Hoch/Runter die Höhe).
    - **Alt + Links/Rechts** ändern den **Abstand zwischen den Karten** (auch
      ein Feld unter dem Bild, in Pixeln); die orangen Karten folgen sofort. Die
      Karten liegen nicht Kante an Kante.
    - **Tab** wechselt zwischen der roten Karte und dem grünen Streifen (oder
      klicke auf den Streifen oder eine Karte, oder nimm **Verschieben:** unter
      dem Bild). Ist der Streifen gewählt, schieben Hoch/Runter ihn, und
      Umschalt + Hoch/Runter ändern seine Höhe. Er muss beide Zeilen eines
      umbrechenden Namens bedecken.
    - **Strg + Tab** verlässt das Bild zum nächsten Bedienelement.

    Drei kleine Fenster unter dem Bild zeigen die Ecke der Karte, den Abstand
    und die Ecke des Streifens 4-fach vergrößert, sodass man ein einzelnes Pixel
    sieht. **Von jetzigen Bereichen aus** setzt die Rahmen dorthin, wo das
    Programm jetzt sucht, um sie von dort aus anzupassen.

3. Drücke **Namen lesen**. Der Dialog zeigt, was er liest.
4. Stimmen die Namen, drücke **Speichern**. Hat **Namen lesen** nichts erkannt,
   fragt **Speichern** vorher nach.

**Deine eigene Kalibrierung oder die gemessenen Werte.** Die Einstellungen,
Reiter Aufnahme, zeigen unter **Belohnungsbereiche kalibrieren...** eine Zeile
(mit eigener Kalibrierung darüber den Knopf **Gemessene Werte nehmen**):
entweder „Belohnungsbereiche: gemessene Werte“ oder „Belohnungsbereiche: deine
eigene Kalibrierung in config.toml (N Werte)“. Eine frühere Kalibrierung bleibt
in deiner `config.toml` und überschreibt die für das Programm gemessenen Werte,
was die Rahmen um ein paar Pixel daneben setzen kann. Solange sie dort steht,
beginnt der Dialog mit einem Hinweis, der jeden Wert als deinen und als gemessen
aufführt, und einem Knopf **Gemessene Werte nehmen**. Er fragt zuerst und zeigt
die Zeilen, die er aus `config.toml` entfernt, und entfernt dann genau diese
Zeilen; die gemessenen Werte gelten sofort. `wf doctor` gibt dasselbe in seiner
Zeile „reward regions“ aus.

Das Bild wird nur im Arbeitsspeicher gehalten und ist weg, wenn du das Programm
schließt. Gibt es keinen letzten Bildschirm, nimmt **Spielfenster aufnehmen**
einen auf, während ein Belohnungsbildschirm zu sehen ist, oder **Bild
laden...** öffnet ein Bildschirmfoto, das nur das Spielfenster zeigt. Ein Foto
deines ganzen Desktops ergibt falsche Stellen, und der Dialog warnt dich davor.

![Der Kalibrierungsdialog mit dem letzten Belohnungsbildschirm geladen.](guide-de/calibrate-dialog.png)

## Dein Inventar erfassen

Das Programm liest dein Inventar aus einer Aufnahme deines Bildschirms oder aus
Bildschirmfotos, die du selbst machst, während du es im Spiel durchsiehst. Bis
zum letzten Schritt landet nichts in deinen Einträgen, und jeder Import lässt
sich zurücknehmen. Mods und Arkana werden in dieser Version nicht aus Aufnahmen
gelesen; wie sie hineinkommen, steht unter **Mods und Arkana**.

Die Seite hat auch einen Kasten **Meisterschaft aus deinem Warframe-Profil**. Er
findet die Gegenstände, die du vor langer Zeit gelevelt und verkauft hast, was
keine Aufnahme zeigen kann. Er ist freiwillig. Trage deine Account-ID einmal in
den Kasten ein (die Textdatei `docs/SETUP.md` im Programmordner zeigt, wo du sie
findest), und das Programm fragt den Server von Warframe von selbst nach deinem
Profil, höchstens einmal am Tag. Der Kasten zeigt, wann es das zuletzt tat, was
zurückkam und wann es wieder fragt. Beim ersten Mal sagt er dir nur, wie viele
Gegenstände ihren höchsten Rang erreicht haben; drücke **Ansehen...**, um die
Liste anzusehen und zu bestätigen. Danach werden neue Gegenstände von selbst
markiert und im Kasten genannt. Der Knopf mit dem runden Pfeil fragt sofort.
Bitte drücke ihn nicht immer wieder: Viele Anfragen in kurzer Zeit haben schon
einmal eine Adresse vom Login des Spiels ausgesperrt, und der Kasten warnt dich
nach 5 Anfragen in 24 Stunden. Lehnt der Server je ab, sind **Adresse
kopieren** und **Gespeichertes Profil laden...** der Weg von Hand. Der Kasten
zählt auch deine Bestien (Kubrows, Kavats, Vulpaphylas, Predasites und den
Helminth-Charger) zur Meisterschaft. Keine Aufnahme kann sie zeigen: Das
Inventar des Spiels führt ein Haustier unter dem Namen, den du ihm gegeben hast,
deshalb kann das Programm es nicht aus einem Bild lesen, und nur das Profil
markiert sie.

Die Seite hat auch eine Karte **Bilder der Gegenstände**. Die kleinen Symbole in
den Listen kommen vom eigenen Inhaltsserver von Warframe, eine Anfrage je Bild,
nur für Dinge, die du hast, jedes Bild einmal. Das Programm holt die fehlenden
von selbst, gleich nach einem übernommenen Import und sonst höchstens einmal am
Tag, und nur, wenn etwas fehlt. Die Karte zeigt, was der letzte Lauf getan hat
und wann der nächste von selbst kommen darf. Der Knopf mit dem runden Pfeil holt
jetzt; **Stopp** beendet einen Lauf. Hat der Server ein Bild nicht, überspringt
das Programm es; lehnt er ab oder ist er nicht erreichbar, endet der Lauf, und
das Programm fragt einen Tag lang nicht von selbst wieder, auch nicht nach einem
Import. Entferne den Haken bei **Fehlende Bilder von selbst holen**, um nur mit
dem Knopf zu holen.

![Die Seite Import mit ihren zwei Knöpfen Aufnahme wählen und Ordner wählen.](guide-de/import-start.png)

### Schritt 1: aufnehmen

Unter KDE heißt das Programm für Bildschirmaufnahmen und Bildschirmfotos
**Spectacle**. Das sind seine voreingestellten Tastenkombinationen, sofern du sie
nicht geändert hast. Meta ist die Taste mit dem Windows-Logo.

- **Meta+Strg+R** startet die Aufnahme eines Fensters, und dieselben Tasten
  beenden sie („Starten/Anhalten der Aufzeichnung des Fensters“).
  **Meta+Alt+R** macht dasselbe für den ganzen Bildschirm („Starten/Anhalten der
  Aufzeichnung des Bildschirms“).
- **Meta+Druck** macht ein Foto des aktiven Fensters („Schnappschuss des aktiven
  Fensters“). Spectacle zeigt es dann, und **Speichern** legt es ab. **Druck**
  öffnet Spectacle selbst.

Sofern du nichts in den Einstellungen von Spectacle änderst, landen Aufnahmen im
Ordner **Bildschirmaufnahmen** in **Videos** und gespeicherte Fotos im Ordner
**Bildschirmfotos** in **Bilder**. Ihre Namen beginnen mit `Screencast_` oder
`Screenshot_`, gefolgt von Datum und Uhrzeit.

So geht es gut:

- Wechsle zu Warframe und öffne dein Inventar. Das Spiel muss vorne sein.
- Öffne einen Reiter, zum Beispiel Warframes. Starte eine Aufnahme, scrolle
  langsam von oben nach unten durch den Reiter und beende die Aufnahme. Eine
  Aufnahme je Reiter ist am einfachsten. Fotos gehen auch: eins von jedem
  Bildschirm, dazwischen weiterscrollen.
- Mach das für diese Reiter, jeden für sich: Warframes, Waffen, Begleiter,
  Prime-Teile, Fahrzeuge, Archwing-Waffen, Necramechs und Relikte. Aus den
  anderen Reitern erfasst das Programm nichts, lass sie also weg. Die Namen der
  Reiter sind hier übersetzt, nicht aus einem deutschen Spiel abgelesen; dort
  können sie etwas anders heißen.
- Nimm nicht den ersten Reiter auf, der dein ganzes Inventar zeigt (**ALLE**).
  Das meiste darin erfasst das Programm nicht (Ressourcen, Blaupausen, Skins), und was
  davon wie ein erfasster Name aussieht, landet als Frage in der Prüfung. Zeigt
  ein Scan diesen Reiter, fragt das Programm vor der Prüfung nach.
- Kreuze im Reiter Begleiter vor der Aufnahme unten rechts **NUR VERKÄUFLICH**
  an. Das blendet deine Bestien aus. Das Spiel führt eine Bestie unter dem Namen,
  den du ihr gegeben hast; der sagt dem Programm nichts, und ein Name, der
  einem erfassten ähnelt, wird zur Frage. Bestien werden stattdessen aus deinem
  Profil gezählt (siehe oben). MOAs und Hounds bleiben in der Liste; das
  Programm erfasst sie nicht.
- K-Drives im Reiter Fahrzeuge tragen ebenfalls deine eigenen Namen, und
  **NUR VERKÄUFLICH** blendet sie nicht aus. Das Programm erfasst keine
  K-Drives. Fragt die Prüfung nach einem, ignoriere die Lesung (**I**).
- Relikte nimmst du auf wie jeden anderen Reiter, ihre Zahlen veralten aber
  zuerst: Das Programm zieht ein Relikt aus deinem Vorrat ab, wenn du eine
  Belohnung bestätigst, und es sieht nie die Relikte, die du verdienst. Nimm
  den Reiter Relikte neu auf, wenn du mit ihnen planen willst.
- Bilder dürfen sich überlappen. Eine Kachel, die auf zwei Bildern ist, wird
  einmal gezählt.
- Eine Lücke zwischen zwei Bildern bedeutet Kacheln, die nie gesehen werden.
- Lege die Aufnahmen oder Fotos eines Imports in einen eigenen Ordner (in
  Dolphin: rechte Maustaste, **Neu erstellen** und dort den Eintrag für einen
  neuen Ordner, dann die Dateien dorthin verschieben). Der nächste Schritt
  liest jedes Bild und Video im gewählten Ordner, lass also nichts anderes
  darin.

### Schritt 2: einlesen

Drücke auf der Seite Import **Ordner wählen...** und nimm diesen Ordner. Für
eine einzelne Aufnahme nimmt **Aufnahme wählen...** eine Videodatei. Dann
drücke **Scan starten**. Der Scan dauert einige Minuten. Ein Fortschrittsbalken
zeigt, wie weit er ist. Er liest Videos (`.mp4`, `.mkv`, `.webm`, `.mov`,
`.avi`) und Bilder (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.webp`), keine Ordner im
Ordner.

### Prüfen

Nach dem Scan zeigt die **Prüfung** eine Liste, mit den Fragen zuerst. Jede
Frage zeigt das Bild der Kachel, was gelesen wurde und welche Namen in Frage
kommen. Klicke den richtigen Namen an oder drücke die Tasten 1 bis 6. Die
Eingabetaste springt zur nächsten Frage, **I** ignoriert eine Lesung, und **M**
lässt dich einen Namen tippen; **Esc** bringt dich vom Namen zurück zur Liste.
Die Pfeiltasten bewegen dich durch die Liste und ändern nie eine Antwort, und
das Mausrad scrollt die Liste, auch über dem Zahlenfeld. Kacheln, bei denen sich
der Scan sicher war, stehen ebenfalls in der Liste, unter **Angenommen**.
Drücke **Prüfung abschließen**, wenn du fertig bist.

Du kannst die ganze Prüfung mit der rechten Hand allein machen. Der
Nummernblock geht wie die Zahlenreihe: 1 bis 6 wählen einen Namen, **0**
ignoriert die Lesung und geht weiter, **+** und **-** erhöhen und senken die
Anzahl der offenen Frage (oder **Strg+Hoch** und **Strg+Runter**), und seine
Eingabetaste wirkt wie die normale. **Umschalt+Runter** springt zur nächsten
Frage, die du noch nicht geöffnet hast, und überspringt die Lesungen, bei denen
sich der Scan sicher war; **Umschalt+Hoch** oder **Umschalt+Eingabe** geht zur
vorigen zurück. Im Namensfeld sind Ziffern, + und - nur Text. Die vier
Requiem-Relikte (I, II, III, IV) verwechselt man leicht, deshalb stehen sie,
wenn eines davon unter den Namen ist, immer in dieser Reihenfolge auf 1, 2, 3
und 4.

![Die Prüfung: eine Frage mit einem Bild der Kachel und möglichen Namen.](guide-de/import-review.png)

### Übernehmen

Der letzte Schritt ist eine Tabelle aller Änderungen gegenüber dem, was jetzt
erfasst ist. Jede Zeile hat einen Haken. Du kannst eine Zeile abwählen oder eine
Zahl durch Doppelklick ändern. Mit „weg?“ markierte Zeilen waren vorher erfasst
und fehlen in dieser Aufnahme, ganz gleich, ob die Zahl aus einer früheren
Aufnahme, aus deiner eigenen Eingabe („von Hand“) oder aus einer Reliktwahl
(„Reliktwahl“) stammt; nur Kategorien, die diese Aufnahme abdeckt, werden
geprüft, Teile und gebaute Gegenstände einer Kategorie getrennt (eine Aufnahme
der Prime-Teile bietet fehlende Teile an, nie gebaute Gegenstände). Jede Anzahl
fehlender Teile wird angeboten, mit einem Hinweis, wenn es viele sind; gebaute
Gegenstände werden zurückgehalten, wenn zu viele fehlen. Sie bleiben abgewählt,
denn ein Reiter, den du nicht aufgenommen hast, sieht genauso aus wie etwas
Verkauftes, und ein Teil, das gerade in der Schmiede verbaut wird, fehlt in jeder
Aufnahme. Die Zeilen „weg?“, die 0 schreiben würden, und die Teile, die ein Bau
verbraucht hat, stehen oben, sodass du sie nicht am Ende suchen musst. **Hoch**
und **Runter** wechseln zwischen den Zeilen, und die **Eingabetaste** (auch die
auf dem Nummernblock) setzt oder entfernt den Haken der Zeile, auf der du bist.
Drücke **In die Datenbank schreiben**, um die angehakten Zeilen zu übernehmen.

![Die Tabelle zum Übernehmen mit einer Zeile je Änderung.](guide-de/import-apply.png)

## So benutzt du es

### Jeden Tag

1. Starte das Programm (Alt+Leertaste, `warframe tracker` eintippen,
   Eingabetaste) und lass es laufen.
2. Spiele. Drücke bei jedem Belohnungsbildschirm deinen Hotkey und lies die
   Seite Belohnungen.
3. Nach deiner Wahl drücke **Genommen** auf dieser Karte.

### Was jede Seite beantwortet

- **Belohnungen.** Welche Belohnung du nehmen sollst. Zwischen den Läufen zeigt
  sie die Relikte aus deinem Vorrat, die sich zu öffnen lohnen, und die Sets,
  die fast fertig sind.
- **Risse.** Welche Void-Risse gerade offen sind, nach Ära und Mission, mit der
  Restzeit, und welches Relikt aus deinem Vorrat zu jedem passt. Unter „Als
  Nächstes öffnen“ sind die Relikte nach **Chance** sortiert: wie
  wahrscheinlich ein Öffnen dir ein Teil gibt, das dir noch fehlt (dieselbe
  Regel wie bei Plan und Dukaten, ein Teil eines fertigen Sets zählt also
  nicht). **Bei Strahlend** ist diese Chance, wenn du das Relikt auf Strahlend
  verfeinerst; Verfeinern hebt die Chance des seltenen Teils und senkt die der
  gewöhnlichen, es hilft also nur, wenn dir das seltene Teil fehlt. Klicke auf
  ein Relikt, um alles zu sehen, was es fallen lässt. Eine Missionsart in Grün
  ist eine schnelle, ein kurzer Lauf für zehn Reaktant (zu Beginn Gefangennahme
  und Auslöschung; ein Void-Sturm zählt nie). Welche Arten schnell sind, wählst
  du unter Einstellungen, Reiter **Risse**: ein Kästchen je Missionsart und
  **Auf Standard zurücksetzen**. Die Seite folgt sofort.
- **Plan.** Was als Nächstes zu tun ist: Sets, die vollständig und noch nicht
  gebaut sind, und die Teile, die dir noch fehlen, so sortiert, dass oben steht,
  was etwas abschließt.
- **Sammlung.** Alles, was das Programm über deinen Besitz weiß. Jedes Such- und
  Filterfeld im Programm verzeiht einen Tippfehler, und die Namensfelder
  schlagen beim Tippen Namen vor. Der Reiter **Gegenstände** listet jeden
  Gegenstand mit seinen Teilen und wo sie fallen. **Relikte** listet jedes
  Relikt und welche du hast. **Hinzufügen und korrigieren** ist für Änderungen
  von Hand: Tippe ein Teil, einen fertigen Gegenstand oder ein Relikt in das eine
  Namensfeld (ein Relikt so, wie es auf der Kachel steht, z. B.
  `Meso B9 Relic [Radiant]`, in einem deutschen Spiel
  `Meso-Relikt: B9 [Strahlend]`) und trage ein, wie viele du insgesamt hast; das
  Feld schlägt beim Tippen Namen vor, auch wenn du dich vertippst, und die Zeile
  darunter sagt, welche Art es gefunden hat. Nur ein genau geschriebener Name
  wird gespeichert. Forma, Kuva und Ähnliches werden nicht gezählt, und das
  Formular sagt das. Du kannst auch einen Gegenstand als gemeistert markieren
  oder eine Sicherung deiner Einträge speichern und wiederherstellen. Manche
  Waffen werden in eine andere verbaut: Aus zwei Lex Prime wird eine Aklex
  Prime. Wählst du auf dem Reiter **Gegenstände** eine solche Waffe, gibt es ein
  Kästchen **1x Lex Prime für mich behalten, nicht für den Bau von Aklex
  Prime** (dasselbe Kästchen ist in dem Fenster, das sich öffnet, wenn du auf der
  Seite Plan oder Dukaten auf ein Set klickst). Setze den Haken, wenn du ein
  Exemplar für dich behalten willst: Das Programm behandelt dann ein gebautes
  Exemplar als deins und nicht als Material, es will also eines mehr und behält
  die Teile dafür. Ohne den Haken zählt es genau, was das Rezept braucht; hast du
  genug Exemplare gebaut, werden die übrigen Teile dieser Waffe als übrig
  angeboten. Der Haken wird in der Sicherung mitgespeichert.
  **Erfasst nach Herkunft** zeigt, woher deine Zahlen kommen, und kann alles aus
  einer Herkunft entfernen: ihre Teile, gebauten Gegenstände, Relikte, Mods und
  Arkana. Die
  Meisterschaft bleibt, und die Rückfrage nennt vorher die Zahlen.
- **Dukaten.** Was du am Dukaten-Kiosk abgeben kannst, ohne dass einem Set ein
  Teil fehlt: übrige Teile, vollständige Sets schon gemeisterter Gegenstände und
  Gegenstände, die du mehrmals gebaut hast. Die Spalte **Platinum** zeigt, was
  der billigste Verkäufer auf warframe.market verlangt, und in Klammern das
  höchste Gebot eines Käufers, zum Beispiel `12p   (Gebot 8p)`. Die übrigen Teile
  und die gemeisterten Sets haben jeweils zwei Knöpfe unter ihrer Tabelle, die
  die Preise dieser Tabelle holen (siehe **Platinum-Preise** unten). **Ist weg**
  in der letzten Spalte fragt zuerst nach. Bei einem übrigen Teil zieht es alle
  übrigen Stücke dieses Teils ab (was ein Set noch braucht, bleibt), bei einem
  gemeisterten Set 1 Set, bei einem mehrfach gebauten Gegenstand 1 Stück.
- **Ich suche** und **Ich biete** (die Gruppe **Handel**). Eine Nachricht für
  den Handelschat: die Prime-Sets, denen dir Teile fehlen, und die Prime-Teile,
  die keines deiner Sets braucht (siehe unten).
- **Mods** und **Arkana** (in der Gruppe **Sammlung**). Was du von jedem hast,
  Rang für Rang, und wofür es verkauft wird (siehe **Mods und Arkana**).
- **Mods** und **Arkana** (in der Gruppe **Handel**). Die übrigen, die du
  abgeben kannst, und die, die dir fehlen (siehe **Mods und Arkana**).
- **Rivens.** Wofür Rivens einer Waffe verkauft werden, aus den wöchentlichen
  Handelszahlen von Digital Extremes. Der Wurf bestimmt den Preis, und die
  Zahlen kennen den Wurf nicht, lies sie also als grobe Werte.
- **Import.** Erfasst dein Inventar (siehe oben).
- **Overlays.** Die Empfehlung über dem Belohnungsbildschirm und ein Raster
  über der Farbpalette des Spiels (siehe unten).
- **Einstellungen.** Sechs Reiter, wie bei der Seite Sammlung: **Darstellung**
  (Farben, Textgröße, die Oberflächensprache und die Spielsprache),
  **Spieldaten** (die Datenaktualisierung, die Preise von Mods und Arkana und
  die Suche nach einer neuen Version des Programms), **Aufnahme** (das Spielfenster, der Hotkey, ob die Empfehlung
  auch als Desktop-Benachrichtigung erscheint, ob das Programm von jedem
  Belohnungsbildschirm ein Bild behält, siehe unten), **Belohnungen** (Zustand
  der Seite Belohnungen, eine Testaufnahme, die Logdateien, ob der
  Belohnungsbildschirm Platinum-Preise zeigt, die Reihenfolge der Empfehlung),
  **Risse** (welche Missionen als schnell zählen) und **Zurücksetzen** (die zwei
  Knöpfe für den Neuanfang). Die Versionszeile und **Was ist neu** bleiben auf
  jedem Reiter unten.

**Ein schmales Fenster.** In einem schmalen Fenster oder mit großer Schrift
kürzt eine Tabelle zuerst ihre Spalten mit Namen (sie enden auf „...“, der ganze
Text steht im Tooltip) und lässt danach Spalten weg: **Kategorie**,
**Braucht**, **Set**, **Dukaten** und **Platinum** bei Ich suche und Ich biete,
bei Dukaten **Warum**, **Je**, **Summe**, **Platinum**, **Kategorie**, **Teile**,
**Dukaten** und **Urteil**. Namen, Anzahl und Knöpfe bleiben. Ein breiteres
Fenster oder eine kleinere Textgröße (Einstellungen, Reiter **Darstellung**)
zeigt wieder alles.

Auch die Seiten für Mods und Arkana lassen Spalten weg. In der Gruppe
**Sammlung** sind das **Art**, **Max** und **Stück** bei Mods, **Max**,
**Stück** und **Bestand** bei Arkana, und nach ihnen **Rang max**; der Tooltip
eines Preises nennt dann beide Preise. In der Gruppe **Handel** lässt **Ich
biete** zuerst die zwei Preisspalten weg, und der Tooltip von **Wert** nennt sie; in einem sehr
schmalen Fenster fällt auch **Wert** weg. **Ich suche** lässt bei Arkana **Bis
Rang max** weg.

![Die Seite Plan.](guide-de/plan.png)

![Die Seite Risse mit einer erfundenen Liste.](guide-de/fissures.png)

![Die Seite Sammlung.](guide-de/collection.png)

![Die Seite Dukaten.](guide-de/ducats.png)

![Die Seite Ich suche.](guide-de/trading-want.png)

![Die Seite Ich biete.](guide-de/trading-offer.png)

![Die Seite Rivens.](guide-de/rivens.png)

![Die Seite Einstellungen, Reiter Aufnahme.](guide-de/settings.png)

![Die Seite Overlays, ohne laufendes Overlay.](guide-de/overlays.png)

### Handel

Die Gruppe **Handel** in der linken Spalte hat vier Seiten. **Mods** und
**Arkana** sind unter **Mods und Arkana** beschrieben. Die anderen beiden, **Ich
suche** und **Ich biete**, handeln von Prime-Teilen. Beide bauen eine
kurze Nachricht, die du in einen Handelschat einfügst, und zeigen die Liste, die
darin steht, als Tabelle. Auf den Listen stehen nur Prime-Teile und nur Teile,
die gehandelt werden können: Ein Teil ohne Dukatenwert, das nicht selbst ein
gebauter Gegenstand ist (Galariak Prime, Sagek Prime), steht auf keiner der
beiden Listen.

- **Ich suche** listet die Prime-Sets, denen dir Teile fehlen (standardmäßig nur
  wenige), mit den Teilen, die du brauchst. Ein Set, das aus anderen Gegenständen
  gebaut wird (Akmagnus Prime braucht 2 Magnus Prime), erscheint einmal und sagt
  das.
- **Ich biete** listet die Prime-Teile, die keines deiner Sets mehr braucht:
  übrige Exemplare und alles von einem gemeisterten Set. Für eine Waffe, die in
  eine andere verbaut wird (Akmagnus Prime braucht 2 Magnus Prime), behält die
  Liste die Teile für so viele Exemplare zurück, wie du noch bauen musst, plus
  eines, wenn du den Haken zum Behalten dafür gesetzt hast (siehe Sammlung).

Unter dem Titel sagt eine Zeile, wann sich dein Bestand zuletzt geändert hat und
wann du zuletzt deine Meisterschaft von der Profilseite importiert hast („noch
nicht erfasst“, bis du das einmal getan hast). Ist eins davon alt, importiere
zuerst; die Liste ist nur so gut wie das, was das Programm weiß.

**Filter.** Auf **Ich suche**: **Sets mit höchstens** einer Zahl fehlender Teile
(0 heißt keine Grenze: jedes Set, dem dir ein Teil fehlt; mit einer Grenze sagt
eine Zeile darunter, wie viele weitere Sets mehr Teile vermissen), **Nur noch
nicht gemeisterte Sets** (an), **Nur im Tresor** und eine Reihe von
Kategorie-Knöpfen (Alle, Warframes, Primär und so weiter; wähle mehrere, um alle
zu zeigen). Auf **Ich biete**: **Günstigster Verkäufer verlangt höchstens** eine
Zahl an Platinum (0 heißt keine Grenze) und **Teile ohne Preis mitnehmen**. Ohne
Grenze stehen Teile ohne Preis auf der Liste; mit einer Grenze werden sie
weggelassen, bis du den Haken setzt. Auf beiden Seiten entscheidet **Tausch
gegen**, was die Nachricht dafür anbietet oder verlangt: **Teile (gleicher
Dukatenwert)**, **Platinum** oder **Teile oder Platinum**. Die Zahl der Teile,
die Grenze und **Tausch gegen** werden gemerkt; die Haken und die
Kategorie-Knöpfe nicht.

**Preise.** Die Spalte **Platinum** zeigt, was der billigste Verkäufer auf
warframe.market beim letzten Nachsehen verlangt hat, und wie lange das her ist,
zum Beispiel `12p · vor 3 T.`. Ein alter Preis bleibt mit seinem Alter auf der
Liste. Die zwei Knöpfe über der Tabelle holen Preise, wie auf der Seite Dukaten
(siehe **Platinum-Preise** unten); die Zahlen darauf werden gezählt, bevor die
Preisgrenze angewendet wird.

**Die Nachricht.** Unter der Tabelle zeigt die Vorschau die Nachricht genau so,
wie sie kopiert wird, und sie ist genau das, was die Tabelle zeigt. Der Titel, die Zeile dazu,
wogegen du tauschst, und die Klammern hinter jedem Teil entstehen aus **Tausch
gegen** und können nicht überschrieben werden. Auf **Ich suche** nennt der Titel
die Zahl, die du unter **Sets mit höchstens** eingestellt hast („Prime sets I
still need 1-3 parts for“; „Prime sets I still need parts for“ bei 0). Mit
**Platinum** oder **Teile oder Platinum** enthalten die Klammern den Preis des
billigsten Verkäufers auf warframe.market, so wie das Programm ihn zuletzt
gespeichert hat, und die Nachricht nennt den Tag, an dem er geprüft wurde (oder
den ersten und letzten Tag, wenn die Preise von verschiedenen Tagen sind). Ein
Teil ohne gespeicherten Preis bekommt kein Platinum in die Klammer; eine Zeile
unter **Tausch gegen** sagt, wie viele Teile das sind, und **Platinum-Preise
nachschlagen** fragt danach. Dieselbe Zeile sagt, wie viele Teile gar nicht auf
warframe.market gehandelt werden und wie viele beim letzten Fragen keinen
Verkäufer hatten. **Platinum-Preise nachschlagen** zählt diese nicht mit: Nach
einem Teil ohne Verkäufer fragt es 7 Tage nach der letzten Abfrage wieder, und
**Alle Preise aktualisieren** tut das früher. Drücke **Nachricht kopieren** und
füge sie in den Chat ein. Auf dem Knopf steht kurz **Kopiert**, und daneben sagt
das Programm, wie viele Zeichen es kopiert hat; es kopiert nur Text, der Chat
formatiert selbst.

**Als Tabelle oder als Seite.** Unter **Nachricht kopieren** sind drei weitere
Knöpfe. Alle nehmen genau die Teile, die die Tabelle zeigt, stelle also zuerst
die Filter ein.

- **Als CSV speichern...** fragt, wohin (vorgeschlagener Name wie
  `i-want-2026-10-21.csv`). Öffne die Datei in LibreOffice Calc oder einem
  anderen Tabellenprogramm: eine Zeile je Teil, die Zahlen als reine Zahlen.
- **Als HTML speichern...** fragt, wohin eine Webseite der Liste soll
  (vorgeschlagener Name wie `i-offer-2026-10-21.html`). Es ist eine Datei, die
  du in jedem Browser öffnen, drucken oder jemandem schicken kannst. Gedruckt
  wird dunkle Schrift auf weißem Papier.
- **Im Browser öffnen** schreibt dieselbe Seite in den Ordner `trading` im
  Datenordner des Programms
  (`~/.local/share/warframe-tracker/trading/i-want.html` oder `i-offer.html`)
  und öffnet sie. Die Datei wird jedes Mal ersetzt. Die Seite zeigt nach dem
  Öffnen den vollen Pfad oder sagt, dass der Desktop die Datei nicht geöffnet
  hat.

Nach dem Speichern sagt die Seite, wohin die Datei ging. Keine der Dateien
enthält mehr als die Liste.

**Die Listen richtig halten.** Die letzte Spalte bucht, was beim Handel passiert
ist. Auf **Ich suche** fügt **Habe eins** deinem Bestand 1 dieses Teils hinzu,
genau wie das Eintragen der Anzahl auf der Seite Sammlung unter **Hinzufügen und
korrigieren**. Auf **Ich biete** fragt **Ist weg** zuerst nach und zieht dann 1
übriges Exemplar aus deinem Bestand ab. Es nimmt nie ein Teil, das ein Set noch
braucht. Nach **Habe eins** sagt eine Zeile oben auf der Seite, was gebucht
wurde; **Rückgängig** daneben nimmt genau das zurück. Das Programm sendet oder verkauft nichts; es führt nur seine eigenen
Einträge.

### Platinum-Preise

Alle Platinum-Preise für Teile und Sets kommen von warframe.market. Das Öffnen
einer Seite fragt nie danach. (Bei Mods und Arkana ist es anders: Deren Preise
holt das Programm von selbst, siehe **Mods und Arkana**.) Das Programm fragt nur, wenn du auf einem
Belohnungsbildschirm den Hotkey drückst (siehe **Dein erster
Belohnungsbildschirm**) oder unter Einstellungen **Testaufnahme auslösen**, was
dasselbe tut, oder mit einem von zwei Knöpfen auf den Seiten **Dukaten**, **Ich
suche** und **Ich biete**.

**Ein Preis gilt 7 Tage**, auf jeder Seite und auch für den
Belohnungsbildschirm. Solange fragt das Programm ihn nicht von selbst neu, ein
Preis, den der Belohnungsbildschirm geholt hat, ist also auch auf der Seite
Dukaten da.

**Zwei verschiedene Zahlen.** Dukaten, Ich suche und Ich biete zeigen den
**billigsten** Verkäufer. Der Belohnungsbildschirm zeigt die **mittlere** von bis
zu 5 Angeboten. Für dasselbe Teil kann der Belohnungsbildschirm deshalb eine
höhere Zahl zeigen. Ein Strich bedeutet, dass das Programm noch nicht gefragt
hat, dass niemand verkaufte oder dass das Teil dort nicht gehandelt wird; auf der
Seite Dukaten auch, dass der Preis älter als 7 Tage ist.

**Die zwei Knöpfe.** Die Zahl in Klammern auf jedem sagt, wie viele Preise er
abfragen würde. Halte die Maus über einen Knopf, um zu lesen, wie viele Sekunden
das etwa dauert; das Programm schickt höchstens 2 Anfragen je Sekunde.

- **Platinum-Preise nachschlagen** fragt die Preise ab, die fehlen oder älter als
  7 Tage sind. Gibt es keine, ist er grau und heißt **Platinum-Preise sind
  aktuell**.
- **Alle Preise aktualisieren** fragt erneut, obwohl die Preise noch als aktuell
  gelten, für den Fall, dass du die Zahlen von heute willst. Er lässt einen Preis
  aus, der vor weniger als 1 Stunde geprüft wurde, zweimal Drücken fragt also
  nicht zweimal. Er ist grau, wenn jeder Preis vor weniger als 1 Stunde geprüft
  wurde, wenn nichts auf der Liste auf warframe.market gehandelt wird und
  während das Programm nach einer Ablehnung pausiert (siehe unten). Halte die
  Maus darüber, um zu lesen, welches davon gilt.

Ein Teil, das erschienen ist, nachdem das Programm die Gegenstandsliste von
warframe.market zuletzt geholt hat (etwa ein neues Prime), wird mitgezählt. Der
Knopf holt dann zuerst einmal diese Liste und fragt danach den Preis des Teils
ab.

**Stopp.** Während das Programm fragt, heißt der gedrückte Knopf **Stopp**, die
anderen Preisknöpfe auf der Seite sind grau, und die Zeile daneben zählt mit
(**warframe.market wird gefragt… 3 von 12**). Drücke **Stopp**, um vor der
nächsten Anfrage aufzuhören. Die bis dahin geholten Preise bleiben. Nach einem
Stopp bleiben die Knöpfe kurz grau, damit ein Doppelklick nicht die nächste
Abfrage startet. Das Schließen des Fensters beendet eine Abfrage auch.

**Die Zeile neben den Knöpfen** sagt, wie alt die Preise dieser Liste sind:

| Dort steht | Bedeutung |
| --- | --- |
| **Preise von warframe.market, geprüft 21.10.2026.** | Der Tag, an dem die aktuellen Preise geprüft wurden, oder der erste und letzte Tag (**18.10.2026 bis 21.10.2026**). |
| **3 Preise hier sind älter als 7 Tage.** | So viele sind nicht mehr aktuell. Dukaten zeigt für sie einen Strich, Ich suche und Ich biete zeigen den alten Preis mit seinem Alter. |
| **Kein Preis hier ist neuer als 7 Tage.** | Keiner ist mehr aktuell. |
| **3 Preise hier wurden von einer älteren Version des Trackers gespeichert; eine Abfrage holt sie neu.** | Siehe den nächsten Absatz. |
| **warframe.market wurde noch nicht gefragt.** | Für nichts auf dieser Liste gibt es einen Preis. |

**Nach dem Update von 1.5.2 oder älter** zeigt die Seite Dukaten einen Strich, wo
vorher ein Preis stand. Verloren ist nichts: Die ältere Version hat den mittleren
Preis nicht gespeichert, deshalb will das Programm jeden Preis noch einmal.
Drücke einmal **Platinum-Preise nachschlagen** unter der Tabelle der übrigen
Teile und einmal unter der Tabelle der gemeisterten Sets, falls dieser Abschnitt
ein Set aufführt (ohne eines hat er keine Tabelle und keinen Knopf). Ein Preis
wird einmal für das ganze Programm gespeichert: Ein Teil, das auf einer Seite
nachgeschlagen wurde, ist auf jeder Seite aktuell, die es aufführt, Ich biete
folgt also den Dukaten, wo beide dieselben Teile zeigen. Teile, die nur Ich suche
oder Ich biete aufführen, behalten ihren alten Preis, mit seinem Alter, bis du
dort den Knopf drückst.

**Wenn warframe.market ablehnt.** (Das gilt auch für Mods und Arkana: Das
Programm fragt dann nicht mehr von selbst nach ihnen, und der Preisknopf auf
ihren Seiten unter **Handel** ist diese 6 Stunden lang grau.) Die Seite kann eine Anfrage abweisen, zum
Beispiel weil sie zu viele bekommt. Das Programm hört dann sofort auf und
versucht es nicht erneut. 6 Stunden lang zeigt der Belohnungsbildschirm
**Platinum: Abfragen pausiert**, wo er keinen aktuellen Preis hat, und **Alle
Preise aktualisieren** ist grau. **Platinum-Preise nachschlagen** auf den Seiten für Prime-Teile geht noch, aber
eine weitere Ablehnung startet die 6 Stunden neu, lass es also eine Weile in
Ruhe. Preise, die du schon hast, bleiben.

War es die Anfrage eines Knopfs, die abgelehnt wurde, nennt die Zeile neben den
Knöpfen den Grund und endet mit **6 Stunden lang kein Aktualisieren.** War es die
Anfrage des Hotkeys, sagen die Karten das, und auf den Seiten sagt es der Hinweis
beim Überfahren von **Alle Preise aktualisieren**. Eine Abfrage eines Knopfs, die
in diesem Moment lief, endet ebenfalls, mit **Angehalten: warframe.market hat
inzwischen eine Anfrage abgelehnt.**

War die Seite gar nicht erreichbar, sagt die Zeile das, und du kannst den Knopf
noch einmal drücken.

### Mods und Arkana

Das Programm führt deine Mods und Arkana, Rang für Rang, mit dem, wofür sie
verkauft werden. Riven-Mods gehören nicht dazu; Riven-Preise haben eine eigene
Seite, **Rivens**. Die Namen von Mods und Arkana werden auf Englisch gezeigt,
auch bei einer anderen Spiel- oder Oberflächensprache.

**Wie sie hineinkommen.** Diese Version liest weder Mods noch Arkana aus
Bildschirmaufnahmen. Es gibt zwei Wege:

- **Von Hand.** Auf der Seite **Mods** oder **Arkana** in der Gruppe
  **Sammlung** doppelklickst du eine Zeile (oder markierst sie und drückst
  Enter). Wähle den Rang oder **Rang unbekannt**, trage ein, wie viele
  Exemplare du auf diesem Rang hast (die Zahl ist dein Bestand, nicht was
  dazukommt; jeden Rang trägst du einzeln ein), und drücke **Speichern**. **Alle**
  zeigt auch, was du noch nicht hast, und das Suchfeld findet einen Namen.
- **Aus einer Datei**, die ein anderes Programm geschrieben hat. Sie nennt jeden
  Mod mit der internen Kennung des Spiels, sie ist also nicht zum Tippen
  gedacht. In einem Terminal:

```
wf upgrades import FILE --dry-run
wf upgrades import FILE
```

Die erste Zeile sagt nur, was sich ändern würde. Die zweite sagt es auch und
schreibt dann sofort. Eine Datei, die sich als vollständig bezeichnet, setzt
jeden anderen Mod (oder jedes andere Arkanum), den du erfasst hast, auf 0. Die
Stückzahlen lassen sich auf der Seite **Import** zurücknehmen, unter **Was
frühere Importe geschrieben haben**, mit **Diesen Import zurücknehmen**; Preise,
die mit der Datei kamen, bleiben. Das Format steht auf Englisch in der Textdatei
`docs/DATA-SOURCES.md` im Programmordner, unter „The file of holdings and
prices“. Lade vorher die Spieldaten herunter.

**Für ein anderes Programm.** `wf upgrades write-holdings FILE` schreibt deine
Mods und Arkana in eine Datei desselben Formats, und `wf inventory --write FILE`
schreibt deine Teile, gebauten Dinge und Relikte in eine Datei.

**Was du hast.** Die Seiten **Mods** und **Arkana** in der Gruppe **Sammlung**
zeigen je eine Zeile mit **Bestand** (wie viele auf welchem Rang), **Stück** und
zwei Preisen: **Rang 0** (nicht gelevelt) und **Rang max**. Jeder ist das, was
der billigste Verkäufer verlangte, der in dem Moment im Spiel war. **Alle**,
**Im Besitz**, **Fehlt** und **Doppelte** (Mods) oder **Übrig** (Arkana) grenzen
die Liste ein.

Bei Arkana zählt **Stück** Exemplare ohne Rang. Ein Rang besteht aus
Exemplaren: Die Ränge 0 bis 5 brauchen 1, 3, 6, 10, 15 und 21 davon, ein
Arkanum auf Rang 5 zählt also als 21. **Bis Rang max** sagt, wie viele zum
höchsten Rang noch fehlen, oder **fertig** und wie viele übrig sind. **Fehlt**
zeigt auch ein Arkanum, von dem du erst einen Teil hast.

![Die Seite Mods der Gruppe Sammlung mit dem eigenen Bestand.](guide-de/mods.png)

![Die Seite Arkana der Gruppe Sammlung mit dem eigenen Bestand.](guide-de/arcanes.png)

**Was als übrig gilt.** Von einem Mod behältst du 1 Exemplar, das mit dem
höchsten Rang; jedes weitere ist übrig. Von einem Arkanum behältst du einen
vollen Stapel seines höchsten Rangs, und was darüber hinausgeht, ist übrig, in
ganzen Karten: Das Programm geht davon aus, dass sich ein Arkanum mit Rang nicht
wieder in einzelne Stücke teilen lässt. Requiem-Mods,
Operator-Mods und fehlerhafte Mods (flawed) zählen nie als übrig.

**Was ein Preis wert ist.** Ein Preis, der auf 2 Angeboten oder weniger beruht,
steht mit „nur 2 Angebote“ da und zählt in keine Summe. Ein Strich bedeutet,
dass kein Preis bekannt ist: Das Programm hat noch nicht gefragt, niemand hat
verkauft, oder das Ding wird dort nicht gehandelt. Unter **Rang max** steht der
Strich auch bei einem Ding ohne Ränge und bei Requiem-Mods. Ein Mod wird ohne Rang oder
auf höchstem Rang gehandelt, ein Exemplar auf einem Zwischenrang zählt deshalb
wie eines ohne Rang. Bei Arkana zählen volle Stapel zum Preis auf höchstem Rang
und der Rest zum Preis ohne Rang; ohne Preis für den höchsten Rang hat eine
Zeile mit vollem Stapel gar keinen Wert, und ein einzelnes übriges Stück zu 1
Platinum oder weniger hat auch keinen. Ob es sich lohnt, etwas vor dem Verkauf zu leveln,
rechnet das Programm nicht aus: Beide Preise stehen zum Vergleichen da.

**Abgeben und suchen.** Die Seiten **Mods** und **Arkana** in der Gruppe
**Handel** haben oben einen Umschalter: **Ich biete** und **Ich suche**. **Ich
biete** listet deine übrigen, mit ihrem Wert und einer Summe. **Ich suche**
listet die Mods, die du gar nicht hast, und die Arkana unter einem vollen
Stapel. Auf beiden Listen steht nur, was auf warframe.market gehandelt wird.

- **Ist weg** in der Spalte **Weg?** bucht 1 Karte als abgegeben. Hast du übrige
  Karten auf verschiedenen Rängen, fragt das Programm, welche. Es fragt nach,
  bevor es schreibt, und **Rückgängig** oben auf der Seite nimmt es zurück. Um
  einen ganzen Stapel auf einmal abzugeben, stell die Zahl auf der Seite in der
  Gruppe **Sammlung** ein.
- Exemplare, die weniger als 5 Platinum wert sind, werden nur gezählt, in einer
  Zeile unter der Tabelle; **Einblenden** listet sie mit. Bei Arkana gilt die
  Grenze für den Wert der ganzen Zeile.
- **Nachricht kopieren** kopiert die Zeilen der Tabelle als Nachricht für andere
  Spieler. Sie ist auf Englisch. **Als Textdatei speichern...** schreibt
  dieselbe Nachricht in eine Datei.

![Die Seite Mods der Gruppe Handel mit der Liste der übrigen Mods.](guide-de/trade-mods.png)

**Wie alt die Preise sind.** Auf diesen zwei Seiten nennt eine Zeile über der
Tabelle den Tag, an dem die Preise geprüft wurden. Eine zweite Zeile warnt, wenn
welche älter als die Haltedauer sind (7 Tage, wenn du nichts geändert hast), und
eine dritte, wenn welche mit dem Programm kamen und es selbst noch
nicht danach gefragt hat. Der Knopf unter diesen Zeilen fragt jetzt für die
gezeigten Zeilen, die keinen oder einen alten Preis haben. Während er fragt,
heißt er **Stopp**. Ein Klick fragt höchstens 100 davon ab; ein weiterer Klick
holt die nächsten, sonst holt sie das Programm mit der Zeit von selbst.

**Woher die Preise kommen.** Das Programm bringt Startpreise mit, jeden mit dem
Tag, an dem er abgefragt wurde; sie werden beim Start des Programms übernommen,
und ein neuerer eigener Preis bleibt. Danach hält das Programm sie von selbst
aktuell, **solange es offen ist**: eine Anfrage nach der anderen an
warframe.market, 1 je Minute, zuerst für das, was du hast, und nur für Preise,
die älter als 7 Tage sind (beides lässt sich einstellen, siehe unten). Sind alle
jünger, fragt es nach keinem Preis. Eine
ganze Runde durch alles, was der Markt handelt, braucht viele Stunden, in denen
das Programm läuft.

Einstellungen, Reiter **Spieldaten**, Karte **Preise von Mods und Arkana**:

- **Preise von Mods und Arkana von selbst holen** schaltet das aus.
- **Höchstens so viele Anfragen je Minute**: am Anfang 1, mehr als 10 geht nicht.
- **Einen Preis neu holen nach**: am Anfang 7 Tage, 3 bis 21.

Die Zeile darunter sagt, wie viele Preise aktuell sind und ob das Programm fragt,
wartet oder pausiert.

![Die Karte Preise von Mods und Arkana auf der Seite Einstellungen.](guide-de/card-upgrade-prices.png)

### Belohnungs-Overlay

Nachdem du auf einem Belohnungsbildschirm den Hotkey gedrückt hast, zeichnet das
Programm seine Antwort über das Spiel: einen **Rahmen** um die Karte, die du
nehmen solltest (sein innerer Rand ist der Rand der Karte, die Karte selbst
bleibt also unbedeckt) mit **NIMM DAS** darüber, und bis zu 5 Textzeilen unter
**jeder** Karte (zum Beispiel `Platinum: 15`, `45 Dukaten`, `noch nicht
gemeistert`, `FEHLT · MACHT SET VOLL`, `im Tresor`), die Zeilen jeder Karte auf einem
halbdurchsichtigen dunklen Kasten, damit man sie auch auf hellem Bild lesen
kann. Die Schriftfarbe, die von **NIMM DAS**, markiert über alle Karten den
besten Wert jeder Zeile, auch auf einer Karte, die du nicht nehmen sollst; alle
anderen Zeilen sind hellgrau. Am besten ist der höchste Platinum-Preis, die
meisten Dukaten, `noch nicht gemeistert` neben einem `schon gemeistert`, ein
`FEHLT`-Teil neben einem, das du hast, und ein Teil `im Tresor` neben einem, das
noch fällt: Seine Relikte fallen nicht mehr, es ist also schwerer wieder zu
bekommen. Liegen in einer Zeile alle Karten gleich,
ist keine farbig. In den Zeilen stehen dieselben Wörter wie auf der Seite
Belohnungen. Der Preis ist die erste Zeile, damit du die Karten auf
einer Höhe vergleichen kannst; bis die Antwort kommt, steht dort `Platinum: wird
geholt` (die anderen Wörter stehen unter **Dein erster Belohnungsbildschirm**).
Lohnt sich nichts, schreibt das Programm stattdessen **NICHTS LOHNT SICH** links
neben den Countdown und zeichnet keinen Rahmen. Ließ sich der Bildschirm nicht
lesen, zeichnet es nichts, und die Benachrichtigung sagt das.

**Wo die Zeilen stehen.** Direkt unter den Spielernamen (bis zu 4 Zeilen, wenn
alle 4 Spieler dieselbe Karte nehmen), bei jeder Karte gleich und bei 2, 3 und 4
Karten. Zeichnet eine Mission auf dem Stählernen Pfad ihren eigenen Kasten
**Steel Path Bonus** unter die mittleren Karten, deckt der dunkle Kasten ihn
zu: Die Zeilen des Programms sind wichtiger als dieser Bonustext.

**Farben.** Die Seite **Overlays**, Karte **Belohnungs-Overlay**, hat die Liste
**Farben** und eine Vorschau: ein erfundener Belohnungsbildschirm mit der
Zeichnung darauf, links hell und rechts dunkel, der sich mit jeder Wahl ändert,
sodass du die Farben ohne zu spielen einstellen kannst. Die Liste bietet
**Roter Rahmen, grüne Schrift** (Standard), **Oranger Rahmen, blaue
Schrift (für Farbenblinde)**, das der Rot-Grün-Achse ausweicht und für
Rot-Grün-Blindheit gedacht ist, je ein Eintrag für jedes Farbschema des
Programms, das sich auf hellem Bild gut liest (**Design Orokin** und so weiter;
der Rahmen nimmt die Akzentfarbe des Schemas, die Schrift sein Grün), und
**Eigene Farben**. Ein Farbschema oder einer der ersten beiden Einträge färbt
den Rahmen, **NIMM DAS**, die besten Werte und den Haken; die übrigen Zeilen
bleiben hellgrau auf dunklem Kasten. Bei **Eigene Farben** hat jeder Teil ein
eigenes Feld: **Rahmen der Karte, die du nehmen sollst**, **NIMM DAS**,
**Bester Wert einer Zeile**, **Übrige Zeilen**, **Hintergrund der Zeilen** (der
Kasten, der halbdurchsichtig bleibt) und **Haken auf deiner Wahl** (die
Scheibe; das Häkchen darin ist weiß, auf einer sehr hellen Scheibe schwarz).
Wählst du **Eigene Farben** zum ersten Mal, beginnen die Felder mit den gerade
geltenden Farben; danach bleiben deine eigenen Farben erhalten, auch wenn du
zwischendurch einen anderen Eintrag ansiehst. **Farbe des Designs** neben
einem Feld und **Alle auf die Farben des Designs** darunter setzen die Farben
des App-Designs wieder ein. Ein Feld nimmt eine Farbe wie
`#ff2a2a`; das kleine Quadrat daneben öffnet einen Farbwähler. Ein Wert, der
keine Farbe ist, wird nicht gespeichert. Eine Farbe, die auf hellem Bild, auf
dem Hintergrund der Zeilen oder auf den Karten der Seite Belohnungen schwer zu
lesen ist, wird mit einer Warnung gespeichert, ebenso eine Farbe für den besten
Wert, die der der übrigen Zeilen ähnelt. Die Farbe für den besten Wert einer
Zeile gilt auch auf der Seite **Belohnungen**. Die Wahl
wird sofort gespeichert und gilt, wenn das Overlay das nächste Mal gezeichnet
wird (**Über dem letzten Belohnungsbildschirm zeigen** zeigt sie). Das Kästchen
**Empfehlung über dem Spiel anzeigen** schaltet die ganze Zeichnung ab und damit
auch die Farbfelder.

Die Zeichnung verschwindet mit dem Belohnungsbildschirm: Alle halbe Sekunde
sieht das Programm nach dem gelben Wort **REWARDS** (in einem deutschen Spiel
**BELOHNUNGEN**, in den anderen Sprachen das Wort des Spiels) in der Kopfzeile des Bildschirms, und 2 Blicke hintereinander ohne es beenden die Zeichnung. Nach 15
Sekunden endet sie auf jeden Fall. Ein erneuter Druck auf den Hotkey ersetzt
sie. In einem französischen, spanischen, italienischen oder polnischen Spiel
liegt nur ein Teil dieses Worts dort, wo das Programm hinsieht; ist das zu
wenig, bleibt die Zeichnung ihre vollen 15 Sekunden. Das wurde an keinem
echten Spiel ausprobiert.

**Welches Relikt deins war.** Wenn du in der Lobby ein Relikt ausrüstest,
schreibt das Spiel seinen Namen in `EE.log`. Das Programm liest die letzte
solche Zeile vor dem Belohnungsbildschirm und zieht genau dieses Relikt aus
deinem Vorrat ab, ohne Rückfrage, wenn du es in der Verfeinerung hast, die das
Log zeigt (Intakt, Überragend, Makellos, Strahlend). Gibt es keine solche Zeile,
nimmt das Programm das Relikt, das das Spiel am Start der Mission für dich
geladen hat und das das Log mit seiner Verfeinerung nennt. Das Programm sieht
nicht, wenn du ein Relikt vor einer Mission verfeinerst, deshalb steht die
Verfeinerung aus dem Log oft nicht in deinem Vorrat. Ein Relikt wird immer nur
nach oben verfeinert. Kommt nur einer deiner Stapel in Frage (der einzige, den du
hast, oder der einzige unter der Verfeinerung aus dem Log), zieht das Programm es
dort ohne Rückfrage ab und schreibt dazu, als was es gelaufen ist („gelaufen als
Neo-Relikt: T11 [Strahlend]“). Kommen mehrere in Frage, fragt es, welches du
verfeinert hast. Hast du es nur über der Verfeinerung aus dem Log, ist dein Vorrat
veraltet, und es wird nichts abgezogen. Verfeinerst du das Relikt
bei der Reliktwahl einer laufenden Mission, zwischen den Runden einer endlosen
Mission, sagt das Log auch das: Hast du das Relikt nicht in der Verfeinerung, die
am Ende galt, zieht das Programm das ab, aus dem du es verfeinert hast, ohne zu
fragen. Hat das Log keine der
beiden Zeilen, rät das Programm anhand der Relikte auf dem Bildschirm und der
linken Karte und fragt, wenn mehr als eine Möglichkeit bleibt. Nimmst du Forma,
wird das Relikt aus deinem Vorrat abgezogen und sonst nichts gezählt. Das wurde
nur mit der Spielsprache Englisch ausprobiert. In jeder anderen Sprache kennt
das Programm die Sätze des Dialogs noch nicht: Dann antwortet stattdessen die
Zeile über das Relikt, das dein Spiel geladen hat, und das Log auf der Seite
Belohnungen sagt das.

**Deine Wahl im Spiel bestätigen.** Solange die Zeichnung steht, merkt sich das
Programm auch, welche Karte du im Spiel mit der linken Maustaste anklickst. Auf
dieser Karte erscheint ein grüner Haken; änderst du deine Meinung und klickst
eine andere Karte an, wandert der Haken, und die zuletzt angeklickte Karte zählt.
Wenn die Zeichnung verschwindet, wird diese Karte als deine Wahl festgehalten,
genau als hättest du **Genommen** gedrückt, und die Seite Belohnungen zeigt sie
mit demselben Weg zum Zurücknehmen. Klickst du keine Karte an, gibt dir das
Spiel die Belohnung deines eigenen Relikts, und das ist immer die linke Karte:
Wenn der Belohnungsbildschirm schließt, hält das Programm diese Karte genauso
fest, und die Zeile endet mit „kein Klick gesehen, als deine eigene Karte
genommen“. **Genommen** auf einer anderen Karte verschiebt die Wahl dorthin.
Ohne Klick wird nichts festgehalten, wenn die Zeichnung nicht zu sehen war,
nicht mit dem Belohnungsbildschirm endete (sie lief in ihre 15 Sekunden oder
wurde ersetzt), der Schalter für das Lesen der Klicks oder der für die eigene
Karte aus ist, die Maus nicht gelesen werden konnte oder die linke Karte nicht
erkannt wurde. Ein Klick, bevor die Zeichnung da ist, wird nicht gesehen: Klicke
erst, wenn sie erschienen ist. Wählst du im Spiel mit Tastatur oder Controller,
schalte **Deine eigene Karte (die linke) zählen, wenn du keine anklickst** aus:
Dann sieht das Programm keinen Klick. Hast du schon **Genommen** auf der Seite
gedrückt, wird nichts ein zweites Mal festgehalten. Klicks außerhalb der Karten
werden ignoriert. Ein Klick, der ankommt, nachdem das Programm bemerkt hat, dass der
Belohnungsbildschirm weg ist (der nächste Bildschirm), ist keine Wahl; im Log
steht „click: after the screen closed“. Wird derselbe Belohnungsbildschirm mehr
als einmal gelesen (der Hotkey noch einmal gedrückt oder von mehr als einem
deiner Geräte gesendet), innerhalb von 20 Sekunden, zählt er trotzdem als eine
Wahl: Der Bildschirm wird einmal festgehalten, und ein erneuter Klick oder Druck
auf **Genommen** verschiebt nur die Wahl. Forma ist auch eine Wahl: Deinem
Inventar wird nichts hinzugefügt, aber das geöffnete Relikt wird aus deinem
Vorrat abgezogen, mit demselben Zurücknehmen. Der Schalter dafür ist **Die
angeklickte Karte als meine Wahl zählen**, der zweite dieser Karte (am Anfang an, gilt
sofort, grau, während das Overlay aus ist). Der Knopf **Über dem letzten
Belohnungsbildschirm zeigen** zeigt den Haken, wenn du klickst, hält aber nie
etwas fest.

Darunter steht **Deine eigene Karte (die linke) zählen, wenn du keine
anklickst** (am Anfang an, gilt sofort, grau, während keine Klicks gelesen
werden), der Schalter für den Fall ohne Klick.

Die Seite **Overlays**, Karte **Belohnungs-Overlay**, hat den Schalter
**Empfehlung über dem Spiel anzeigen** (am Anfang an, gilt sofort) und den Knopf
**Über dem letzten Belohnungsbildschirm zeigen**. Der Knopf zeichnet die letzte
Lesung für 5 Sekunden noch einmal über das Spielfenster, ohne nach der Kopfzeile
zu suchen, damit du Aussehen und Ort prüfen kannst, ohne einen Lauf zu spielen.
Er ist grau, mit dem Grund darunter, wenn noch kein Belohnungsbildschirm gelesen
wurde oder das Spielfenster nicht gefunden wird. Das Overlay braucht dasselbe wie
das Farbraster (siehe unten): das Spiel als X11-Fenster. Lässt es sich nicht
zeigen, wird die Benachrichtigung wie zuvor geschickt, und die Seite zeigt den
Grund.

### Farbraster

Die Farbpalette im Arsenal ist eine Tabelle kleiner Quadrate, und eines durch
Abzählen zu finden, ist mühsam. Die Seite **Overlays**, Karte **Farbraster**,
legt ein durchsichtiges Raster darüber: die Buchstaben A bis E über den Spalten
und die Zahlen 1 bis 18 neben den Zeilen, sodass ein Quadrat einen Namen hat,
etwa **B7** (Spalte B, Zeile 7).

1. Öffne die Farbpalette im Spiel.
2. Öffne im Programm **Overlays** und drücke **Start**. Beim ersten Mal erscheint
   in der Mitte des Bildschirms ein Raster mit einem gelben gestrichelten Rahmen.
   Das ist der Ausrichtmodus.
3. Bring das Raster über die Palette: Zieh es mit der linken Maustaste, zieh das
   gelbe Quadrat unten rechts (oder halte beim Ziehen die Umschalttaste), um die
   Größe zu ändern. Die Pfeiltasten verschieben es um 1 Pixel, mit Umschalt
   ändern sie die Größe, und mit Strg wird der Schritt 10 Pixel.
4. Drücke die **Eingabetaste** oder doppelklicke auf das Raster. Jetzt ist es
   fixiert: Klicks gehen durch es hindurch zum Spiel, und das Programm merkt
   sich, wo es liegt.

**Esc** während Schritt 3 nimmt deine Änderungen zurück. **Lösen** lässt dich
erneut ausrichten, **Fixieren** tut, was die Eingabetaste tut, **Stopp** entfernt
das Raster, und **Position zurücksetzen** vergisst den gespeicherten Ort und
beginnt das Ausrichten von vorn. **Start** legt das Raster wieder dorthin, wo du
es fixiert hast. Unter den Knöpfen kannst du **Feldnamen** anhaken, um den Namen
in jedes Quadrat zu schreiben, und die **Schriftgröße** und die **Deckkraft der
Linien** ändern; das Raster folgt sofort.

Das Raster zeichnet nur. Es liest nichts aus dem Spiel, sendet dem Spiel keine
Tasten oder Mausklicks und bleibt nicht, wenn das Programm geschlossen wird. Es
braucht das Spiel als gewöhnliches Fenster im X11-Teil deines Desktops (auf dem
getesteten System, Garuda mit KDE Plasma unter Wayland, ist das Warframe von
Steam eines). Zeigt **Start** stattdessen eine rote Meldung, schick sie der
Person, die dir das Programm gegeben hat, oder an die Stelle, von der du es
heruntergeladen hast, zusammen mit einem Bericht (siehe **Fehler finden**). Andere
Desktops (GNOME, Hyprland, Sway) und Bildschirme mit gebrochener Skalierung
wurden nicht ausprobiert.

### Belohnungsbilder

Unter Einstellungen, Reiter **Aufnahme**, ist die Karte **Belohnungsbilder**
aus, bis du **Von jedem Belohnungsbildschirm ein Bild behalten** anhakst. Dann
speichert das Programm jedes Mal, wenn der Hotkey einen Belohnungsbildschirm
liest, ein Bild des ganzen Spielfensters in den dort gezeigten Ordner, einen
Unterordner pro Tag, benannt nach der Uhrzeit, zum Beispiel
`2026-10-21/14:32:19:123.jpg`. **Ordner wählen...** ändert den Ordner, und
**Ordner öffnen** zeigt ihn in deinem Dateimanager. Die Seite Belohnungen nennt
das Bild, das sie gerade gespeichert hat; klicke auf die Zeile, um den Ordner zu
öffnen.

Mit den Bildern kannst du nachsehen, was auf dem Bildschirm stand, oder die
Stellen prüfen, die das Programm liest. Jedes Bild ist bei 4K etwa 1,3 MB groß
und zeigt das ganze Fenster, die Namen der Leute in deinem Team sind also darauf.
Sie bleiben auf deinem Rechner. Die Zeile unter den Einstellungen sagt, wie
viele Bilder es sind, wie viel Platz sie belegen und welche Tage sie abdecken.

**Bilder in den Papierkorb nach ... Tagen** räumt für
dich auf: Beim Start des Programms geht jeder Tagesordner, der älter ist, in den
Papierkorb, wo du ihn noch zurückholen kannst. Voreingestellt sind 30 Tage;
**nie** behält alle. Verschoben werden nur Ordner, die wie ein Datum heißen und
nichts außer diesen Bildern enthalten. Ein Ordner mit einer anderen Datei darin
bleibt, wo er ist.

### Wann neu holen

- **Oberflächensprache:** Einstellungen, Reiter Darstellung,
  **Oberflächensprache**: Automatisch nimmt die Sprache des Systems, wenn das
  Programm sie hat, sonst Englisch, oder wähle English, Deutsch, Français,
  Español, Italiano, Português, Polski oder Türkçe. Die letzten 6 sind
  maschinell übersetzt, und niemand hat sie gegengelesen; die Liste sagt das.
  Diese Anleitung, die Patchnotes und das Installationsprogramm gibt es nur auf
  Englisch und Deutsch. Sie bestimmt
  die Sprache des Fensters, des Overlays und der Meldungen des Programms, nicht
  die Namen der Dinge im Spiel. Sie wird beim Start des Programms gelesen; nach
  einer Änderung bietet die Karte **Jetzt neu starten** an.
- **Spielsprache:** Einstellungen, Reiter Darstellung, **Spielsprache**:
  Automatisch nimmt, was das Log des Spiels sagt, oder wähle eine der 8
  Sprachen. Sie bestimmt, wie der Belohnungsbildschirm und deine
  Inventar-Aufnahmen gelesen werden, und bei einer anderen Sprache als Englisch nennt jede Seite Teile,
  Gegenstände und Relikte so wie das Spiel. Die Suchfelder finden sie unter
  beiden Namen, und ein Name kann auf beide Arten getippt werden. Knöpfe und
  Überschriften folgen dagegen der **Oberflächensprache**. Die Handelsnachricht,
  die Dateien aus den Handelslisten und die Namen der Riven-Waffen bleiben
  englisch. Sie gilt ab der nächsten Lesung und für eine Seite, wenn du sie neu
  öffnest; die Namen dieser Sprache kommen mit der nächsten Aktualisierung der
  Spieldaten (**Jetzt aktualisieren**), und zum Lesen braucht es das Paket
  dieser Sprache: `tesseract-data-deu`, `-fra`, `-spa`, `-ita`, `-por`, `-pol`
  oder `-tur`. Das Installationsprogramm installiert das englische und das
  deutsche; ein anderes installierst du selbst, zum Beispiel mit
  `sudo pacman -S tesseract-data-fra` in einem Terminal. Das Archiv für Systeme
  ohne pacman bringt alle mit. Aktualisiere die Spieldaten nach einem Update des
  Programms einmal vor dem ersten Import in dieser Sprache: Dabei werden auch die Namen
  der Dinge gespeichert, die das Programm nicht erfasst. Solange das Paket oder
  diese Namen fehlen, sagt **Scan starten** das und liest nichts. `wf scan` auf
  der Kommandozeile liest in derselben Sprache und sagt, in welcher. Deutsch
  wurde an zwei Aufnahmen der Ansicht **Verkaufen** eines deutschen Spiels
  gemessen, nicht an den Reitern des Inventars und noch nicht von jemandem, der
  mit dem Programm neben einem Spiel gespielt hat. Französisch, Spanisch,
  Italienisch, Portugiesisch, Polnisch und Türkisch tragen in der Liste den
  Zusatz „nicht an einem echten Spiel ausprobiert“: Sie wurden an Bildern aus
  öffentlichen Videos gemessen, und ihr Inventar-Import liest deutlich
  schlechter als der Belohnungsbildschirm. Bei einem Import in einer anderen
  Sprache als Englisch wird nach einer gebauten Waffe oder einem Warframe gefragt, dessen Rang nicht
  gelesen wurde und für den es eine Blaupause gibt, weil es diese Blaupause sein
  kann.
- **Spieldaten:** Sobald der erste Download erledigt ist, aktualisiert das
  Programm sie von selbst höchstens einmal am Tag, sodass ein Warframe-Update
  oder ein Wechsel der Relikte ohne dein Zutun ankommt. Das Kästchen
  **Spieldaten einmal am Tag von selbst aktualisieren** unter Einstellungen,
  Reiter Spieldaten, schaltet das aus; die Zeilen darunter sagen, wann die
  nächste Prüfung kommt, was der letzte Lauf getan hat und, nach einem
  fehlgeschlagenen Lauf, was schiefging und wann das Programm es wieder
  versucht (nach einem Fehlschlag wartet es einen Tag). Der erste Download
  bleibt der Knopf auf der Seite Einrichtung, und **Jetzt aktualisieren** und
  **Neu herunterladen erzwingen** unter Einstellungen, Reiter Spieldaten, gehen
  jederzeit. Die Zeile dort wird gelb, wenn die Daten älter als 14 Tage sind;
  bei angehaktem Kästchen passiert das nur, wenn die tägliche Aktualisierung
  immer wieder fehlschlägt. Beim Aktualisieren wird auch neu gelesen, welche
  Relikte im Tresor sind.
- **Das Programm selbst:** Einmal am Tag fragt das Programm GitHub, wo es
  veröffentlicht ist, ob es eine neuere Version gibt. Das Kästchen **Einmal am
  Tag von selbst nach einer neuen Version des Programms sehen** unter
  Einstellungen, Reiter Spieldaten, Gruppe **Programm-Updates**, schaltet das
  aus. Der Knopf **Nach Updates suchen** daneben fragt sofort, ob das Kästchen an
  ist oder nicht, und antwortet auf der Seite: dass du auf dem neuesten Stand
  bist, dass eine Version da ist oder warum er nicht prüfen konnte (keine
  Verbindung oder noch keine veröffentlichte Version). Eine fehlgeschlagene
  Prüfung wird erst am nächsten Tag wiederholt. Es wird nichts heruntergeladen
  oder installiert.
- **Inventar:** wenn sich dein Bestand außerhalb des Programms geändert hat. Das
  Programm zählt, was du mit **Genommen** bestätigst, aber nicht, was du im Spiel
  baust, verkaufst oder handelst. Erfasse das Inventar von Zeit zu Zeit neu. Ein
  neuer Import ersetzt die alten Zahlen der Zeilen, die du anhakst. Für kleine
  Korrekturen nimm **Sammlung**, Reiter **Hinzufügen und korrigieren**. Mods und
  Arkana gehören nicht zum Inventar-Import: Sie ändern sich, wenn du sie
  korrigierst, eine neue Datei einliest oder eines als weg buchst (siehe **Mods
  und Arkana**).

### Von vorn anfangen

Auf der Seite Einstellungen hat der Reiter **Zurücksetzen** zwei Knöpfe. Jeder
fragt noch einmal, bevor er etwas löscht; **Abbrechen** ist dort die
Voreinstellung.

- **Mein Inventar löschen...** löscht deine Teile, Gegenstände, Relikte, Mods,
  Arkana und die
  Meisterschaft, den Verlauf der Importe und die verworfenen Lesungen. Deine
  Einstellungen, die Spieldaten, die Preise und der Riven-Verlauf bleiben. Nimm
  es, um dein Inventar von Grund auf neu zu erfassen. Zuerst geht eine Sicherung
  in den Papierkorb, dann wird gelöscht, dann startet das Programm neu. Um das
  Inventar zurückzuholen, öffne in Dolphin den **Papierkorb**, zieh die Datei
  `inventory-before-delete-….json` in deinen persönlichen Ordner, nimm dann
  **Aus Sicherung wiederherstellen...** auf der Seite Sammlung, Reiter
  **Hinzufügen und korrigieren**, und wähle diese Datei. Das bringt die Teile,
  Gegenstände, Meisterschaft, Relikte, Mods, Arkana und verworfenen Lesungen
  zurück, nicht den Verlauf der Importe.
- **Alles löschen...** löscht all das und außerdem deine Einstellungen (Hotkey,
  Belohnungsbereiche, Design), die heruntergeladenen Spieldaten, das
  gespeicherte Profil, die Logdateien, die Berichte, die Preise, die Seiten, die
  **Im Browser öffnen** geschrieben hat, und den Riven-Verlauf. Der Riven-Verlauf
  lässt sich nicht erneut herunterladen: Die Quelle bietet nur die aktuelle Woche.
  Die Dateien gehen in den Papierkorb. Deine eigenen Aufnahmen und
  Bildschirmfotos bleiben, ebenso das Programm. Danach startet es neu und öffnet
  die Seite Einrichtung, wie beim ersten Start.

## Aktualisieren

Gibt es eine neuere Version, sagt das Programm das: Ein Balken oben im Fenster
meldet **Version … ist da (du hast …)**, mit dem Link **Release-Seite**. Der
Balken bleibt, bis du diese oder eine spätere Version installiert hast. Es wird
nichts für dich heruntergeladen; öffne die Release-Seite, lade dort das Archiv
herunter und folge den Schritten unten. Das Programm sieht einmal am Tag von
selbst nach einer neuen Version, und der Knopf **Nach Updates suchen**
(Einstellungen, Reiter Spieldaten) sieht sofort nach; beides steht unter **Wann
neu holen**.

Wenn die Person, die dir das Programm gegeben hat, oder die Stelle, von der du
es heruntergeladen hast, ein neues Archiv anbietet, steht in dessen Datei
`PATCHNOTES.de.pdf`, was sich geändert hat. So installierst du es:

1. Speichere das neue Archiv in deinem Ordner `Downloads`. Lass das installierte
   Programm, wo es ist. Nur wenn `Downloads` schon einen Ordner namens
   `warframe-tracker` enthält (vom Entpacken übrig), verschiebe diesen in den
   Papierkorb, damit sich der neue entpacken lässt.
2. Vergleiche das Archiv mit der Release-Seite, wie unter **Installieren**,
   Schritt 1 (**Download prüfen**). Klicke dann mit der rechten Maustaste auf das
   Archiv, wähle **Entpacken** und **Hierher entpacken**.
3. Öffne den neuen Ordner `warframe-tracker`, klicke mit der rechten Maustaste
   auf eine leere Stelle und wähle **Terminal hier öffnen**. Tippe
   `./install.sh` und drücke die Eingabetaste.
4. Das Installationsprogramm findet die installierte Version und stellt bis zu
   drei Fragen, jede endet mit `[J/n]`, wobei die Eingabetaste Ja bedeutet: **Das
   Programm läuft. Jetzt schließen?** (nur solange es läuft), **In den
   Papierkorb verschieben und diese Version an seine Stelle setzen?** und
   **Warframe Tracker jetzt starten?**. Drücke jedes Mal die Eingabetaste. Fehlt
   ein Paket oder die Gruppe `input`, kommen auch die Fragen der ersten
   Installation (siehe **Installieren**). Die neue Version liegt dann dort, wo die
   alte war, und die Kopie in `Downloads` ist weg. Deine Daten und
   Einstellungen bleiben, wo sie sind.
5. Wurde das Spiel aktualisiert, drücke auf der Seite Einrichtung **Spieldaten
   aktualisieren** oder überlass es dem Programm, das die Daten von selbst einmal
   am Tag aktualisiert.

**Welche Version habe ich?** Die letzte Zeile der Seite **Einstellungen** zeigt
`Version` und eine Zahl wie `1.2`, dahinter einen kurzen Code und ein Datum. In
einem Terminal gibt `wf doctor` dasselbe in seiner ersten Zeile aus. Bei einem
Archiv nennt die erste Zeile seiner `PATCHNOTES.de.pdf` die Zahl, den Code und
das Datum.

**Was ist neu.** Nach einem Update öffnet das Programm einmal ein kleines
Fenster, **Was ist neu**: die Änderungen seit deiner Version, mit `neu`
markiert. Drücke **OK**, um es zu schließen. Eine frische Installation zeigt
nichts. Um es erneut zu lesen, drücke **Was ist neu** am Ende der Seite
**Einstellungen**.

## Fehler finden

Wenn etwas nicht geht, geh diese Punkte der Reihe nach durch.

1. **Sieh dir die Seite Einrichtung an.** Sie zeigt, was fehlt. Eine Karte mit
   **Offen** sagt, was zu tun ist.
2. **Erstelle einen Bericht.** Öffne die Einstellungen, Reiter **Belohnungen**,
   und drücke **Bericht erstellen**. Er schreibt eine Textdatei und zeigt ihren
   Namen; **Berichtsordner öffnen** zeigt die Datei in deinem Dateimanager.
   Startet das Programm nicht, öffne ein Terminal (in irgendeinem Ordner) und
   tippe:

        wf report

    Er gibt aus, wo die Datei liegt. Die letzten 5 Berichte werden behalten.

3. **Schick diese Datei** an die Person, die dir das Programm gegeben hat, oder
   an die Stelle, von der du es heruntergeladen hast. Das Programm selbst
   sendet nichts. Du kannst die Datei öffnen und zuerst lesen: Es ist reiner
   Text.

    Darin stehen: das Ergebnis von `wf doctor` (unten), was dein Rechner und
    deine Bildschirme sind, die Einstellungen, die du geändert hast, Fakten über
    das Spielfenster und das Log `EE.log` des Spiels (nie sein Text), wie viele
    Zeilen die Datenbank hat (nicht, was du besitzt), die letzten Anfragen an
    Server, Fehler, die letzten Zeilen des eigenen Logs des Programms und Spuren
    von Abstürzen. Er nennt auch deine Eingabegeräte. Geschwärzt sind dein
    persönlicher Ordner (als `~` geschrieben), dein Anmeldename, deine
    Account-ID, dein Spielername, Mail-Adressen und IP-Adressen.

4. **Sag dazu auch**, was du getan hast, was du erwartet hast und was
   stattdessen passiert ist, und ungefähr wann. Ein Bildschirmfoto des Fensters
   des Programms hilft.

**Um selbst nachzusehen**, tippe `wf doctor` in einem Terminal. Er prüft die
Pakete, die input-Gruppe, den Hotkey, das Log des Spiels, die Daten und das
Spielfenster. Er ändert nichts und sendet nichts. Jede Prüfzeile beginnt mit
`OK`, `INFO`, `WARN` oder `FAIL`. `INFO`-Zeilen sind Hinweise. Vor dem ersten
Start sind `WARN`-Zeilen zu Hotkey, Spieldaten, Spiel-Log und Spielfenster
normal: Darum kümmert sich die Seite Einrichtung. Behebe zuerst die anderen
`WARN`- und die `FAIL`-Zeilen.

**Das eigene Log des Programms** ist eine Textdatei je Woche, etwa
`2026-W43.log`; die letzten 4 werden behalten. Einstellungen, Reiter
**Belohnungen**, **Ordner öffnen** zeigt sie. Darin stehen jeder Start und jedes
Ende, die Lesungen, der Hotkey mit dem Namen des Geräts, von dem er kam, Klicks
im Spiel (ohne die Stelle auf dem Bildschirm), was festgehalten wurde, Anfragen
an Server, Importe des Inventars und Fehler. Der Bericht enthält die letzten
Zeilen schon.

Wenn `wf` „command not found“ (Befehl nicht gefunden) ist, tippe
`~/.local/bin/wf report` (oder `~/.local/bin/wf doctor`). Der Befehl
funktioniert nach deiner nächsten Anmeldung.

### Häufige Fälle

- **`./install.sh` sagt `pacman nicht gefunden`.** Dein Linux ist nicht auf
  Arch-Basis. Nimm stattdessen den tragbaren Download (siehe **Systeme ohne
  pacman**).
- **Der Paketschritt schlägt mit „404“ oder „failed retrieving file“ fehl.**
  Dein System braucht zuerst ein Update. Unter Garuda tippe `garuda-update` in
  einem Terminal und drücke die Eingabetaste (auf anderen Systemen auf
  Arch-Basis: `sudo pacman -Syu`). Starte dann `./install.sh` noch einmal.
- **Der Hotkey tut nichts.**
    - Karte 2 der Einrichtung muss **Fertig** zeigen. Sagt sie, dass du dich neu
      anmelden sollst, tu das.
    - Karte 3 der Einrichtung muss deine Taste zeigen. Drücke **Taste testen**
      und dann die Taste. Steht dort **empfangen**, kommt die Taste an.
    - Die Taste wirkt nur, während das Warframe-Fenster die Tastatur hat.
    - Das Programm muss laufen. Die Taste wird darin gelesen.
    - Einstellungen, Reiter **Belohnungen**, hat **Testaufnahme auslösen**. Das
      tut dasselbe wie der Hotkey. Geht es und die Taste nicht, liegt es an der
      Taste.
- **Das Programm startet, zeigt aber nichts Nützliches.** Öffne die
  Einrichtung. Die erste Karte sagt meist, warum: Die Spieldaten sind nicht
  heruntergeladen.
- **Der Download der Spieldaten schlägt fehl.** Prüfe deine Internetverbindung
  und drücke den Knopf noch einmal. Die Karte zeigt den Fehler.
- **Das Spiel wird nicht gefunden (Karte 5).** Das Spiel muss in einem
  Fenstermodus laufen. Unter Einstellungen, Reiter Aufnahme, zeigt
  **Erkennen...** die offenen Fenster. Die Einstellung **Fenstername des
  Spiels** enthält das Wort `warframe`. Sie zählt als Teil der Fensterklasse oder
  als ganzer Titel. Ist deine anders, wähle das Fenster in der Liste
  **Erkennen...**.
- **Auf einem Belohnungsbildschirm kommen die Namen falsch heraus.** Prüfe, dass
  das Spiel auf die Sprache unter **Spielsprache** eingestellt ist, in einem
  Fenstermodus, und dass die Skalierung der Oberfläche im Spiel die
  voreingestellte ist. Kalibriere dann (siehe **Dein erster
  Belohnungsbildschirm**). Auf einem Bildschirm, der kein Belohnungsbildschirm
  ist, sind falsche Namen normal.
- **Ein geöffnetes Relikt wird nicht erkannt.** Die Daten sind älter als das
  Relikt. Drücke **Spieldaten aktualisieren** (die tägliche Aktualisierung
  brächte es innerhalb eines Tages).
- **Ich habe nur einen Monitor und sehe nichts.** Das Fenster des Programms
  liegt hinter dem Spiel. Siehe **Ein Monitor oder zwei**.
- **Die Seite Import findet nichts.** Mach Bilder der Reiter des Inventars,
  nicht von einem Menü oder Ladebildschirm, mit lesbaren Namen.
- **In meinen Einträgen stimmt etwas nicht.** Nimm **Sammlung**, Reiter
  **Hinzufügen und korrigieren**, oder nimm den letzten Import zurück (Seite
  Import, **Was frühere Importe geschrieben haben**, **Diesen Import
  zurücknehmen**).

**Ändere die Einstellungsdatei oder die Datenbank nicht von Hand.** Nimm die
Seiten des Programms. Eine falsche Änderung von Hand ist der schnellste Weg zu
einem Fehler, der schwer zu finden ist.

## Wo deine Daten liegen

Der Programmordner enthält keine persönlichen Daten, ihn zu löschen kostet dich
also nichts. Zum Entfernen des Programms siehe **Programm entfernen**.

| Was | Wo |
| --- | --- |
| Deine Einstellungen, die von den Vorgaben abweichen | `~/.config/warframe-tracker/config.toml` |
| Größe und Lage des Fensters, Ort des Farbrasters, die neueste Version, deren „Was ist neu“ du gesehen hast | `~/.config/warframe-tracker/warframe-tracker.conf` |
| Die Datenbank: Gegenstände, dein Inventar mit Mods und Arkana, Verlauf der Importe, Preise | `~/.local/share/warframe-tracker/warframe.sqlite` |
| Heruntergeladene Spieldaten | `~/.local/share/warframe-tracker/` |
| Die Seite, die **Im Browser öffnen** auf den Handelsseiten schreibt (`i-want.html`, `i-offer.html`) | `~/.local/share/warframe-tracker/trading/` |
| Das Log, eine Datei je Woche (`2026-W43.log`), die letzten 4 bleiben; auch die Spur eines Absturzes | `~/.local/share/warframe-tracker/logs/` |
| Berichte von **Bericht erstellen** oder `wf report`, die letzten 5 bleiben | `~/.local/share/warframe-tracker/reports/` |
| Kleine Bilder, die das Farbschema zeichnet | `~/.cache/warframe-tracker/glyphs/` |
| Belohnungsbilder, nur wenn du sie eingeschaltet hast | der Ordner unter Einstellungen, Reiter Aufnahme, **Belohnungsbilder** (standardmäßig `~/Pictures/warframe-rewards`) |

`~` steht für deinen persönlichen Ordner. Die Ordner, deren Namen mit einem Punkt
beginnen (`.config`, `.local`, `.cache`), sind **versteckt**: Dolphin zeigt sie
erst, wenn du Strg+H drückst (oder in seinem Menü **Versteckte Dateien
anzeigen** wählst). Noch einmal Strg+H blendet sie wieder aus.

Um deine Einträge zu sichern, kopiere `warframe.sqlite` und `config.toml`, oder
nimm **Sicherung speichern...** auf der Seite Sammlung, Reiter **Hinzufügen und
korrigieren**. Die heruntergeladenen Spieldaten lassen sich jederzeit neu holen.
Dein Inventar und der Verlauf der Importe nicht.

## Was das Programm über das Netz sendet

**Es liest nie den Arbeitsspeicher des Spiels und drückt nie eine Taste im
Spiel.** Es liest ein Bild des Spielfensters und die eigene Logdatei des Spiels,
dazu den Hotkey und, solange das Belohnungs-Overlay steht, Linksklicks im
Spielfenster. Das Ergebnis erscheint im eigenen Fenster des Programms. Über das
Spiel zeichnet das Programm nur die zwei Bilder der Seite **Overlays**, die
Empfehlung über dem Belohnungsbildschirm und das Farbraster: durchsichtige
Bilder, die jeden Klick durchlassen. Um die Zeichnung zusammen mit dem
Belohnungsbildschirm zu beenden, sieht das Programm einen schmalen Streifen des
Spielfensters an, die Kopfzeile, zweimal je Sekunde, solange die Zeichnung steht;
das ist ein Bildlesen wie beim Hotkey, und es bleibt im Arbeitsspeicher. Keine
der beiden Zeichnungen schickt dem Spiel etwas.

**Die input-Gruppe** lässt das Programm Tastenereignisse deiner Tastatur lesen,
so hört es den Hotkey, während das Spiel die Tastatur hat. Das Programm wartet
auf seine eine Taste, hält keine Tastendrücke fest und hindert die Taste nicht
daran, das Spiel zu erreichen. Die Gruppe lässt das Programm auch Mausklicks
sehen. Es öffnet deine Maus nur, solange die Belohnungszeichnung steht und der
Schalter **Die angeklickte Karte als meine Wahl zählen** an ist, und schließt sie
wieder, wenn die Zeichnung verschwindet. Von dem, was es liest, behält es nur
Linksklicks, die gemacht wurden, während das Spielfenster den Fokus hat, und für
diese fragt es die Position des Zeigers ab, um herauszufinden, welche Karte du
angeklickt hast; alles andere wird verworfen. Gespeichert wird nur die Karte,
die du gewählt hast, und der Klick erreicht das Spiel unverändert. Das Log
(Einstellungen, Reiter Belohnungen, Log) sagt in wenigen Worten, welche Karte
gezählt wurde oder dass ein Klick ignoriert wurde (außerhalb der Karten, Spiel
nicht im Fokus), nie, wo der Zeiger war. Ist der Schalter aus, liest das
Programm keine Mausereignisse.

**Anfragen gibt es nur in diesen Fällen:**

| Wann | An | Wofür |
| --- | --- | --- |
| Einrichtung **Spieldaten herunterladen**, Einstellungen **Jetzt aktualisieren**; sind die Daten da, auch von selbst höchstens einmal am Tag | `origin.warframe.com`, `content.warframe.com` (öffentliche Daten von Digital Extremes) und die Seite mit den Drop-Tabellen auf `warframe-web-assets.nyc3.cdn.digitaloceanspaces.com` | Daten zu Gegenständen, Rezepten und Relikten und was im Tresor ist |
| Öffnen der Seite Risse, **Liste neu abrufen** und von selbst, solange diese Seite offen ist | `api.warframestat.us`; schlägt das fehl oder hinkt es dem Spiel hinterher, der Weltzustand des Spiels unter `api.warframe.com/cdn/worldState.php` und die Knotennamen von `raw.githubusercontent.com` | die offenen Risse |
| Öffnen der Seite Rivens, einmal je Programmlauf | `www-static.warframe.com` | wöchentliche Riven-Handelsdaten |
| Der Hotkey auf einem Belohnungsbildschirm (oder **Testaufnahme auslösen**), sofern du **Platinum-Preise für den Belohnungsbildschirm nachschlagen** nicht abgehakt hast | `api.warframe.market` | Platinum-Preise der gezeigten Belohnungen (höchstens 4), sofern kein Preis der letzten 7 Tage gespeichert ist; wie oft jede davon in den letzten 30 Tagen verkauft wurde, sofern danach nicht in den letzten 7 Tagen gefragt wurde; auch die Gegenstandsliste des Markts, wenn eine Belohnung darin fehlt und die Liste älter als einen Tag ist |
| Dukaten, Ich suche, Ich biete: **Platinum-Preise nachschlagen** | `api.warframe.market` | Platinum-Preise, die fehlen oder älter als 7 Tage sind; zuerst die Gegenstandsliste des Markts, nach derselben Regel |
| Dukaten, Ich suche, Ich biete: **Alle Preise aktualisieren** | `api.warframe.market` | dasselbe, auch für noch aktuelle Preise, außer für solche, die vor weniger als 1 Stunde geprüft wurden |
| Von selbst, solange das Programm offen ist, sofern du **Preise von Mods und Arkana von selbst holen** nicht abgehakt hast | `api.warframe.market` | der Preis eines Mods oder Arkanums je Anfrage, höchstens 1 je Minute (bis zu 10, wenn du es so einstellst), nur wo er fehlt oder älter als 7 Tage ist; auch die Gegenstandsliste des Markts, wenn keine gespeichert ist oder etwas, das du hast, in einer mehr als einen Tag alten Liste fehlt |
| Mods und Arkana in der Gruppe **Handel**: der Preisknopf | `api.warframe.market` | Preise der gezeigten Zeilen, die fehlen oder älter als 7 Tage sind, oder die Gegenstandsliste des Markts, wenn sie noch nicht da ist |
| Import, Karte **Bilder der Gegenstände**: von selbst nach einem übernommenen Import und höchstens einmal am Tag, oder der Knopf mit dem runden Pfeil | `content.warframe.com` | Symbole der Gegenstände |
| Einstellungen, Gruppe **Programm-Updates**: von selbst höchstens einmal am Tag, oder der Knopf **Nach Updates suchen** | `api.github.com` (die neueste Version im öffentlichen Ablageort) | die Nummer der neuesten Version und ihre Webseite |
| Import, Karte **Meisterschaft aus deinem Warframe-Profil**, nur mit eingetragener Account-ID: von selbst höchstens einmal am Tag, oder der Knopf mit dem runden Pfeil | `api.warframe.com/cdn/getProfileViewingData.php` | welche Gegenstände du je gelevelt hast |

Das Programm sendet nirgendwohin Kontodaten außer deiner Account-ID, und das nur
an die eigene Profiladresse von Warframe in der letzten Zeile, wenn du eine
eingetragen hast. Die Anfrage an GitHub enthält keine Daten über dich; schalte
die tägliche Prüfung mit dem Kästchen unter **Programm-Updates** aus, dann fragt
das Programm GitHub nur, wenn du den Knopf drückst. `docs/DATA-SOURCES.md`
beschreibt jede Quelle und ihre Bedingungen.

## Programm entfernen

In einem Terminal im Programmordner:

```
./install.sh --uninstall
```

Das entfernt den Menüeintrag und die Befehle `wf` und `wf-gui`. Es sagt, was es
liegen lässt: die Ordner mit deinen Einstellungen und Daten, die Pakete und
deinen Platz in der Gruppe `input`, mit einem Befehl für Pakete und Gruppe,
falls du die auch los sein willst. All das ist freiwillig. Lass die Pakete, wenn
du unsicher bist; andere Programme brauchen sie vielleicht. Verschiebe dann den
Programmordner in den Papierkorb. Um auch deine Einträge zu entfernen,
verschiebe diese drei Ordner in den Papierkorb: `~/.config/warframe-tracker`,
`~/.local/share/warframe-tracker` und `~/.cache/warframe-tracker`. Sie sind
versteckt; **Wo deine Daten liegen** sagt, wie du sie siehst. Der Riven-Verlauf
darin lässt sich nicht erneut herunterladen. Hast du **Belohnungsbilder**
eingeschaltet, bleibt auch deren Ordner (standardmäßig
`~/Pictures/warframe-rewards`, nicht versteckt); verschiebe ihn in den
Papierkorb, wenn du sie loswerden willst.

## Lizenz und Hinweise

GNU General Public License, Version 3 oder jede spätere Version
(GPL-3.0-or-later), siehe [LICENSE](../LICENSE).

Den Code, die Tests und diese Anleitung hat Claude (Anthropic) geschrieben, nach
den Anforderungen, Fehlerberichten und Entscheidungen des Autors.

Die Referenzdaten stammen aus den öffentlichen Exportdateien und Drop-Tabellen
von Digital Extremes und von warframe.market.
[docs/DATA-SOURCES.md](DATA-SOURCES.md) dokumentiert jede Quelle mit ihren
Bedingungen. Einzelheiten zu Installation und Einrichtung stehen in
[docs/SETUP.md](SETUP.md).

Nicht mit Digital Extremes verbunden. Die Bilder in dieser Anleitung zeigen
Spielinhalte von Digital Extremes, verwendet unter der Warframe Content Policy
(<https://www.warframe.com/contentpolicy>): nicht kommerziell und ohne Logos.
Warframe und alle zugehörigen Inhalte sind Marken von Digital Extremes Ltd.
Dieses Programm liest die öffentlichen Exportdateien, die eigene Logdatei des
Spiels und den Bildschirm, dazu den Hotkey und, solange das Belohnungs-Overlay
steht, Linksklicks im Spielfenster. Es liest nie den Arbeitsspeicher des Spiels
und sendet ihm nie eine Eingabe.
