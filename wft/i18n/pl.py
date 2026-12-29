"""The Polish texts of the interface (`wft.i18n`): the English text is the key.

The words for the game's things are the Polish game's own (relikt, schemat,
Szczelina Pustki, Mistrzostwo, Warsztat, platyna, dukaty); Prime, Forma and
Riven stay. The reader is addressed in the 2nd person, in forms that fit any
gender. Names of items, relics and missions never stand here. The names of the
game's inventory tabs are not in its text tables and stay English. A key with a
second meaning is `(context, english)`; a plural is `(one, other)` and has 3
Polish forms (1; 2 to 4; the rest).
"""

TEXTS: dict = {
    # -- the window ---------------------------------------------------------
    "Playing": "Gra",
    "Rewards": "Nagrody",
    "Fissures": "Szczeliny",
    "Plan": "Plan",
    "Overlays": "Nakładki",
    "Collection": "Kolekcja",
    "Ducats": "Dukaty",
    "Rivens": "Riveny",
    "Import": "Import",
    "Trading": "Handel",
    "I want": "Szukam",
    "I offer": "Oferuję",
    "Setup": "Konfiguracja",
    "Settings": "Ustawienia",
    "{page} — under construction": "{page} — w budowie",
    "relic & inventory helper": "pomocnik od reliktów i ekwipunku",
    '<b>Version {new} is available</b> (you have {current}). <a href="{page}">Release page</a> - how to install it: <b>{chapter}</b> in the guide ({guide}).':
        '<b>Dostępna jest wersja {new}</b> (masz {current}). <a href="{page}">Strona wydania</a> - jak ją zainstalować: <b>{chapter}</b> w poradniku ({guide}).',
    "This is the portable download: take the file with <b>portable</b> in its name.":
        "To jest wersja przenośna: pobierz plik z <b>portable</b> w nazwie.",
    "{count} part(s)": "części: {count}",
    "{count} built": "zbudowane: {count}",
    "{count} relic(s)": "relikty: {count}",
    "{mastered} of {total} mastered": "opanowane: {mastered} z {total}",
    "inventory import from today": "ekwipunek zaimportowany dziś",
    "inventory never imported": "ekwipunku nigdy nie importowano",
    "mastery import from today": "Mistrzostwo zaimportowane dziś",
    "mastery import not recorded yet": "Mistrzostwa jeszcze nie importowano",
    "vault status from today": "status Skarbca z dzisiaj",
    "vault status never fetched": "statusu Skarbca nigdy nie pobrano",

    # -- the reward screen --------------------------------------------------
    "TAKE {position} — {name}": "WEŹ {position} — {name}",
    "NOTHING WORTH TAKING": "NIC NIE WARTO BRAĆ",
    "TAKE THIS": "WEŹ TO",
    "initial selection": "pierwsza propozycja",
    "new pick: platinum price": "nowy wybór: cena w Platynie",
    "Could not read the reward screen": "Nie udało się odczytać ekranu nagród",
    "Open Warframe Tracker to see what happened.":
        "Otwórz Warframe Tracker, aby zobaczyć, co się stało.",
    "I took this   ({position})": "Biorę to   ({position})",
    "already mastered": "już opanowane",
    "not mastered yet": "jeszcze nieopanowane",
    "{ducats} ducats": "Dukaty: {ducats}",
    "{owned}/{total} pieces": "części: {owned}/{total}",
    "needs {part}": "brakuje: {part}",
    "needs {count} other pieces": "brakuje innych części: {count}",
    "your relics give ~{chance:.0%}": "Twoje relikty dają ~{chance:.0%}",
    "FORMA": "FORMA",
    "NOT RECOGNISED": "NIE ROZPOZNANO",
    "MISSING": "BRAKUJE",
    "COMPLETES SET": "DOPEŁNIA ZESTAW",
    "{owned}/{total} parts": "części: {owned}/{total}",
    "NO OTHER SOURCE": "BRAK INNEGO ŹRÓDŁA",
    "SCARCE": "RZADKOŚĆ",
    "BUILT": "ZBUDOWANE",
    "OWNED": "POSIADANE",
    "OWNED ×{count}": "POSIADANE ×{count}",
    "platinum: {price}": "Platyna: {price}",
    "{line}  ·  often sold": "{line}  ·  częsta sprzedaż",
    "{line}  ·  rarely sold": "{line}  ·  rzadka sprzedaż",
    "waiting": "czekam",
    "no seller": "brak sprzedawcy",
    "not tradable": "nie na handel",
    "market unreachable": "rynek niedostępny",
    "lookups paused": "zapytania wstrzymane",
    "just now": "przed chwilą",
    "{minutes} min ago": "{minutes} min temu",
    "{hours} h ago": "{hours} godz. temu",

    # -- the reasons of a recommendation -----------------------------------
    "Forma": "Forma",
    "not recognised": "nie rozpoznano",
    "missing": "brakuje",
    "owned {count}/{wanted}": "posiadane {count}/{wanted}",
    "{item} wants {count}": "{item} wymaga: {count}",
    "needed for {item}": "potrzebne do: {item}",
    "completes the set ({total} parts)": "dopełnia zestaw (części: {total})",
    "no relic drops it and you hold none":
        "żaden relikt tego nie daje, a nie masz ani sztuki",
    "scarce — your relics give ~{chance:.0%}":
        "trudno dostępne — Twoje relikty dają ~{chance:.0%}",
    "scarce — {count} relic still drops it":
        "trudno dostępne — relikty, które to jeszcze dają: {count}",
    "vault status unknown": "status Skarbca nieznany",
    "owned": "posiadane",
    "owned x{count}": "posiadane x{count}",
    "{item} already built": "{item}: już zbudowane",
    "{reason}, {ducats} ducats": "{reason}, Dukaty: {ducats}",
    "nothing recognised": "nic nie rozpoznano",
    "nothing worth taking": "nic nie warto brać",
    "{name} — {reason}": "{name} — {reason}",
    "{headline}   (or {name} for {ducats} ducats)":
        "{headline}   (albo {name} za Dukaty: {ducats})",

    # -- why a part is on offer (Ducats) -------------------------------------
    "spare copy": "zbędna kopia",
    "set built": "zestaw zbudowany",
    "whole set": "cały zestaw",
    "mastered": "opanowane",

    # -- the Setup page ------------------------------------------------------
    "What the tool needs before it can read a reward screen. The first three steps are required; the others only help.":
        "Czego program potrzebuje, zanim odczyta ekran nagród. Pierwsze 3 kroki są wymagane, pozostałe tylko pomagają.",
    "Open the guide": "Otwórz poradnik",
    "{pdf} is only in the release archive; this opens its source, {source}.":
        "{pdf} jest tylko w archiwum wydania; to otwiera jego źródło, {source}.",
    "There is no guide in this folder. {pdf} comes with the release archive.":
        "W tym folderze nie ma poradnika. {pdf} jest dołączony do archiwum wydania.",
    "GUIDE.pdf": "GUIDE.pdf",
    "docs/GUIDE.md": "docs/GUIDE.md",
    "How to update": "How to update",
    "The desktop did not open {name}. Open the file yourself: {path}":
        "Pulpit nie otworzył pliku {name}. Otwórz go ręcznie: {path}",
    "Game data": "Dane gry",
    "Keyboard access": "Dostęp do klawiatury",
    "Hotkey": "Klawisz skrótu",
    "Game log (EE.log)": "Log gry (EE.log)",
    "Game window": "Okno gry",
    "First reward screen": "Pierwszy ekran nagród",
    "Your inventory": "Twój ekwipunek",
    "Program parts": "Składniki programu",
    "Done": "Gotowe",
    "To do": "Do zrobienia",
    "Note": "Uwaga",
    "Check": "Sprawdź",
    "Done.": "Gotowe.",
    "Failed: {message}": "Niepowodzenie: {message}",
    "{done} of {total} required steps done. Next: {step}.":
        "Wykonane wymagane kroki: {done} z {total}. Następny: {step}.",
    "All required steps are done. Start a relic mission in Warframe and press {key} on the reward screen; the result appears on the Rewards page.":
        "Wszystkie wymagane kroki wykonane. Rozpocznij w Warframe misję z reliktem i naciśnij {key} na ekranie nagród; wynik pojawi się na stronie Nagrody.",
    "today": "dzisiaj",
    "Game data is loaded (last updated {stamp}, {age}).":
        "Dane gry są wczytane (ostatnia aktualizacja {stamp}, {age}).",
    "That is older than {days} days; the button fetches what is new.":
        "To więcej niż {days} dni temu; przycisk pobiera nowości.",
    "Download game data": "Pobierz dane gry",
    "Update game data": "Zaktualizuj dane gry",
    "The tool needs the names of Warframe's items and relics to recognise what the reward screen shows. The button downloads them from Digital Extremes, the game's maker. It needs an internet connection.":
        "Program potrzebuje nazw przedmiotów i reliktów z Warframe, aby rozpoznawać to, co pokazuje ekran nagród. Przycisk pobiera je od Digital Extremes, twórcy gry. Potrzebne jest połączenie z internetem.",
    "The last attempt failed: {error}. Check the connection and press the button again.":
        "Ostatnia próba się nie powiodła: {error}. Sprawdź połączenie i naciśnij przycisk jeszcze raz.",
    "The bundled parts load, and the system has what they borrow from it.":
        "Dołączone składniki się ładują, a system ma to, czego od niego potrzebują.",
    "The tool can read the keyboard, so it hears your hotkey while Warframe is in front.":
        "Program może czytać klawiaturę, więc słyszy Twój klawisz skrótu, gdy Warframe jest na wierzchu.",
    'You are in the "input" group, but this login session started before that. Log out of the desktop and log in again, once. Nothing else is needed.':
        "Należysz do grupy „input”, ale ta sesja zaczęła się wcześniej. Wyloguj się z pulpitu i zaloguj ponownie, 1 raz. Nic więcej nie trzeba.",
    'Linux only lets a program read raw key presses if your user is in the "input" group. The tool needs that to hear the hotkey while Warframe has the focus. That is a wide permission: every program you run can then read all keystrokes. Run this command once in a terminal, then log out of the desktop and log in again:':
        "Linux pozwala programowi czytać surowe naciśnięcia klawiszy tylko wtedy, gdy Twój użytkownik należy do grupy „input”. Program potrzebuje tego, aby słyszeć klawisz skrótu, gdy Warframe ma fokus. To szerokie uprawnienie: każdy uruchomiony przez Ciebie program może wtedy czytać wszystkie naciśnięcia. Uruchom to polecenie 1 raz w terminalu, potem wyloguj się z pulpitu i zaloguj ponownie:",
    "The bundled Python package evdev does not load, so the tool cannot read keys. Unpack the archive again and run ./install.sh from it.":
        "Dołączony pakiet Pythona evdev się nie ładuje, więc program nie może czytać klawiszy. Rozpakuj archiwum jeszcze raz i uruchom z niego ./install.sh.",
    "The Python package python-evdev is not installed, so the tool cannot read keys. ./install.sh installs it; so does the package manager (package name: python-evdev).":
        "Pakiet Pythona python-evdev nie jest zainstalowany, więc program nie może czytać klawiszy. Instaluje go ./install.sh, a także menedżer pakietów (nazwa pakietu: python-evdev).",
    "Copy": "Kopiuj",
    "The hotkey is {key}. Press it on the reward screen while Warframe is in front. You can choose another key at any time.":
        "Klawisz skrótu to {key}. Naciśnij go na ekranie nagród, gdy Warframe jest na wierzchu. Inny klawisz możesz wybrać w każdej chwili.",
    "Choose the key you will press on Warframe's reward screen, for example F8 or Pause. Pick one the game does not use. Press the button, then the key.":
        "Wybierz klawisz, który będziesz naciskać na ekranie nagród w Warframe, na przykład F8 albo Pause. Wybierz taki, którego gra nie używa. Naciśnij przycisk, a potem klawisz.",
    '"{key}" is not a key name the tool knows. Press the button and then the key, instead of typing it.':
        "„{key}” to nie jest nazwa klawisza znana programowi. Zamiast ją wpisywać, naciśnij przycisk, a potem klawisz.",
    "{key} is set, but it cannot be checked without python-evdev (see Keyboard access).":
        "Ustawiony klawisz: {key}, ale bez python-evdev nie da się go sprawdzić (zobacz Dostęp do klawiatury).",
    "Found, last written {when}. With it the tool knows which relics your squad opened.":
        "Znaleziony, ostatni zapis: {when}. Dzięki niemu program wie, które relikty otworzyła Twoja drużyna.",
    "The game log is not where the settings say, but the tool found it in your Steam libraries. Use it, and the tool knows which relics your squad opened.":
        "Logu gry nie ma tam, gdzie wskazują ustawienia, ale program znalazł go w Twoich bibliotekach Steam. Użyj go, a program będzie wiedział, które relikty otworzyła Twoja drużyna.",
    "Found elsewhere": "Znaleziony gdzie indziej",
    "The tool did not find the game log at the path in the settings (below). Warframe writes it when it runs, so start the game once. If the game is not installed through Steam, or sits in an unusual place, choose the file yourself. Without it the tool still works, but it is less sure about the names.":
        "Program nie znalazł logu gry pod ścieżką z ustawień (poniżej). Warframe zapisuje go podczas działania, więc uruchom grę 1 raz. Jeśli gra nie jest zainstalowana przez Steam albo leży w nietypowym miejscu, wybierz plik ręcznie. Bez niego program też działa, ale mniej pewnie rozpoznaje nazwy.",
    "Not found": "Nie znaleziono",
    "Use this file": "Użyj tego pliku",
    "Could not save: {error}": "Nie udało się zapisać: {error}",
    "Choose Warframe's EE.log": "Wybierz EE.log z Warframe",
    "Log files (*.log);;All files (*)": "Pliki logów (*.log);;Wszystkie pliki (*)",
    "Warframe is running and the tool finds its window ({width}x{height}).":
        "Warframe działa, a program widzi jego okno ({width}x{height}).",
    "Start Warframe to check that the tool finds its window. This is only a check, nothing is needed here.":
        "Uruchom Warframe, aby sprawdzić, czy program znajdzie jego okno. To tylko kontrola, nic nie trzeba tu robić.",
    "Not running": "Nie działa",
    "No display": "Brak ekranu",
    "The game window could not be looked for: {detail}":
        "Nie udało się szukać okna gry: {detail}",
    "press {key}": "naciśnij {key}",
    "press your hotkey": "naciśnij swój klawisz skrótu",
    "Do a relic run and {press} on the reward screen. The tool reads it and shows here how many names it recognised. Nothing needs setting up for this: calibrate only if the names come out wrong, the default regions fit a 16:9 window.":
        "Zagraj misję z reliktem i {press} na ekranie nagród. Program go odczyta i pokaże tutaj, ile nazw rozpoznał. Nic nie trzeba do tego ustawiać: kalibruj tylko wtedy, gdy nazwy wychodzą błędnie; domyślne obszary pasują do okna 16:9.",
    "Waiting": "Czekam",
    "{recognised} of {total} names recognised ({age}). There is nothing to calibrate unless names you can read on the reward screen come out wrong.":
        "Rozpoznane nazwy: {recognised} z {total} ({age}). Nie ma czego kalibrować, dopóki nazwy czytelne na ekranie nagród nie wychodzą błędnie.",
    "The last reward screen could not be read":
        "Nie udało się odczytać ostatniego ekranu nagród",
    "0 of {total} names recognised on the last reward screen":
        "Na ostatnim ekranie nagród rozpoznano 0 z {total} nazw",
    "{what} ({age}). If it was a reward screen and you can read the names on it, the tool is probably looking in the wrong place; calibrating on this very screen takes one dragged box. If it was not a reward screen, press the hotkey on one instead.":
        "{what} ({age}). Jeśli był to ekran nagród i da się na nim przeczytać nazwy, program pewnie patrzy w złe miejsce; kalibracja na tym właśnie obrazie to przeciągnięcie 1 ramki. Jeśli to nie był ekran nagród, naciśnij klawisz skrótu na właściwym.",
    "Calibrate with this screen": "Kalibruj na tym obrazie",
    "Import your inventory. Without it the tool does not know what you already have, so it cannot say which reward you still need. The Import page reads a recording or screenshots of your inventory: Choose recording... or Choose folder...":
        "Zaimportuj swój ekwipunek. Bez tego program nie wie, co już masz, więc nie powie, której nagrody jeszcze Ci brakuje. Strona Import czyta nagranie albo zrzuty ekranu Twojego ekwipunku: Wybierz nagranie... albo Wybierz folder...",
    "Not yet": "Jeszcze nie",
    "Import your inventory": "Zaimportuj ekwipunek",
    "{detail}. A new import replaces these numbers.":
        "{detail}. Nowy import zastępuje te liczby.",
    "Import again": "Importuj ponownie",

    # -- what readiness and its helpers find (Setup, `wf doctor` in English) --
    "not found ({hint})": "nie znaleziono ({hint})",
    "could not run tesseract --list-langs": "nie udało się uruchomić tesseract --list-langs",
    "language data present": "dane językowe obecne",
    "missing ({hint})": "brak ({hint})",
    "not found ({hint}): no desktop notification":
        "nie znaleziono ({hint}): brak powiadomień na pulpicie",
    "not found: the game window cannot be captured":
        "nie znaleziono: nie można przechwycić okna gry",
    "does not load: {error}": "nie ładuje się: {error}",
    "the window may not open on a Wayland desktop":
        "okno może się nie otworzyć na pulpicie Wayland",
    "the overlays will not work": "nakładki nie będą działać",
    "{file} is not there: {effect}": "brak pliku {file}: {effect}",
    "its system libraries cannot be checked (no ldd)":
        "nie można sprawdzić jego bibliotek systemowych (brak ldd)",
    "system libraries missing: {libraries} - {effect}":
        "brakuje bibliotek systemowych: {libraries} - {effect}",
    "system libraries present": "biblioteki systemowe obecne",
    "all parts present": "wszystkie składniki obecne",
    "{name}: {text}": "{name}: {text}",
    "part of this download: unpack the archive again":
        "część tej paczki: rozpakuj archiwum ponownie",
    "package {package}": "pakiet {package}",
    "'{package}' of your system, not part of this download":
        "'{package}' z Twojego systemu, nie jest częścią tej paczki",
    "download the game data": "pobierz dane gry",
    "not built yet - Setup -> Download game data":
        "jeszcze nie zbudowano - Konfiguracja -> Pobierz dane gry",
    "built, but no update time recorded": "zbudowane, ale bez czasu aktualizacji",
    "{detail}, older than the {days}-day reminder":
        "{detail}, starsze niż próg przypomnienia (dni: {days})",
    "python-evdev missing": "brak python-evdev",
    "install python-evdev": "zainstaluj python-evdev",
    "{count} readable input device(s)": "dostępne urządzenia wejściowe: {count}",
    "member of 'input', but not active yet - log out and back in":
        "należysz do 'input', ale jeszcze nieaktywnie - wyloguj się i zaloguj",
    "log out and back in so keyboard access starts":
        "wyloguj się i zaloguj, aby zaczął działać dostęp do klawiatury",
    "not a member of 'input'; the hotkey cannot read input devices":
        "brak członkostwa w 'input'; klawisz skrótu nie może czytać urządzeń wejściowych",
    "give yourself keyboard access": "nadaj sobie dostęp do klawiatury",
    "no readable key device": "brak czytelnej klawiatury",
    "no keyboard device could be read": "nie udało się odczytać żadnej klawiatury",
    "none configured": "nie ustawiono",
    "choose a hotkey": "wybierz klawisz skrótu",
    "{key} (not validated, python-evdev missing)":
        "{key} (niesprawdzony, brak python-evdev)",
    "choose the hotkey again": "wybierz klawisz skrótu ponownie",
    "not found at {path}": "nie znaleziono: {path}",
    "no DISPLAY, cannot look": "brak DISPLAY, nie można szukać",
    "not found - game not running?": "nie znaleziono - gra nie działa?",
    "nothing imported yet": "jeszcze nic nie zaimportowano",
    "import your inventory": "zaimportuj swój ekwipunek",
    "date unknown": "data nieznana",
    'KDE holds notifications back while a fullscreen window has focus, so the recommendation does not appear while the game is in front. To change that: System Settings > Notifications, Do Not Disturb mode, Enable automatically: untick "While a fullscreen application is focused".':
        "KDE wstrzymuje powiadomienia, gdy okno pełnoekranowe ma fokus, więc rekomendacja nie pojawia się, gdy gra jest na wierzchu. Aby to zmienić: Ustawienia systemowe > Powiadomienia, Tryb nie przeszkadzać, Włącz samoczynnie: odznacz „Po przełączeniu na aplikację zajmującą cały ekran”.",
    "English": "Angielski",
    "German": "Niemiecki",
    "French": "Francuski",
    "Spanish": "Hiszpański",
    "Italian": "Włoski",
    "Portuguese": "Portugalski",
    "Polish": "Polski",
    "Turkish": "Turecki",
    "The {language} names of the game are not downloaded yet; update the game data":
        "Nazwy z gry (język: {language}) nie są jeszcze pobrane; zaktualizuj dane gry",
    "Tesseract's {language} data is missing ({hint})":
        "Brak danych Tesseract dla języka: {language} ({hint})",

    # -- shared building blocks ----------------------------------------------
    "All": "Wszystko",
    "click to show": "kliknij, aby pokazać",

    # -- the Rewards page ----------------------------------------------------
    "Open Setup": "Otwórz Konfigurację",
    "Best on your shelf": "Najlepsze w Twoich zapasach",
    "Closest to finishing": "Najbliżej ukończenia",
    'Which did you take?  ·  press "I took this" on its card':
        "Co bierzesz?  ·  naciśnij „Biorę to” na karcie",
    "or type what you took": "albo wpisz, co bierzesz",
    "Which relic was yours?": "Który relikt był Twój?",
    "Which {relic} did you refine?": "{relic}: który przeszedł rafinację?",
    "Which {relic} was yours?": "{relic}: który był Twój?",
    '<a href="folder">Picture kept: {name}</a>':
        '<a href="folder">Zachowany obraz: {name}</a>',
    "Not ready  ·  {todo}": "Jeszcze niegotowe  ·  {todo}",
    "Ready  ·  press {key} on the reward screen":
        "Gotowe  ·  naciśnij {key} na ekranie nagród",
    "No relic recorded here can drop a piece you still need. Import your relics, or this page will only ever be useful after the run rather than before it.":
        "Żaden z zapisanych tu reliktów nie daje części, której jeszcze potrzebujesz. Zaimportuj relikty, inaczej ta strona przyda się dopiero po misji, a nie przed nią.",
    "vaulted": "w Skarbcu",
    "<span style='color:{good}'>{percent}</span> chance of a part you need · <span style='color:{dim}'>{wants}</span>":
        "<span style='color:{good}'>{percent}</span> szansy na potrzebną część · <span style='color:{dim}'>{wants}</span>",
    "Nothing is close to finished. Import your inventory and this fills itself in.":
        "Nic nie jest bliskie ukończenia. Zaimportuj ekwipunek, a ta lista wypełni się sama.",
    "no {name} is recorded as held": "nie masz zapisanego reliktu: {name}",
    "none of the relics in play is recorded as held":
        "żaden z reliktów w grze nie jest zapisany jako posiadany",
    "{feedback}  ·  no relic taken off the shelf — {reason}":
        "{feedback}  ·  nie zdjęto reliktu z zapasów — {reason}",
    "{feedback}  ·  run as {relic}": "{feedback}  ·  użyty jako {relic}",
    "{feedback}  ·  no click seen, taken as your own card": "{feedback}  ·  nie widziano kliknięcia, przyjęto Twoją własną kartę",
    "RESCAN — {hotkey}": "PONÓW SKAN — {hotkey}",
    "RESCAN": "PONÓW SKAN",
    "The last one was never recorded — nothing was added for it. ({name} was the pick.)":
        "Ostatniej nagrody nie zapisano — nic za nią nie dodano. (Propozycja: {name}.)",
    "None of them read. If this keeps happening the capture is looking in the wrong place — Settings → Capture → Calibrate reward regions.":
        "Żadnej nie udało się odczytać. Jeśli to się powtarza, przechwytywanie patrzy w złe miejsce — Ustawienia → Przechwytywanie → Kalibruj obszary nagród.",
    "{advice}  Saw: {seen}": "{advice}  Odczytano: {seen}",
    "Nothing on this screen was recognised. If you can read the names on it yourself, the regions are probably not where your screen has them: calibrating on this very screen takes one dragged box. If it was not a reward screen, ignore this.":
        "Na tym ekranie nic nie rozpoznano. Jeśli nazwy da się na nim przeczytać, obszary pewnie nie leżą tam, gdzie pokazuje je Twój ekran: kalibracja na tym właśnie obrazie to przeciągnięcie 1 ramki. Jeśli to nie był ekran nagród, zignoruj to.",
    "This screen could not be read. If it was a reward screen, calibrating on this very screen takes one dragged box; if not, ignore this.":
        "Nie udało się odczytać tego ekranu. Jeśli był to ekran nagród, kalibracja na tym właśnie obrazie to przeciągnięcie 1 ramki; jeśli nie, zignoruj to.",
    "Not recognised — type the name instead.":
        "Nie rozpoznano — wpisz nazwę.",
    "Recorded: {name} (+1)": "Zapisano: {name} (+1)",
    "Recorded: {name}": "Zapisano: {name}",
    "Clicking another card moves this rather than adding to it.":
        "Kliknięcie innej karty przenosi wybór, zamiast go dodawać.",
    "No part called {typed} — closest is {closest}":
        "Brak części o nazwie {typed} — najbliższa: {closest}",
    "No part called {typed}": "Brak części o nazwie {typed}",

    # -- the capture and hotkey checks (Settings) ----------------------------
    "Relic": "Relikt",
    "Relics in play": "Relikty w grze",
    "The Rewards page fills when the hotkey reads a reward screen. This shows what it is doing and lets you test it without waiting for a reward screen.":
        "Strona Nagrody wypełnia się, gdy klawisz skrótu odczyta ekran nagród. Tutaj widać, co się dzieje, i można to przetestować bez czekania na ekran nagród.",
    "The panel could not be created — check the log printed at startup. Nothing on this page will work until that is fixed.":
        "Nie udało się utworzyć panelu — sprawdź log wypisany przy starcie. Dopóki to nie jest naprawione, nic na tej stronie nie zadziała.",
    "(not configured)": "(nie ustawiono)",
    "(not set)": "(brak)",
    "checking…": "sprawdzanie…",
    "Trigger test capture": "Próbne przechwycenie",
    "Log": "Log",
    "found, {width}x{height}": "znaleziono, {width}x{height}",
    "the log names relics this database does not know — run an update":
        "log wymienia relikty, których ta baza nie zna — zaktualizuj dane gry",
    "none in the log yet — matching falls back to every prime part, which still works but is less certain":
        "w logu jeszcze żadnych — porównywanie ze wszystkimi częściami Prime, co też działa, ale mniej pewnie",
    "log unreadable: {error}": "nie można odczytać logu: {error}",
    "{detail} — Setup tests that the key arrives. If it does nothing in the game, the button below bypasses it.":
        "{detail} — Konfiguracja sprawdza, czy klawisz dociera. Jeśli w grze nic się nie dzieje, przycisk poniżej go omija.",
    "{detail} — choose it on the Setup page":
        "{detail} — wybierz go na stronie Konfiguracja",

    # -- one relic -----------------------------------------------------------
    "Common": "Pospolity",
    "Uncommon": "Niepospolity",
    "Rare": "Rzadki",
    "not tracked": "nie śledzone",
    "NEED  {held} of {need}": "BRAKUJE  {held} z {need}",
    "built": "zbudowane",
    "have {held} of {need}": "masz {held} z {need}",
    "have {held}": "masz {held}",
    "vaulted — no more of these will drop": "w Skarbcu — nie będzie już wypadać",
    "available — still drops": "dostępny — nadal wypada",
    "{count} held": "posiadane: {count}",
    "none held": "brak w zapasach",
    "odds shown for {refinement}": "szanse dla: {refinement}",
    "On the shelf: {spread}": "W zapasach: {spread}",
    "Reward": "Nagroda",
    "Belongs to": "Należy do",
    "Rarity": "Rzadkość",
    "Chance": "Szansa",
    "You": "Ty",
    "(unresolved)": "(nieustalone)",

    # -- choosing the key ----------------------------------------------------
    "Test the key": "Przetestuj klawisz",
    "Cancelled.": "Anulowano.",
    "Cancel": "Anuluj",
    "Stop testing": "Zakończ test",
    "Press the key you want to use, now. {key} cancels.":
        "Naciśnij teraz klawisz, którego chcesz używać. {key} anuluje.",
    "Choose a key first.": "Najpierw wybierz klawisz.",
    "Press {key} now to check that it arrives.":
        "Naciśnij teraz {key}, aby sprawdzić, czy dociera.",
    "Received {name}. This key arrives.": "Odebrano {name}. Ten klawisz dociera.",
    "That was {name}; the hotkey is {key}. Press {key}.":
        "To był {name}; klawisz skrótu to {key}. Naciśnij {key}.",
    "Could not save the key: {error}": "Nie udało się zapisać klawisza: {error}",
    "{name} is saved. Press it now to check that it arrives.":
        "Zapisano: {name}. Naciśnij go teraz, aby sprawdzić, czy dociera.",
    '{problem} Setup, "Keyboard access", says what to do.':
        "{problem} Co zrobić, opisuje Konfiguracja w punkcie „Dostęp do klawiatury”.",
    "No key was pressed. Try again.":
        "Nie naciśnięto żadnego klawisza. Spróbuj jeszcze raz.",
    'No key was pressed. Press "Test the key" to try again.':
        "Nie naciśnięto żadnego klawisza. Naciśnij „Przetestuj klawisz”, aby spróbować ponownie.",
    "python-evdev is not installed, so keys cannot be read":
        "python-evdev nie jest zainstalowany, więc nie można czytać klawiszy",
    "cannot list input devices ({error})":
        "nie można wyświetlić urządzeń wejściowych ({error})",
    "no readable input device — is this account in the 'input' group?":
        "brak czytelnego urządzenia wejściowego — czy to konto jest w grupie 'input'?",
    "Game window not found (class {name}).":
        "Nie znaleziono okna gry (klasa {name}).",

    # -- the overlay ---------------------------------------------------------
    "The overlay could not open its socket: {error}":
        "Nakładka nie mogła otworzyć swojego gniazda: {error}",
    "The overlay reported: {message}": "Nakładka zgłosiła: {message}",
    "The overlay helper could not be started ({program}): {error}":
        "Nie udało się uruchomić procesu nakładki ({program}): {error}",
    "The overlay helper did not answer within {seconds} seconds.":
        "Proces nakładki nie odpowiedział w ciągu {seconds} s.",
    "The overlay helper stopped: {reason}": "Proces nakładki się zatrzymał: {reason}",
    "The overlay helper stopped (exit code {code}).":
        "Proces nakładki się zatrzymał (kod wyjścia {code}).",
    "The overlay helper ended before it connected.":
        "Proces nakładki zakończył się, zanim się połączył.",
    "The overlay helper did not confirm in time.":
        "Proces nakładki nie potwierdził na czas.",

    # -- calibrating ---------------------------------------------------------
    "Click the picture, then fit with the keyboard: arrow keys move by 1 pixel (with Ctrl by 10), Shift + arrows change the size, Alt + Left/Right change the gap between the cards, Tab switches between the red card and the green name band (Ctrl + Tab leaves the picture). The three small windows below the picture show the card's corner, the gap and the band's corner at 4x.":
        "Kliknij obraz, a potem dopasuj klawiaturą: strzałki przesuwają o 1 piksel (z Ctrl o 10), Shift + strzałki zmieniają rozmiar, Alt + Lewo/Prawo zmieniają odstęp między kartami, Tab przełącza między czerwoną kartą a zielonym paskiem nazwy (Ctrl + Tab opuszcza obraz). 3 małe okienka pod obrazem pokazują róg karty, odstęp i róg paska w powiększeniu 4x.",
    "Calibrate the reward regions": "Kalibruj obszary nagród",
    "Use the measured values": "Użyj zmierzonych wartości",
    "Remove your own reward-row values from config.toml, so the values measured for the program apply again.":
        "Usuwa z config.toml Twoje własne wartości rzędu nagród, aby znów obowiązywały wartości zmierzone dla programu.",
    "Adjusting:": "Przesuwasz:",
    "the red card": "czerwoną kartę",
    "the green name band": "zielony pasek nazwy",
    "Gap between cards:": "Odstęp między kartami:",
    "Cards on this screen:": "Karty na tym ekranie:",
    "Capture the game window": "Przechwyć okno gry",
    "Load a screenshot...": "Wczytaj zrzut ekranu...",
    "Start from the current regions": "Od obecnych obszarów",
    "Put the red card, the gap and the green band where the regions in effect now lie, to fit them from there.":
        "Ustawia czerwoną kartę, odstęp i zielony pasek tam, gdzie leżą obecnie używane obszary, aby dopasować je od tego miejsca.",
    "Read the names": "Odczytaj nazwy",
    "Crop the name regions out of this picture and read them, so the regions can be checked here rather than mid-mission.":
        "Wycina z tego obrazu obszary nazw i je odczytuje, żeby sprawdzić obszary tutaj, a nie w środku misji.",
    "Mark again": "Zaznacz od nowa",
    "Save": "Zapisz",
    "Close": "Zamknij",
    "No picture yet.": "Nie ma jeszcze obrazu.",
    'A picture comes from a relic run: do one, press {key} on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "Obraz pochodzi z misji z reliktem: zagraj taką, naciśnij {key} na ekranie nagród i wróć tutaj. To okno zaproponuje wtedy ten ekran jako „Ostatni ekran nagród”.",
    'A picture comes from a relic run: do one, press your hotkey (see Setup) on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "Obraz pochodzi z misji z reliktem: zagraj taką, naciśnij swój klawisz skrótu (zobacz Konfigurację) na ekranie nagród i wróć tutaj. To okno zaproponuje wtedy ten ekran jako „Ostatni ekran nagród”.",
    'Or, with Warframe open on a reward screen, "Capture the game window"; or "Load a screenshot..." of the game window alone.':
        "Albo, gdy w Warframe otwarty jest ekran nagród, „Przechwyć okno gry”; albo „Wczytaj zrzut ekranu...” samego okna gry.",
    "Calibrating is only needed when the names come out wrong. The default regions are measured for a 16:9 window.":
        "Kalibracja jest potrzebna tylko wtedy, gdy nazwy wychodzą błędnie. Domyślne obszary zmierzono dla okna 16:9.",
    "Use the last reward screen ({age})": "Ostatni ekran nagród ({age})",
    "it could not be read at all": "w ogóle nie dało się go odczytać",
    "{recognised} of {total} names were recognised":
        "rozpoznane nazwy: {recognised} z {total}",
    "The last reward screen the hotkey read ({age}; {how}). It is the whole game window, kept in memory only.":
        "Ostatni ekran nagród odczytany klawiszem skrótu ({age}; {how}). To całe okno gry, trzymane tylko w pamięci.",
    "Game not found": "Nie znaleziono gry",
    "No window of class {name} is open.\n\nOpen Warframe on a reward screen, or load a screenshot instead.":
        "Nie ma otwartego okna klasy {name}.\n\nOtwórz Warframe na ekranie nagród albo wczytaj zrzut ekranu.",
    "Capture failed": "Przechwytywanie nieudane",
    "The game window, captured just now.": "Okno gry, przechwycone przed chwilą.",
    "A screenshot of a reward screen": "Zrzut ekranu z ekranem nagród",
    "Images (*.png *.jpg *.jpeg *.bmp);;All files (*)":
        "Obrazy (*.png *.jpg *.jpeg *.bmp);;Wszystkie pliki (*)",
    "Image too large": "Za duży obraz",
    "Not an image": "To nie obraz",
    "Could not read {path}.": "Nie udało się odczytać pliku {path}.",
    "Loaded from {path}.": "Wczytano z {path}.",
    "The game window is {window} and this picture is {picture}.":
        "Okno gry ma {window}, a ten obraz {picture}.",
    "This picture is {picture}, which is not the shape of a game window (the game is not running, so it cannot be compared with it).":
        "Ten obraz ma {picture}, co nie jest kształtem okna gry (gra nie działa, więc nie ma z czym porównać).",
    "{problem} The regions are measured as fractions of the game window, so the picture must show the game and nothing else — not the whole desktop, not a second monitor, not a window frame. Take the screenshot of the game window alone, or use the last reward screen instead.":
        "{problem} Obszary są mierzone jako ułamki okna gry, więc obraz musi pokazywać tylko grę — nie cały pulpit, nie drugi monitor, nie ramkę okna. Zrób zrzut samego okna gry albo użyj ostatniego ekranu nagród.",
    "Mark the leftmost reward card": "Zaznacz pierwszą kartę od lewej",
    "Drag a box around the whole first reward on the left - artwork and name, without the coloured bar below it. The name band (green) and the other cards (orange) appear at once; then fit them with the keys.":
        "Przeciągnij ramkę wokół całej pierwszej nagrody po lewej - grafiki i nazwy, bez kolorowego paska pod spodem. Pasek nazwy (zielony) i pozostałe karty (pomarańczowe) pojawią się od razu; potem dopasuj je klawiszami.",
    "Fit it, then save": "Dopasuj i zapisz",
    "{key}: yours {value}, measured {builtin}":
        "{key}: Twoje {value}, zmierzone {builtin}",
    "The tool is using your own calibration from config.toml, not the measured values:\n{lines}":
        "Program używa Twojej własnej kalibracji z config.toml, a nie zmierzonych wartości:\n{lines}",
    "Use the measured values?": "Użyć zmierzonych wartości?",
    "These lines are removed from [regions.reward] in\n{path}:\n\n{lines}":
        "Te wiersze zostaną usunięte z [regions.reward] w\n{path}:\n\n{lines}",
    "A tile width of {value} of the window is unusual. Four tiles should span roughly half the screen.":
        "Szerokość karty równa {value} okna jest nietypowa. 4 karty powinny zajmować mniej więcej pół ekranu.",
    "The row would be centred at {value}, which is a long way off centre. Did the first box land on the leftmost tile?":
        "Środek rzędu wypadałby w {value}, daleko od środka. Czy pierwsza ramka objęła pierwszą kartę od lewej?",
    'The red frame is the first card, the orange ones the rest of the row, the green band is where the names are read (both lines of a wrapped name). Check the numbers below, then "Read the names" and save.':
        "Czerwona ramka to pierwsza karta, pomarańczowe to reszta rzędu, w zielonym pasku czytane są nazwy (obie linie zawiniętej nazwy). Sprawdź liczby poniżej, potem „Odczytaj nazwy” i zapisz.",
    "card x {x}, y {y}, {w} x {h} px  ·  gap {gap} px  ·  name band y {band_y}, {band_height} px high  (picture {width} x {height})":
        "karta x {x}, y {y}, {w} x {h} px  ·  odstęp {gap} px  ·  pasek nazwy y {band_y}, wysokość {band_height} px  (obraz {width} x {height})",
    "Reading...": "Odczytywanie...",
    "Could not read: {error}": "Nie udało się odczytać: {error}",
    "(nothing)": "(nic)",
    "{problem}\n\nSave these regions anyway?":
        "{problem}\n\nMimo to zapisać te obszary?",
    "Saved": "Zapisano",
    "The reward regions are written to config.toml and are in effect now. Press the hotkey on a reward screen to check them.":
        "Obszary nagród są zapisane w config.toml i już obowiązują. Sprawdź je, naciskając klawisz skrótu na ekranie nagród.",

    # -- the Fissures page ---------------------------------------------------
    "What is open right now, and which relic on your shelf is worth taking into it.":
        "Co jest teraz otwarte i który relikt z zapasów warto tam zabrać.",
    "{hours} h {minutes}": "{hours} godz. {minutes}",
    "{minutes} min": "{minutes} min",
    "Every era": "Wszystkie ery",
    "All boards": "Wszystkie tryby",
    "Open now": "Otwarte teraz",
    "Open now — unavailable": "Otwarte teraz — niedostępne",
    "Open now — nothing current": "Otwarte teraz — brak aktualnych",
    "The fissure board could not be read: {error}\n\nIt will be asked again in a couple of minutes. Everything else on this page comes from your own database and is unaffected.":
        "Nie udało się odczytać listy szczelin: {error}\n\nZa kilka minut nastąpi kolejna próba. Reszta tej strony pochodzi z Twojej bazy i działa normalnie.",
    "Reading the board…": "Odczytywanie listy…",
    "No fissure is open right now.": "Nie ma teraz otwartej szczeliny.",
    "Era": "Era",
    "Node": "Węzeł",
    "Mission": "Misja",
    "Board": "Tryb",
    "Ends in": "Koniec za",
    "Normal": "Normalny",
    "Steel Path": "Ścieżka Stali",
    "Void Storms": "Burze Pustki",
    "Takes a relic of any era": "Przyjmuje relikt dowolnej ery",
    "Short run — ten reactant and out": "Krótka misja — 10 reagentu i koniec",
    "Refresh the board": "Odśwież listę",
    "The service caches for two minutes, so asking faster than that returns the same answer.":
        "Usługa trzyma odpowiedź przez 2 minuty, więc częstsze pytanie daje to samo.",
    "Chance: how likely one opening gives you a part you still need. At Radiant: the same chance if the relic were refined to Radiant. Refining raises the chance of the rare part and lowers the common ones, so it helps only when what you need is the rare part.":
        "Szansa: jak prawdopodobne jest, że 1 otwarcie da potrzebną Ci część. Promienny: ta sama szansa po rafinacji reliktu do Promiennego. Rafinacja podnosi szansę na rzadką część i obniża na pospolite, więc pomaga tylko wtedy, gdy potrzebujesz rzadkiej.",
    "Held": "Posiadane",
    "Refinement": "Rafinacja",
    "At Radiant": "Promienny",
    "What you want from it": "Czego z niego potrzebujesz",
    "Vaulted — no more of these will drop": "W Skarbcu — nie będzie już wypadać",
    "How likely one opening gives a part you still need.":
        "Jak prawdopodobne jest, że 1 otwarcie da potrzebną Ci część.",
    "The chance of a part you still need if this relic were refined to Radiant.":
        "Szansa na potrzebną część po rafinacji tego reliktu do Promiennego.",
    "The rare part you want goes from {now} to {after}.":
        "Szansa na potrzebną rzadką część rośnie z {now} do {after}.",
    "+{count} more": "+{count} więcej",
    "Click a relic to see everything it drops":
        "Kliknij relikt, aby zobaczyć wszystko, co daje",
    "no sources.fissures_url is configured": "nie ustawiono sources.fissures_url",
    "{host} answered {code}": "{host} odpowiedział kodem {code}",
    "{host} did not answer with JSON": "{host} nie odpowiedział w formacie JSON",
    "the fissure list came back empty": "lista szczelin wróciła pusta",
    "warframestat.us is behind - its board still lists a fissure that ended {minutes} minutes ago, so the fissures opened since are missing from it":
        "warframestat.us się spóźnia - na liście nadal jest szczelina zakończona {minutes} min temu, więc brakuje szczelin otwartych od tamtej pory",
    "warframestat.us is serving an expired board — its newest fissure ended {minutes} minutes ago":
        "warframestat.us podaje przeterminowaną listę — najnowsza szczelina skończyła się {minutes} min temu",

    # -- the Plan page -------------------------------------------------------
    "Ranked by vault status, then how close a set is, then ducats.":
        "Kolejność: status Skarbca, potem bliskość ukończenia zestawu, potem dukaty.",
    "Click an item to see what it needs and what drops it":
        "Kliknij przedmiot, aby zobaczyć, czego wymaga i skąd wypada",
    "Nothing to plan yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.":
        "Nie ma jeszcze czego planować: dane gry nie są pobrane. Otwórz Konfigurację (na dole po lewej) i naciśnij „Pobierz dane gry”.",
    "Nothing to plan yet. Record your inventory on the Import page, or add items by hand under Collection → Add and correct.":
        "Nie ma jeszcze czego planować. Zapisz ekwipunek na stronie Import albo dodaj przedmioty ręcznie w Kolekcja → Dodaj i popraw.",
    "Mastered — {mastered} of {total} tracked items":
        "Opanowane — {mastered} z {total} śledzonych przedmiotów",
    "Mastery is kept when an item is sold, so this counts what has been levelled rather than what is held. The farming sections below leave mastered sets out; the missing-pieces list keeps them, dimmed.":
        "Mistrzostwo zostaje po sprzedaży przedmiotu, więc liczy się to, co wylevelowane, a nie to, co posiadane. Sekcje farmienia poniżej pomijają opanowane zestawy; lista brakujących części pokazuje je przygaszone.",
    "Pieces you still need — {count}": "Brakujące części — {count}",
    "Pieces you still need — {shown} of {count}": "Brakujące części — {shown} z {count}",
    'Every part missing from a set you have started. Sorted by how close the set is, so the top of the list is what finishes something. Sets whose mastery is already banked are dimmed and sort last at equal distance. Filters combine — two chips means both, so "Vaulted" plus "Finishes a set" is the short list worth acting on.':
        "Wszystkie części brakujące w rozpoczętych zestawach. Kolejność według bliskości ukończenia: góra listy to to, co coś kończy. Zestawy z już zdobytym Mistrzostwem są przygaszone i przy równej odległości idą na koniec. Filtry się łączą — 2 wybrane to oba warunki, więc „W Skarbcu” plus „Kończy zestaw” to krótka lista, na której warto działać.",
    "Every set you have started is complete.": "Wszystkie rozpoczęte zestawy są kompletne.",
    "Filter by item or part name": "Filtruj po przedmiocie lub części",
    "Finishes a set": "Kończy zestaw",
    "Mastery still open": "Mistrzostwo otwarte",
    "Vaulted": "W Skarbcu",
    "Mastery already banked": "Mistrzostwo zdobyte",
    "Everything": "Wszystko",
    "Part": "Część",
    "Set": "Zestaw",
    "Need": "Brak",
    "Vault": "Skarbiec",
    "Relics held": "Relikty w zapasach",
    "available": "dostępne",
    "Category": "Kategoria",
    "Pieces": "Części",
    "Built it?": "Zbudowane?",
    "Built it": "Zbudowane",
    "Take the pieces off the shelf and put a copy in the arsenal.":
        "Zdejmuje części z zapasów i wstawia egzemplarz do Arsenału.",
    "Click a set to see its pieces, or a heading to reorder them":
        "Kliknij zestaw, aby zobaczyć jego części, albo nagłówek, aby posortować",
    "No pieces of this set are recorded, so there is nothing for the foundry to take.":
        "Nie zapisano żadnych części tego zestawu, więc Warsztat nie ma czego wziąć.",
    "The foundry takes these:\n\n{listing}\n\n{name} goes into the arsenal. Mastery comes later — a fresh build is rank 0 and the profile import notices when it reaches 30.":
        "Warsztat bierze te części:\n\n{listing}\n\n{name} trafia do Arsenału. Mistrzostwo przyjdzie później — świeża budowa ma rangę 0, a import profilu zauważy, gdy dojdzie do 30.",

    # -- kept pictures and the grid measurement ------------------------------
    "No pictures yet": "Jeszcze brak obrazów",
    "{pictures}, {day}": "{pictures}, {day}",
    "{pictures}, {first} to {last}": "{pictures}, od {first} do {last}",
    "{missing} of {columns} columns carried no readable text in the sampled row":
        "kolumny bez czytelnego tekstu w sprawdzanym wierszu: {missing} z {columns}",
    "column pitch varied by {spread:.0f}px across frames — the recording may be scaled inconsistently":
        "rozstaw kolumn zmieniał się między klatkami o {spread:.0f}px — nagranie może być niejednolicie skalowane",

    # -- settings, overlays, updates, profile and pictures ------------------
    "All files (*)": "Wszystkie pliki (*)",
    "Dark": "Ciemny",
    "Light": "Jasny",
    "Reward overlay": "Nakładka nagród",
    "After you press the hotkey on the reward screen, the recommendation is drawn over the game itself: a frame and TAKE THIS on the card to take, and a few lines under the player names of every card (platinum price, ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick shows on it. It goes away with the reward screen, after 15 seconds at the latest. While it is shown, the desktop notification is not sent. The Rewards page stays as it is. The preview in this card shows the overlay in the chosen colours.":
        "Po naciśnięciu klawisza skrótu na ekranie nagród rekomendacja jest rysowana bezpośrednio na grze: ramka i WEŹ TO na karcie do wzięcia oraz kilka wierszy pod nazwami graczy przy każdej karcie (cena w Platynie, dukaty, Mistrzostwo, czego brakuje) na własnym tle. Kliknij w grze kartę, którą bierzesz, a pojawi się na niej ptaszek. Nakładka znika razem z ekranem nagród, najpóźniej po 15 sekundach. Gdy jest widoczna, powiadomienie na pulpicie nie jest wysyłane. Strona Nagrody działa bez zmian. Podgląd na tej karcie pokazuje nakładkę w wybranych kolorach.",
    "Show the recommendation over the game": "Pokazuj rekomendację nad grą",
    "Count the card I click as my pick": "Liczyć klikniętą kartę jako mój wybór",
    "Count your own card (the leftmost) when you click none":
        "Licz Twoją własną kartę (pierwszą z lewej), gdy żadnej nie klikniesz",
    "If the reward screen closes and you clicked no card, you get the reward of your own relic, the leftmost card, and it is recorded (undo on the Rewards page). Switch this off if you choose with the keyboard or a controller: the tool sees no click then.":
        "Jeśli ekran nagród zamknie się, a żadna karta nie została kliknięta, dostajesz nagrodę z własnego reliktu, czyli pierwszą kartę z lewej, i zostaje ona zapisana (cofnięcie na stronie Nagrody). Wyłącz to, jeśli wybierasz klawiaturą lub padem: wtedy program nie widzi żadnego kliknięcia.",
    "While the overlay is up, left clicks in the game are read to see which card you click. A tick shows on it, the last card you click counts, and it is recorded when the overlay goes away (undo on the Rewards page). Nothing is sent to the game and nothing is stored but the card.":
        "Gdy nakładka jest widoczna, program odczytuje lewe kliknięcia w grze, aby wiedzieć, którą kartę klikasz. Pojawia się na niej ptaszek, liczy się ostatnio kliknięta, a zapis następuje po zniknięciu nakładki (cofnięcie na stronie Nagrody). Do gry nic nie jest wysyłane i zapisywana jest tylko karta.",
    "Colours": "Kolory",
    "Red frame, green text": "Czerwona ramka, zielony tekst",
    "Orange frame, blue text (colour-blind safe)":
        "Pomarańczowa ramka, niebieski tekst (dla daltonistów)",
    "Theme {name}": "Motyw {name}",
    "Custom colours": "Własne kolory",
    "The colours of the overlay, as the preview shows them. With Custom colours every part has a field of its own. Applies the next time the overlay is drawn. The colour for the best value of a line is also used on the Rewards page.":
        "Kolory nakładki, takie jak w podglądzie. Przy Własnych kolorach każdy element ma osobne pole. Działa od następnego rysowania nakładki. Kolor najlepszej wartości w wierszu obowiązuje też na stronie Nagrody.",
    "Frame of the card to take": "Ramka karty do wzięcia",
    "Best value of a line": "Najlepsza wartość w wierszu",
    "Best value of a line (also on the Rewards page)":
        "Najlepsza wartość w wierszu (także na stronie Nagrody)",
    "Also the colour of the best values on the Rewards page.":
        "To także kolor najlepszych wartości na stronie Nagrody.",
    "Other lines": "Pozostałe wiersze",
    "Background of the lines": "Tło wierszy",
    "Tick on your pick": "Ptaszek na Twoim wyborze",
    "Preview with made-up cards, on a bright picture (left) and a dark one (right).":
        "Podgląd ze zmyślonymi kartami, na jasnym obrazie (po lewej) i ciemnym (po prawej).",
    "Example Prime Blueprint": "Przykład Prime Schemat",
    "Sample Prime Barrel": "Wzór Prime Lufa",
    "Practice Prime Systems": "Próba Prime Systemy",
    "Test Prime Receiver": "Test Prime Korpus",
    "Pick the colour in a dialog": "Wybierz kolor w oknie",
    "Show over the last reward screen": "Pokaż nad ostatnim ekranem nagród",
    "Draws the last reading over the game window for 5 seconds, without checking that the reward screen is still up":
        "Rysuje ostatni odczyt nad oknem gry przez 5 sekund, bez sprawdzania, czy ekran nagród nadal jest",
    "Palette grid": "Siatka palety",
    "Lays a grid with the letters A to E and the numbers 1 to 18 over the colour palette in the Arsenal, so you can name a cell (for example B7) instead of counting. Put the palette on screen, press Start, then align the grid once; it stays where you lock it.":
        "Nakłada na paletę kolorów w Arsenale siatkę z literami od A do E i liczbami od 1 do 18, aby można było nazwać pole (na przykład B7) zamiast liczyć. Wyświetl paletę, naciśnij Start i raz wyrównaj siatkę; zostanie tam, gdzie ją zablokujesz.",
    "While aligning: drag the grid with the left mouse button. Drag the yellow square at the bottom right, or hold Shift while dragging, to change its size. The arrow keys move it by 1 pixel, with Shift they change the size; hold Ctrl for 10 pixels. Enter or a double click locks it where it is, Esc takes back what you changed.":
        "Podczas wyrównywania: przeciągaj siatkę lewym przyciskiem myszy. Aby zmienić rozmiar, przeciągnij żółty kwadrat w prawym dolnym rogu albo przytrzymaj Shift przy przeciąganiu. Strzałki przesuwają o 1 piksel, z Shift zmieniają rozmiar; z Ctrl o 10 pikseli. Enter lub dwukrotne kliknięcie blokuje ją w miejscu, Esc cofa zmiany.",
    "Start": "Start",
    "Stop": "Stop",
    "Unlock": "Odblokuj",
    "Align the grid again": "Wyrównaj siatkę ponownie",
    "Lock": "Zablokuj",
    "Keep the grid where it is; clicks go through again":
        "Zostawia siatkę na miejscu; kliknięcia znów przechodzą przez nią",
    "Reset position": "Resetuj pozycję",
    "Forget the stored position and align the grid anew":
        "Zapomina zapisaną pozycję i wyrównuje siatkę od nowa",
    "Cell names": "Nazwy pól",
    "Write each cell's name into the cell": "Wpisuj w każde pole jego nazwę",
    "Font size": "Rozmiar czcionki",
    " pt": " pt",
    "Line opacity": "Krycie linii",
    "Could not save": "Nie udało się zapisać",
    "Use a colour like {example}.": "Użyj koloru takiego jak {example}.",
    "Hard to read on a light picture.": "Słabo czytelne na jasnym obrazie.",
    "Hard to read on the background of the lines.":
        "Słabo czytelne na tle wierszy.",
    "Close to the colour of the other lines: the best value will not stand out.":
        "Bliskie koloru pozostałych wierszy: najlepsza wartość nie będzie się wyróżniać.",
    "Hard to read on the cards of the Rewards page.":
        "Słabo czytelne na kartach strony Nagrody.",
    "Best values in this colour are hard to read on the cards of the Rewards page.":
        "Najlepsze wartości w tym kolorze są słabo czytelne na kartach strony Nagrody.",
    "The reward screen is gone.": "Ekran nagród zniknął.",
    "Time is up.": "Czas minął.",
    "Hidden.": "Ukryto.",
    "Stopped.": "Zatrzymano.",
    "Not shown.": "Nie pokazano.",
    "The overlay could not be shown.": "Nie udało się pokazać nakładki.",
    "No reward screen has been read yet. Press the hotkey on one first.":
        "Nie odczytano jeszcze żadnego ekranu nagród. Najpierw naciśnij na nim klawisz skrótu.",
    "Not shown": "Nie pokazano",
    "The last reading found nothing to show.":
        "Ostatni odczyt nie znalazł nic do pokazania.",
    "The game window was not found.": "Nie znaleziono okna gry.",
    "Showing for 5 seconds.": "Wyświetlanie przez 5 sekund.",
    "Aligning at {where}": "Wyrównywanie: {where}",
    "The position could not be stored: {error}":
        "Nie udało się zapisać pozycji: {error}",
    "Shown, locked at {where}": "Pokazana, zablokowana: {where}",
    "Shown over the game.": "Pokazana nad grą.",
    "Rewards page": "Strona Nagrody",
    "unavailable: {error}": "niedostępne: {error}",
    "Log files: {folder} (one per week, the last {weeks} are kept)":
        "Pliki logów: {folder} (1 na tydzień, zachowywane ostatnie: {weeks})",
    "Create report": "Utwórz raport",
    "Open reports folder": "Otwórz folder raportów",
    "Diagnostic reports: {folder} ({count} saved, the last {keep} are kept). One text file to pass on when something is wrong; nothing is sent.":
        "Raporty diagnostyczne: {folder} (zapisane: {count}, zachowywane ostatnie: {keep}). 1 plik tekstowy do przekazania, gdy coś jest nie tak; nic nie jest wysyłane.",
    "Written: {name}": "Zapisano: {name}",
    "The report could not be written:\n{message}":
        "Nie udało się zapisać raportu:\n{message}",
    "Cannot create {folder}:\n{error}": "Nie można utworzyć {folder}:\n{error}",
    "Reward regions: measured values": "Obszary nagród: wartości zmierzone",
    "Reward regions: your own calibration in config.toml ({count} values)":
        "Obszary nagród: Twoja własna kalibracja w config.toml (liczba wartości: {count})",
    "Detection failed": "Wykrywanie nieudane",
    "Could not query X11 windows:\n{error}":
        "Nie udało się odpytać okien X11:\n{error}",
    "No viewable windows found.": "Nie znaleziono widocznych okien.",
    "Not a key name": "To nie nazwa klawisza",
    "A piece your collection still needs": "Część, której brakuje w Twojej kolekcji",
    "Missing from a set you have not mastered yet, against a duplicate or a piece of a set you already mastered. Lines above this one weigh every reward, lines below it tell the two kinds apart as before.":
        "Brakuje w zestawie, który nie jest jeszcze opanowany, w odróżnieniu od duplikatu lub części już opanowanego zestawu. Wiersze powyżej oceniają każdą nagrodę, wiersze poniżej rozróżniają te 2 rodzaje jak dotąd.",
    "Hard to get any other way": "Trudno zdobyć inaczej",
    "Few or no relics left that drop it, and you hold few or none.":
        "Daje to już niewiele reliktów lub żaden, a masz mało albo wcale.",
    "Taking it leaves the set with nothing missing.":
        "Po jej wzięciu w zestawie niczego nie brakuje.",
    "How far the set already is": "Jak zaawansowany jest zestaw",
    "More pieces of its set in hand beats fewer.":
        "Więcej posiadanych części zestawu wygrywa z mniejszą liczbą.",
    "Item type": "Rodzaj przedmiotu",
    "Warframe, weapon and so on, by the numbers below.":
        "Warframe, broń i tak dalej, według liczb poniżej.",
    "Smaller set": "Mniejszy zestaw",
    "Fewer pieces to collect for the same progress.":
        "Mniej części do zebrania przy tym samym postępie.",
    "Fewer relics drop it": "Mniej reliktów to daje",
    "Harder to come back for later.": "Trudniej wrócić po to później.",
    "Rarer drop": "Rzadszy drop",
    "Rare before uncommon before common.": "Rzadki przed niepospolitym przed pospolitym.",
    "More ducats": "Więcej dukatów",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set (duplicates, pieces of a mastered set); above it for every reward.":
        "Poniżej „Część, której brakuje w Twojej kolekcji” tylko dla nagród, które nic nie dodają do zestawu (duplikaty, części opanowanego zestawu); powyżej — dla każdej nagrody.",
    "More platinum": "Więcej Platyny",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set; above it for every reward. A price counts once it is known, so the recommendation can still change a moment after the reading. Needs \"Look up platinum prices for the reward screen\".":
        "Poniżej „Część, której brakuje w Twojej kolekcji” tylko dla nagród, które nic nie dodają do zestawu; powyżej — dla każdej nagrody. Cena liczy się, gdy jest znana, więc rekomendacja może się jeszcze zmienić chwilę po odczycie. Wymaga opcji „Sprawdzaj ceny w Platynie dla ekranu nagród”.",
    "Platinum prices": "Ceny w Platynie",
    "Look up platinum prices for the reward screen":
        "Sprawdzaj ceny w Platynie dla ekranu nagród",
    "Order of the recommendation": "Kolejność rekomendacji",
    "When the Rewards page compares two options, the first line of this list that tells them apart decides. Line 1 matters most. Forma is always last.":
        "Gdy strona Nagrody porównuje 2 opcje, decyduje pierwszy wiersz tej listy, który je rozróżnia. Wiersz 1 liczy się najbardziej. Forma jest zawsze na końcu.",
    "Matters more": "Ważniejsze",
    "Matters less": "Mniej ważne",
    "Item type: 1 comes first. The same number means the same weight. A type that is not listed counts as Anything else.":
        "Rodzaj przedmiotu: 1 jest pierwsze. Ta sama liczba to ta sama waga. Rodzaj spoza listy liczy się jako Wszystko inne.",
    "Anything else": "Wszystko inne",
    "Reset to default": "Przywróć domyślne",
    "Quick missions": "Szybkie misje",
    "The Fissures page marks these mission types in green: short runs, ten reactant and out. Void Storms never count as quick.":
        "Strona Szczeliny zaznacza te typy misji na zielono: krótkie przejścia, 10 reagentu i koniec. Burze Pustki nigdy nie liczą się jako szybkie.",
    "Delete my inventory...": "Usuń mój ekwipunek...",
    "Delete everything...": "Usuń wszystko...",
    "Delete your inventory?": "Usunąć Twój ekwipunek?",
    "Delete my inventory": "Usuń mój ekwipunek",
    "Nothing deleted": "Nic nie usunięto",
    "The inventory could not be deleted:\n{error}":
        "Nie udało się usunąć ekwipunku:\n{error}",
    "There was nothing to back up.": "Nie było czego zabezpieczyć.",
    "The backup is in the trash as {name}. To use it, drag it out of the trash into your home folder first.":
        "Kopia zapasowa jest w koszu jako {name}. Aby jej użyć, najpierw przeciągnij ją z kosza do katalogu domowego.",
    "The trash was not available; the backup is at\n{path}":
        "Kosz był niedostępny; kopia zapasowa jest w\n{path}",
    "Inventory deleted": "Usunięto ekwipunek",
    "Update running": "Trwa aktualizacja",
    "The game data is being updated. Wait until it has finished, then delete.":
        "Dane gry są właśnie aktualizowane. Poczekaj, aż to się skończy, i dopiero usuwaj.",
    "Delete everything?": "Usunąć wszystko?",
    "Delete everything": "Usuń wszystko",
    "Not everything was deleted": "Nie wszystko usunięto",
    "{error}\n\nThe tracker starts again now with what is left.":
        "{error}\n\nProgram uruchomi się teraz od nowa z tym, co zostało.",
    "How the tracker looks, the game data behind the recommendations, how a reward screen is captured and what counts as a quick fissure. First-time steps are on the Setup page.":
        "Wygląd programu, dane gry stojące za rekomendacjami, sposób przechwytywania ekranu nagród i to, co liczy się jako szybka szczelina. Pierwsze kroki są na stronie Konfiguracja.",
    "{source}   ·   Version {number}   ·   {build}   ·   {time}":
        "{source}   ·   Wersja {number}   ·   {build}   ·   {time}",
    "What's new": "Co nowego",
    "Appearance": "Wygląd",
    "Capture": "Przechwytywanie",
    "Reset": "Reset",
    "Theme": "Motyw",
    "Text size": "Rozmiar tekstu",
    "{size} pt": "{size} pt",
    "Dismissed readings": "Odrzucone odczyty",
    "Forget all": "Zapomnij wszystkie",
    "Ask about these readings again on the next import.":
        "Przy następnym imporcie znów zapyta o te odczyty.",
    "The database could not be read — use Update now below to rebuild it.":
        "Nie udało się odczytać bazy — użyj poniżej „Aktualizuj teraz”, aby ją odbudować.",
    "{count} reading(s) dismissed during past imports":
        "Odczyty odrzucone przy wcześniejszych importach: {count}",
    "none yet": "jeszcze żadnych",
    "Dismissals cleared": "Wyczyszczono odrzucone",
    "Forgot {count} dismissed reading(s). The next import will ask about them again.":
        "Zapomniane odrzucone odczyty: {count}. Następny import znów o nie zapyta.",
    "config: {path}": "konfiguracja: {path}",
    "Reference data": "Dane gry",
    "Checking...": "Sprawdzanie...",
    "Update the reference data by itself, once a day":
        "Aktualizuj dane gry samoczynnie, raz dziennie",
    "Update now": "Aktualizuj teraz",
    "Force re-download": "Wymuś ponowne pobranie",
    "Manifests unchanged ({count} in index) — nothing to download.":
        "Pliki gry bez zmian ({count} w indeksie) — nie ma czego pobierać.",
    "Automatic (from the game's log)": "Automatycznie (z logu gry)",
    "{language} (not tried on a real game)": "{language} (niesprawdzony na prawdziwej grze)",
    "Game language": "Język gry",
    "The game is set to": "Język ustawiony w grze:",
    "This decides how the reward screen is read and how its rewards are named, not the language of the tracker's own texts. It applies to the next reading. The names of another language come with the next game data update.":
        "Od tego zależy, jak odczytywany jest ekran nagród i jak nazywają się nagrody, a nie język tekstów samego programu. Działa od następnego odczytu. Nazwy w innym języku przyjdą z następną aktualizacją danych gry.",
    "Interface language": "Język interfejsu",
    "The tracker is in": "Język programu:",
    "Automatic (the system's language)": "Automatycznie (język systemu)",
    "{language} (translated by machine, not proofread)":
        "{language} (tłumaczenie maszynowe, bez korekty)",
    "This decides the language of the tracker's own window, overlay and messages; the names of things in the game follow the game language below. It is read when the tracker starts.":
        "Od tego zależy język okna, nakładki i komunikatów programu; nazwy rzeczy z gry zależą od języka gry poniżej. Odczytywany przy starcie programu.",
    "Restart now": "Uruchom ponownie",
    "After a restart the tracker is in {language}.":
        "Po ponownym uruchomieniu język programu: {language}.",
    "The game data is being updated. Wait until it has finished, then restart.":
        "Dane gry są właśnie aktualizowane. Poczekaj, aż to się skończy, i dopiero uruchom ponownie.",
    "Restart the tracker?": "Uruchomić program ponownie?",
    "What the Import page has read and not yet written is lost.":
        "To, co strona Import odczytała i jeszcze nie zapisała, przepadnie.",
    "Restart": "Uruchom ponownie",
    "the answer is larger than {limit} bytes":
        "odpowiedź jest większa niż {limit} bajtów",
    "set by the variable {name}, which wins over the setting":
        "ustawiony zmienną {name}, która ma pierwszeństwo przed ustawieniem",
    "chosen in Settings": "wybrany w Ustawieniach",
    "the system's language": "język systemu",
    "default, the system's language is none the tracker has":
        "domyślny, programu nie ma w języku systemu",
    "Downloading {count} manifest(s)...":
        "Pobieranie plików gry: {count}...",
    "In use: {language}.": "Używany: {language}.",
    "Program updates": "Aktualizacje programu",
    "Look for a new version of the tool by itself, once a day":
        "Raz dziennie samoczynnie sprawdzaj, czy jest nowa wersja programu",
    "This asks GitHub, where the tool is published, for the number of the newest release - one request, nothing is sent about you, nothing is downloaded or installed. When there is a newer one, a notice with a link appears at the top of the window.":
        "Pyta GitHub, gdzie program jest publikowany, o numer najnowszego wydania - 1 zapytanie, nic o Tobie nie jest wysyłane, nic nie jest pobierane ani instalowane. Gdy jest nowsze, u góry okna pojawia się informacja z linkiem.",
    "Check for updates": "Sprawdź aktualizacje",
    "Could not start a check.": "Nie udało się rozpocząć sprawdzania.",
    "Version {version} is available (you have {current}). See the notice at the top of the window.":
        "Dostępna jest wersja {version} (masz {current}). Zobacz informację u góry okna.",
    "You are up to date: {version}.": "Masz najnowszą wersję: {version}.",
    "Could not check: {message}.": "Nie udało się sprawdzić: {message}.",
    "Detect...": "Wykryj...",
    "{language} NAMES NOT UPDATED: {error}":
        "NAZWY ({language}) NIEZAKTUALIZOWANE: {error}",
    "Calibrate reward regions...": "Kalibruj obszary nagród...",
    "One dragged box on a screenshot of a reward screen, and the Rewards page knows where to look — with a test that reads the names back before you trust it.":
        "1 przeciągnięta ramka na zrzucie ekranu nagród i strona Nagrody wie, gdzie patrzeć — z testem, który odczytuje nazwy, zanim im zaufasz.",
    "Show the recommendation as a desktop notification":
        "Pokazuj rekomendację jako powiadomienie na pulpicie",
    "Save capture settings": "Zapisz ustawienia przechwytywania",
    "Building database...": "Budowanie bazy...",
    "Reward pictures": "Obrazy nagród",
    "Keep a picture of every reward screen":
        "Zachowuj obraz każdego ekranu nagród",
    "Folder": "Folder",
    "Choose folder...": "Wybierz folder...",
    "Open folder": "Otwórz folder",
    "never": "nigdy",
    " days": " dni",
    "Applying vault status from DE's drop tables...":
        "Nanoszenie statusu Skarbca z tabel dropu DE...",
    "One picture per reading, one folder per day, about 1.3 MB each at 4K. The pictures show the whole game window, so your squad's names are on them. Use them to look back at what was on the screen, or to measure the reading regions. Old day folders are moved to the trash when the program starts, but only those that hold nothing except these pictures.":
        "1 obraz na odczyt, 1 folder na dzień, przy 4K około 1,3 MB każdy. Obrazy pokazują całe okno gry, więc są na nich nazwy Twojej drużyny. Pozwalają sprawdzić, co było na ekranie, albo zmierzyć obszary odczytu. Stare foldery dzienne trafiają przy starcie programu do kosza, ale tylko te, w których są wyłącznie te obrazy.",
    "No folder chosen": "Nie wybrano folderu",
    "Folder for the reward pictures": "Folder na obrazy nagród",
    "Could not open": "Nie udało się otworzyć",
    "VAULT STATUS NOT UPDATED: {error}": "STATUS SKARBCA NIEZAKTUALIZOWANY: {error}",
    "No reference data yet, or it could not be read. Update now will fetch and rebuild it.":
        "Nie ma jeszcze danych gry albo nie dało się ich odczytać. „Aktualizuj teraz” pobierze je i odbuduje.",
    "Reference data has never been downloaded. Click \"Update now\" to fetch the game's item and relic data before using the tool.":
        "Dane gry nigdy nie były pobrane. Kliknij „Aktualizuj teraz”, aby pobrać dane przedmiotów i reliktów, zanim użyjesz programu.",
    "Last updated {stamp} — {age}. That is older than the configured {days}-day reminder; consider updating.":
        "Ostatnia aktualizacja {stamp} — {age}. To dłużej niż ustawione przypomnienie (dni: {days}); warto zaktualizować.",
    "  note: {note}": "  uwaga: {note}",
    "The line turns into a reminder after {days} days.":
        "Ten wiersz zmienia się w przypomnienie po upływie dni: {days}.",
    "The tool updates it by itself once a day.":
        "Program aktualizuje je samoczynnie raz dziennie.",
    "Last updated {stamp} — {age}.": "Ostatnia aktualizacja {stamp} — {age}.",
    "No database built yet.": "Nie zbudowano jeszcze bazy.",
    "automatic": "automatycznie",
    "button": "przyciskiem",
    "forced re-download": "wymuszone ponowne pobranie",
    "Updates itself once a day, but only after the first download: that one is the button's.":
        "Aktualizuje się samoczynnie raz dziennie, ale dopiero po pierwszym pobraniu: to robi przycisk.",
    "Updates itself once a day; the next check is due now.":
        "Aktualizuje się samoczynnie raz dziennie; kolejne sprawdzenie przypada teraz.",
    "Updates itself once a day; the next check comes after {time}.":
        "Aktualizuje się samoczynnie raz dziennie; kolejne sprawdzenie po {time}.",
    "Updating by itself is off.": "Samoczynna aktualizacja jest wyłączona.",
    "Last run {time} ({how}): {detail}": "Ostatnie uruchomienie {time} ({how}): {detail}",
    "The automatic update of {time} failed: {detail}.":
        "Automatyczna aktualizacja z {time} się nie powiodła: {detail}.",
    "It tries again after {time}.": "Kolejna próba po {time}.",
    "new": "nowe",
    "OK": "OK",
    "Uncheck all": "Odznacz wszystko",
    "Check all": "Zaznacz wszystko",
    "Mark as mastered": "Oznacz jako opanowane",
    "Mastery from your profile": "Mistrzostwo z profilu",
    "{added} new — {total} mastered in total":
        "{added} nowych — łącznie opanowanych: {total}",
    "Warframe’s profile records the affinity earned on every item the account has levelled, whether or not it is still owned — which is why this finds what a scan of the inventory cannot. The profile lists {total} item(s) at their rank cap. {already} of those are already marked here, so {added} would be added. {short} more have not reached their cap yet and are left alone.\n\nMastery cannot be un-set by a later scan, so it is worth a look before writing.":
        "Profil Warframe zapisuje biegłość zdobytą na każdym przedmiocie wylevelowanym na koncie, niezależnie od tego, czy nadal jest posiadany — dlatego znajduje to, czego skan ekwipunku nie znajdzie. Przedmioty z maksymalną rangą w profilu: {total}. Już zaznaczone tutaj: {already}; zostałoby dodanych: {added}. Jeszcze bez maksymalnej rangi (pozostają bez zmian): {short}.\n\nPóźniejszy skan nie może cofnąć Mistrzostwa, więc warto zajrzeć przed zapisem.",
    "Item": "Przedmiot",
    "Affinity earned": "Zdobyta biegłość",
    "{held} stored, {missing} still to fetch. They come from Warframe's own content host, one every tenth of a second, and only for things you hold — about {minutes} minute(s).":
        "Zapisane: {held}, do pobrania: {missing}. Pochodzą z serwera treści Warframe, po jednym co dziesiątą część sekundy i tylko dla rzeczy, które posiadasz — około {minutes} min.",
    "{held} stored, nothing missing. Pictures are fetched only for things you did not hold before.":
        "Zapisane: {held}, niczego nie brakuje. Obrazy są pobierane tylko dla rzeczy, których wcześniej nie było w Twoim ekwipunku.",
    "No pictures yet. Import an inventory first — pictures are fetched for what you hold, not for the whole game.":
        "Nie ma jeszcze obrazów. Najpierw zaimportuj ekwipunek — obrazy są pobierane dla tego, co masz, a nie dla całej gry.",
    "Automatic fetching is off.": "Samoczynne pobieranie jest wyłączone.",
    "Next automatic run: after {time}, and after the next import":
        "Następne samoczynne uruchomienie: po {time} oraz po następnym imporcie",
    "Fetching pictures...": "Pobieranie obrazów...",
    "Last run just now: {message}.": "Ostatnie uruchomienie przed chwilą: {message}.",
    "Open the Inventory to see them.": "Otwórz Ekwipunek, aby je zobaczyć.",
    "after an import": "po imporcie",
    "reload": "odświeżenie",
    "Item pictures": "Obrazy przedmiotów",
    "Fetch missing pictures by themselves": "Samoczynnie pobieraj brakujące obrazy",
    "Fetch missing pictures now": "Pobierz brakujące obrazy",
    "Review...": "Przejrzyj...",
    "Find your id once: log in at warframe.com, press F12, open Storage (Firefox) or Application (Chrome), then Cookies, https://www.warframe.com, select the cookie \"user-info\" and copy \"user_id\" from its parsed value into the field above. If the server ever refuses the tool, copy the address, open it in your browser, save the page as a file and load it here.":
        "Swoje ID znajdziesz jednorazowo tak: zaloguj się na warframe.com, naciśnij F12, otwórz Storage (Firefox) lub Application (Chrome), potem Cookies, https://www.warframe.com, wybierz plik cookie „user-info” i skopiuj „user_id” z jego przetworzonej wartości do pola powyżej. Jeśli serwer kiedyś odmówi programowi, skopiuj adres, otwórz go w przeglądarce, zapisz stronę jako plik i wczytaj go tutaj.",
    "Not fetched yet.": "Jeszcze nie pobrano.",
    "no answer": "brak odpowiedzi",
    "Last fetch {time} ({how}): {code} — {detail}":
        "Ostatnie pobranie {time} ({how}): {code} — {detail}",
    "Kept copy: {path}": "Zapisana kopia: {path}",
    "Enter your account id to fetch automatically.":
        "Wpisz ID konta, aby pobierać samoczynnie.",
    "Next automatic fetch: after {time}": "Następne samoczynne pobranie: po {time}",
    "{count} requests in the last 24 hours. Many requests in a short time have already made Warframe's server lock an address out of the game's login. Wait before fetching again.":
        "Zapytania w ostatnich 24 godzinach: {count}. Wiele zapytań w krótkim czasie już sprawiło, że serwer Warframe zablokował adresowi logowanie do gry. Poczekaj przed kolejnym pobraniem.",
    "Fetching your profile...": "Pobieranie Twojego profilu...",
    "Enter a valid account id first (24 hex characters).":
        "Najpierw wpisz poprawne ID konta (24 znaki szesnastkowe).",
    "Enter your account id first.": "Najpierw wpisz ID konta.",
    "Address copied. Open it in a browser, save what it shows as a file, then load that file here.":
        "Adres skopiowany. Otwórz go w przeglądarce, zapisz to, co pokaże, jako plik, a potem wczytaj go tutaj.",
    "The profile page you saved": "Zapisana strona profilu",
    "Profile data (*.json *.txt *.html);;All files (*)":
        "Dane profilu (*.json *.txt *.html);;Wszystkie pliki (*)",
    "{count} item(s) in the profile, nothing new — {already} already marked, {short} not yet at their rank cap.":
        "Przedmioty w profilu: {count}, nic nowego — już zaznaczone: {already}, jeszcze bez maksymalnej rangi: {short}.",
    "{done} of {total} tracked items are marked as mastered.":
        "Śledzone przedmioty oznaczone jako opanowane: {done} z {total}.",
    "Mastery from your Warframe profile": "Mistrzostwo z profilu Warframe",
    "Account id — 24 hex characters": "ID konta — 24 znaki hex",
    "Copy address": "Kopiuj adres",
    "Load saved profile...": "Wczytaj zapisany profil...",
    "Fetch my profile once a day": "Pobieraj profil raz dziennie",
    "Fetch my profile now": "Pobierz mój profil teraz",
    "the result could not be recorded: {error}":
        "nie udało się zapisać wyniku: {error}",
    "the answer could not be recorded: {error}":
        "nie udało się zapisać odpowiedzi: {error}",
    "XTranslateCoordinates failed for window 0x{window}":
        "XTranslateCoordinates nie powiodło się dla okna 0x{window}",
    "XQueryPointer failed": "XQueryPointer nie powiodło się",
    "cannot open X display (is DISPLAY set?)":
        "nie można otworzyć ekranu X (czy DISPLAY jest ustawione?)",
    "XGetImage failed for window 0x{window} at {x},{y} {width}x{height} (window is {full_width}x{full_height})":
        "XGetImage nie powiodło się dla okna 0x{window} w {x},{y} {width}x{height} (okno ma {full_width}x{full_height})",
    "That backup is damaged: entry {position} of '{key}' is incomplete or has a value of the wrong kind.":
        "Ta kopia zapasowa jest uszkodzona: wpis {position} w '{key}' jest niepełny albo ma wartość złego rodzaju.",
    "That backup is damaged: '{key}' holds something that is not a name.":
        "Ta kopia zapasowa jest uszkodzona: '{key}' zawiera coś, co nie jest nazwą.",
    "Could not read that file: {error}": "Nie udało się odczytać tego pliku: {error}",
    "That file is not a backup written by this tool.":
        "Ten plik nie jest kopią zapasową tego programu.",
    "That file is larger than {size} MB, which no backup of this tool is.":
        "Ten plik jest większy niż {size} MB, a żadna kopia zapasowa tego programu taka nie jest.",
    "The database did not take the backup: {error}":
        "Baza danych nie przyjęła kopii zapasowej: {error}",
    "That backup is damaged: '{key}' is not a list.":
        "Ta kopia zapasowa jest uszkodzona: '{key}' nie jest listą.",
    "That JSON is not an inventory backup.": "Ten JSON nie jest kopią zapasową ekwipunku.",
    "That backup is damaged: its format is not a number.":
        "Ta kopia zapasowa jest uszkodzona: jej format nie jest liczbą.",
    "That backup is format {version} and this build reads {format}. Update the tool rather than restoring it half-read.":
        "Ta kopia zapasowa ma format {version}, a ta wersja czyta {format}. Zaktualizuj program, zamiast przywracać ją odczytaną do połowy.",
    "{filename} not available — its names cannot be dismissed":
        "{filename} niedostępny — nie można odrzucić jego nazw",
    "items": "przedmioty",
    "parts": "części",
    "relics": "relikty",
    "rewards": "nagrody",
    "textures": "tekstury",
    "{count} component blueprints registered as aliases of their component":
        "Schematy komponentów zapisane jako druga nazwa komponentu: {count}",
    "{count} items built from a single blueprint got that blueprint registered as their one part":
        "Przedmioty budowane z jednego schematu, które dostały go jako swoją jedyną część: {count}",
    "{count} recipes produced an item with no resolvable name (e.g. {examples})":
        "Receptury dające przedmiot bez rozpoznawalnej nazwy: {count} (np. {examples})",
    "{count} non-set relic rewards added (Forma and friends — Forma alone drops from 2180 relics)":
        "Dodane nagrody z reliktów spoza zestawów: {count} (Forma i podobne — sama Forma wypada z 2180 reliktów)",
    "{count} reward targets did not resolve to a known part; most common: {examples}":
        "Cele nagród bez dopasowania do znanej części: {count}; najczęstsze: {examples}",
    "{language} names: manifests unchanged.":
        "Nazwy ({language}): pliki gry bez zmian.",
    "{language} names: downloading {count} manifest(s)...":
        "Nazwy ({language}): pobieranie plików gry: {count}...",
    "{count} fetched": "pobrane: {count}",
    "{count} missing on the server": "brakuje na serwerze: {count}",
    "{count} could not be read": "nie dało się odczytać: {count}",
    "{line}; stopped: {reason}": "{line}; przerwano: {reason}",
    "{line}; stopped by you": "{line}; zatrzymane przez Ciebie",
    "updated": "zaktualizowano",
    "manifests unchanged": "pliki gry bez zmian",
    "{count} manifest downloaded": "pobrane pliki gry: {count}",
    "{count} manifests downloaded": "pobrane pliki gry: {count}",
    "{head}, vault status refreshed": "{head}, status Skarbca odświeżony",
    "the page has no section {missing} - it is not the drop-table page this reads (sections found: {found})":
        "na stronie nie ma sekcji {missing} - to nie jest strona z tabelami dropu, którą program czyta (znalezione sekcje: {found})",
    "none": "brak",
    "the {section} section lists no relic - its table layout has changed":
        "sekcja {section} nie wymienia żadnego reliktu - zmienił się układ jej tabeli",
    "no reward table names a single relic - the table layout has changed or the page is incomplete":
        "żadna tabela nagród nie wymienia ani jednego reliktu - zmienił się układ tabel albo strona jest niepełna",
    "the database holds no relics yet - run a full update first":
        "baza nie ma jeszcze reliktów - najpierw uruchom pełną aktualizację",
    "none of the {count} relics the page drops is in the database (e.g. {examples})":
        "żaden z {count} reliktów, które według strony wypadają, nie jest w bazie (np. {examples})",
    "every one of the {count} relic names in the database would be available - that is not a drop table, refusing to write it":
        "wszystkie nazwy reliktów z bazy ({count}) byłyby dostępne - to nie jest tabela dropu, nie zostanie zapisana",
    "{count} relic(s) drop according to the page but are not in the database yet - a full update loads them: {names}":
        "Relikty, które według strony wypadają, a nie ma ich jeszcze w bazie: {count} - wczyta je pełna aktualizacja: {names}",
    "{count} dropping relic(s) have no contents table on the page: {names}":
        "Wypadające relikty bez tabeli zawartości na stronie: {count}: {names}",
    "{count} relic name(s) in the database appear nowhere on the page and count as vaulted":
        "Nazwy reliktów z bazy, których nie ma nigdzie na stronie i które liczą się jako będące w Skarbcu: {count}",
    "the page carries no 'Last Update' line; its date is unknown":
        "strona nie ma wiersza 'Last Update'; jej data jest nieznana",
    "vault status left as it was (last refreshed {time} UTC)":
        "status Skarbca bez zmian (ostatnie odświeżenie {time} UTC)",
    "vault status left as it was (never refreshed)":
        "status Skarbca bez zmian (nigdy nie odświeżony)",
    "sources.droptables_url is not set in {path}":
        "sources.droptables_url nie jest ustawione w {path}",
    "there is no database at {path} yet - run a full update":
        "w {path} nie ma jeszcze bazy - uruchom pełną aktualizację",
    "download of {url} failed: {error}":
        "pobieranie {url} nie powiodło się: {error}",
    "the refused page is kept as {path}": "odrzucona strona została zachowana jako {path}",
    "the refused page ({size} bytes) is too large to be kept":
        "odrzucona strona ({size} bajtów) jest za duża, żeby ją zachować",
    "drop tables kept at {path} (page dated {date})":
        "tabele dropu zapisane w {path} (strona z dnia {date})",
    "drop tables kept at {path}": "tabele dropu zapisane w {path}",
    "the system's language, {why}": "język systemu, {why}",
    "default, {why}": "domyślny, {why}",
    "set in Settings": "ustawiony w Ustawieniach",
    "the game log cannot be read": "nie można odczytać logu gry",
    "the game log names no language": "log gry nie podaje języka",
    "default, the game log names {code}, which the tracker does not know":
        "domyślny, log gry podaje {code}, którego program nie zna",
    "from the game log": "z logu gry",
    "ENGLISH": "ANGIELSKI",
    "GERMAN": "NIEMIECKI",
    "FRENCH": "FRANCUSKI",
    "SPANISH": "HISZPAŃSKI",
    "ITALIAN": "WŁOSKI",
    "PORTUGUESE": "PORTUGALSKI",
    "POLISH": "POLSKI",
    "TURKISH": "TURECKI",
    "no OCR backend: 'tesseract' is missing ({hint})":
        "brak silnika OCR: nie ma 'tesseract' ({hint})",
    "no OCR backend: install 'tesseract' and 'tesseract-data-eng', optionally 'tesserocr' for the faster in-process API":
        "brak silnika OCR: zainstaluj 'tesseract' i 'tesseract-data-eng', opcjonalnie 'tesserocr' dla szybszego interfejsu w procesie",
    "no answer recorded": "nie zapisano odpowiedzi",
    "the server's copy is no newer than the one kept (from {time} UTC)":
        "kopia na serwerze nie jest nowsza niż zachowana (z {time} UTC)",
    "HTTP 200, but {reason}": "HTTP 200, ale {reason}",
    "HTTP 200, but could not save it: {error}":
        "HTTP 200, ale nie udało się zapisać: {error}",
    "nothing new — {already} already marked, {short} not yet at their rank cap":
        "nic nowego — już zaznaczone: {already}, jeszcze bez maksymalnej rangi: {short}",
    "{count} item(s) reached their rank cap — review them before they are marked":
        "Przedmioty, które osiągnęły maksymalną rangę: {count} — przejrzyj je, zanim zostaną zaznaczone",
    "{count} newly mastered: {names}": "nowo opanowane: {count}: {names}",
    "{names} (+{more} more)": "{names} (+{more} więcej)",
    "{message}; server copy from {time} UTC":
        "{message}; kopia serwera z {time} UTC",
    "That file is larger than {size} MB, which a profile is not.":
        "Ten plik jest większy niż {size} MB, a profil taki nie jest.",
    "That file is not the profile JSON.": "Ten plik to nie JSON profilu.",
    "That file": "Plik",
    "The answer": "Odpowiedź",
    "{source} is empty. The profile address answers with nothing when given a player name instead of an account id — check the id.":
        "{source}: pusto. Adres profilu nie zwraca nic, gdy zamiast ID konta dostanie nazwę gracza — sprawdź ID.",
    "{source} is not the profile JSON. Open the address in a browser and save the page it shows, not a screenshot of it.":
        "{source}: to nie JSON profilu. Otwórz adres w przeglądarce i zapisz wyświetloną stronę, a nie jej zrzut ekranu.",
    "{source} has no XPInfo section. It may be a different Warframe endpoint, or the profile may be private.":
        "{source}: brak sekcji XPInfo. To może być inny punkt dostępu Warframe albo profil jest prywatny.",
    "The profile carries no levelling history.":
        "Profil nie zawiera historii levelowania.",
    "no release is published yet": "nie opublikowano jeszcze żadnego wydania",
    "version {version} is available": "dostępna jest wersja {version}",
    "up to date (latest release {version})":
        "aktualna wersja (najnowsze wydanie {version})",
    "the answer is not JSON": "odpowiedź nie jest w formacie JSON",
    "the answer is not a release": "odpowiedź nie jest wydaniem",
    "the release has no version number as its tag":
        "wydanie nie ma numeru wersji jako tagu",
    "the release has no web address of this project":
        "wydanie nie ma adresu internetowego tego projektu",
    "unknown": "nieznany",
    "Your parts, items, relics, mods, arcanes and mastery, with the import history and the dismissed readings. Settings, game data, prices and the riven history stay. A backup goes to the trash first, then the tracker starts again.":
        "Twoje części, przedmioty, relikty, Mody, Arkana i Mistrzostwo wraz z historią importów i odrzuconymi odczytami. Ustawienia, dane gry, ceny i historia Rivenów zostają. Najpierw kopia zapasowa trafia do kosza, potem program uruchamia się od nowa.",
    "The inventory as above, the settings, the downloaded game data, the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the tracker starts again as on its first launch.":
        "Ekwipunek jak wyżej, ustawienia, pobrane dane gry, zapisany profil, pliki logów, raporty diagnostyczne, ceny i historia Rivenów. Pliki trafiają do kosza, a program uruchamia się jak za pierwszym razem.",
    "This deletes your inventory and mastery, the import history, all settings (hotkey, reward regions, theme), the downloaded game data, the saved profile, the log files, the diagnostic reports, the prices and the riven history. The riven history cannot be downloaded again: the source only offers the current week.\n\nThe files go to the trash. Recordings and screenshots in your own folders stay, and so does the program itself.\n\nThe tracker then starts again as on its first launch.":
        "To usunie Twój ekwipunek i Mistrzostwo, historię importów, wszystkie ustawienia (klawisz skrótu, obszary nagród, motyw), pobrane dane gry, zapisany profil, pliki logów, raporty diagnostyczne, ceny i historię Rivenów. Historii Rivenów nie da się pobrać ponownie: źródło podaje tylko bieżący tydzień.\n\nPliki trafiają do kosza. Nagrania i zrzuty ekranu w Twoich folderach zostają, tak jak sam program.\n\nPotem program uruchomi się jak za pierwszym razem.",
    "Warframes": "Warframe'y",
    "Primary": "Broń główna",
    "Secondary": "Broń boczna",
    "Melee": "Broń biała",
    "Archwing": "Archwing",
    "Archgun": "Archgun",
    "Archmelee": "Archmelee",
    "Necramech": "Necramech",
    "Companion": "Towarzysz",
    "Companion Weapon": "Broń Towarzysza",
    "Beast": "Bestia",
    # Import and inventory
    "accepted by the scan at {score} — Enter confirms, pick another only if the reading says otherwise":
        "przyjęte przez skan przy {score} — Enter potwierdza, wybierz inne tylko wtedy, gdy odczyt mówi co innego",
    "{name} is already recognised on another tile — a second one is usually a skin named after it":
        "{name}: już rozpoznane na innym kafelku — drugie to zwykle skórka nazwana tak samo",
    "several names fit this reading equally well":
        "kilka nazw pasuje do tego odczytu równie dobrze",
    "the reading is too damaged to be sure":
        "odczyt jest zbyt uszkodzony, żeby mieć pewność",
    "Record":
        "Nagraj",
    "Record one inventory tab at a time, scrolling slowly from top to bottom, or take a screenshot of each screen (on KDE Spectacle does both; the guide has the keys). The tabs to record are Warframes, Weapons, Companions (tick ONLY SELLABLE there), Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. Leave out the tab that shows everything: most of it is not tracked, and what resembles a tracked name there becomes a question in the review. Put the files of one import in a folder of their own. A tile seen several times is read several times, and the repetition corrects the reading.":
        "Nagrywaj po 1 zakładce ekwipunku, przewijając powoli od góry do dołu, albo rób zrzut każdego ekranu (w KDE Spectacle potrafi jedno i drugie; skróty są w poradniku). Zakładki do nagrania to Warframes, Weapons, Companions (zaznacz tam ONLY SELLABLE), Prime Parts, Vehicles, Archwing Weapons, Necramechs i Relics. Pomiń zakładkę, która pokazuje wszystko: większość nie jest śledzona, a to, co przypomina śledzoną nazwę, staje się pytaniem przy sprawdzaniu. Pliki jednego importu umieść we własnym folderze. Kafelek widziany kilka razy jest czytany kilka razy, a powtórzenia poprawiają odczyt.",
    "Scan":
        "Skanuj",
    "Reading a 4K recording takes a few minutes. Progress and a time estimate are shown throughout, and it can be cancelled without losing what was already read.":
        "Odczyt nagrania 4K trwa kilka minut. Postęp i szacowany czas są widoczne cały czas, a przerwanie nie gubi tego, co już odczytano.",
    "Review":
        "Sprawdź",
    "Uncertain readings are shown beside a picture of the tile they came from, grouped so each distinct reading is one decision rather than one per tile.":
        "Niepewne odczyty stoją obok obrazka kafelka, z którego pochodzą, zgrupowane tak, że każdy odrębny odczyt to 1 decyzja, a nie 1 na kafelek.",
    "Nothing reaches the database until this step. The final table lists every change against what is currently recorded, and each row can be unticked.":
        "Do tego kroku nic nie trafia do bazy. Końcowa tabela wymienia każdą zmianę względem tego, co jest zapisane, i każdy wiersz można odznaczyć.",
    "Choose recording...":
        "Wybierz nagranie...",
    "Every recording and screenshot in the folder, read as one import. One capture per category keeps cosmetics out of the scan, and cosmetics read as the Warframe they belong to are most of what ends up in the review queue.":
        "Wszystkie nagrania i zrzuty z folderu, czytane jako 1 import. 1 nagranie na kategorię utrzymuje ozdoby poza skanem, a ozdoby czytane jako Warframe, do którego należą, to większość tego, co trafia do sprawdzenia.",
    "No file selected.":
        "Nie wybrano pliku.",
    "Start scan":
        "Rozpocznij skan",
    "No recording has been applied yet — the inventory is empty or hand-entered.":
        "Nie zastosowano jeszcze żadnego nagrania — ekwipunek jest pusty albo wpisany ręcznie.",
    "Currently recorded from a recording: {parts} part(s) across {kinds} kind(s), {items} built item(s). Applying a new scan replaces these — a recording is a photo of the current state, not an addition to it.":
        "Obecnie zapisane z nagrania: części: {parts}, rodzaje: {kinds}, zbudowane przedmioty: {items}. Nowy skan zastąpi te liczby — nagranie to zdjęcie obecnego stanu, a nie dodatek do niego.",
    "These were read by an older version of the reader (revision {stored}, now {current}). Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Te dane odczytała starsza wersja czytnika (rewizja {stored}, teraz {current}). Zwłaszcza liczby w stosach były wtedy błędne mniej więcej tak często, jak poprawne. Ponowny skan je zastąpi.",
    "These were read by an older version of the reader. Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Te dane odczytała starsza wersja czytnika. Zwłaszcza liczby w stosach były wtedy błędne mniej więcej tak często, jak poprawne. Ponowny skan je zastąpi.",
    "Choose inventory recording":
        "Wybierz nagranie ekwipunku",
    "Video files (*.mp4 *.mkv *.webm *.mov *.avi);;All files (*)":
        "Pliki wideo (*.mp4 *.mkv *.webm *.mov *.avi);;Wszystkie pliki (*)",
    "Choose a folder of captures":
        "Wybierz folder z nagraniami",
    "Nothing to read":
        "Nie ma czego czytać",
    "That folder holds no recordings or screenshots.\n\nLooked for: {suffixes}":
        "W tym folderze nie ma nagrań ani zrzutów ekranu.\n\nSzukano: {suffixes}",
    "Scanning...":
        "Skanowanie...",
    "estimating…":
        "szacowanie…",
    "Cancel scan":
        "Anuluj skan",
    "There are no item names to match tiles against, so this scan would read every tile and recognise none of them.\n\nOpen Setup, press Download game data, then scan.":
        "Nie ma nazw przedmiotów, z którymi można porównać kafelki, więc ten skan odczytałby każdy kafelek i żadnego nie rozpoznał.\n\nOtwórz Konfigurację, naciśnij „Pobierz dane gry”, a potem skanuj.",
    "This game language cannot be read yet":
        "Tego języka gry nie da się jeszcze czytać",
    "The game is set to {language}, and a recording of it cannot be read here yet:\n\n{problem}.":
        "Język gry: {language}. Jej nagrania nie da się tu jeszcze odczytać:\n\n{problem}.",
    "Scanning {path}":
        "Skanowanie {path}",
    "{stage} — estimating…":
        "{stage} — szacowanie…",
    "{stage} — about {minutes} min left":
        "{stage} — zostało około {minutes} min",
    "{stage} — about {seconds} s left":
        "{stage} — zostało około {seconds} s",
    "Cancelling…":
        "Anulowanie…",
    "stopping — the frame being read has to finish first":
        "zatrzymywanie — najpierw musi się skończyć czytana klatka",
    "Scan failed":
        "Skan nieudany",
    "Could not open the review":
        "Nie udało się otworzyć sprawdzania",
    "The scan finished but preparing the review failed:\n\n{error}\n\nThe scan itself is not lost — nothing has been written, and running it again after the fault is fixed will not cost anything else.":
        "Skan się zakończył, ale przygotowanie sprawdzania się nie powiodło:\n\n{error}\n\nSam skan nie przepadł — nic nie zapisano, a ponowne uruchomienie po usunięciu błędu nic więcej nie kosztuje.",
    "No grid found":
        "Nie znaleziono siatki",
    "Needs review":
        "Do sprawdzenia",
    "Accepted":
        "Przyjęte",
    "Search a reading or a name":
        "Szukaj odczytu lub nazwy",
    "Narrow the list to rows whose reading, answer or reason contains this text. The filter above still applies.":
        "Zawęża listę do wierszy, których odczyt, odpowiedź lub powód zawiera ten tekst. Filtr powyżej nadal obowiązuje.",
    "↑↓ move  ·  Shift+↑↓ next/previous question  ·  Num 1-6 pick  ·  Num 0 ignore  ·  Num +/- or Ctrl+↑↓ count  ·  Enter next  ·  Esc back  ·  M type a name  ·  Space keep/drop  ·  click a tile to see where it came from":
        "↑↓ ruch  ·  Shift+↑↓ następne/poprzednie pytanie  ·  Num 1-6 wybór  ·  Num 0 pomiń  ·  Num +/- lub Ctrl+↑↓ liczba  ·  Enter dalej  ·  Esc wstecz  ·  M wpisz nazwę  ·  Spacja zostaw/odrzuć  ·  kliknij kafelek, aby zobaczyć źródło",
    "Discard import":
        "Odrzuć import",
    "Throw this scan away. Nothing has been written yet.":
        "Wyrzuca ten skan. Nic jeszcze nie zapisano.",
    "Next question  (Enter)":
        "Następne pytanie  (Enter)",
    "Finish review":
        "Zakończ sprawdzanie",
    "No tile in the recording could be read. Check that the capture shows the inventory screen and that the names are legible in it.":
        "Nie udało się odczytać żadnego kafelka w nagraniu. Sprawdź, czy nagranie pokazuje ekran ekwipunku i czy nazwy są na nim czytelne.",
    "Nothing was recognised. {reason}":
        "Nic nie rozpoznano. {reason}",
    "{sure} tile(s) read without a question, {asked} across {readings} reading(s) to answer. Every tile is in this list.":
        "Kafelki odczytane bez pytań: {sure}. Do odpowiedzi: {asked} (odczyty: {readings}). Na tej liście jest każdy kafelek.",
    "ignored":
        "pominięte",
    "{left} question(s) left  ·  {rows} row(s) shown":
        "Pozostałe pytania: {left}  ·  pokazane wiersze: {rows}",
    "Every question answered  ·  {rows} row(s) shown":
        "Na wszystkie pytania odpowiedziano  ·  pokazane wiersze: {rows}",
    "Choose again":
        "Wybierz ponownie",
    "Review anyway":
        "Sprawdź mimo to",
    "Discard this import?":
        "Odrzucić ten import?",
    "The scan and every decision made in the review will be thrown away. Nothing has been written to the database.":
        "Skan i wszystkie decyzje ze sprawdzania zostaną wyrzucone. Do bazy nic nie zapisano.",
    "Unreviewed readings":
        "Niesprawdzone odczyty",
    "This capture showed the following counts. Applying replaces the recorded count for each checked row with what was seen.":
        "To nagranie pokazało poniższe liczby. Zastosowanie zastępuje zapisaną liczbę w każdym zaznaczonym wierszu tym, co widziano.",
    "Apply":
        "Zastosuj",
    "Kind":
        "Rodzaj",
    "Name":
        "Nazwa",
    "Currently recorded":
        "Obecnie zapisane",
    "Write this":
        "Zapisz to",
    "Write to database":
        "Zapisz do bazy",
    "Some typed names matched nothing":
        "Niektóre wpisane nazwy do niczego nie pasują",
    "These were typed by hand but do not match anything in the database, so they cannot be written:\n\n  {names}\n\nGo back and correct them, or leave them — everything else on this page is unaffected.":
        "Te nazwy wpisano ręcznie, ale nie pasują do niczego w bazie, więc nie można ich zapisać:\n\n  {names}\n\nWróć i popraw je albo zostaw — reszty tej strony to nie dotyczy.",
    "{kind}, gone?{source}":
        "{kind}, zniknęło?{source}",
    "{kind}, built":
        "{kind}, zbudowane",
    "not mastered":
        "nieopanowane",
    "rank 30 seen":
        "widziano rangę 30",
    "Type a different number if the scan miscounted.":
        "Wpisz inną liczbę, jeśli skan źle policzył.",
    "{lowered} row(s) at the top would write 0 or less than is recorded ({gone} gone?, {built} built). Look at those first.":
        "Wiersze na górze, które zapisałyby 0 lub mniej niż zapisano: {lowered} (zniknęło?: {gone}, zbudowane: {built}). Najpierw przejrzyj je.",
    "Rows marked \"gone?\" were recorded before and are absent from this capture. They are proposed as 0 and left unchecked: absence is weaker evidence than presence, since a category you did not capture looks exactly like one you sold. A part being built in the foundry is missing from every capture too: if you know it is there, leave the row unchecked. Rows from your own hand entries or relic picks are marked.":
        "Wiersze oznaczone „zniknęło?” były zapisane wcześniej, a w tym nagraniu ich nie ma. Są proponowane jako 0 i niezaznaczone: brak to słabszy dowód niż obecność, bo nienagrana kategoria wygląda tak samo jak sprzedana. Część budowana w Warsztacie też znika z każdego nagrania: jeśli wiesz, że tam jest, zostaw wiersz niezaznaczony. Wiersze z Twoich ręcznych wpisów i wyborów z reliktów są oznaczone.",
    " (by hand)":
        " (ręcznie)",
    " (picked)":
        " (wybór)",
    " (test)":
        " (test)",
    " (profile)":
        " (profil)",
    "{category} parts":
        "części ({category})",
    "built {category} items":
        "zbudowane przedmioty ({category})",
    "Too few tiles to judge: {groups}. Nothing there is proposed as gone.":
        "Za mało kafelków, by ocenić: {groups}. Nic stamtąd nie jest proponowane jako zniknięte.",
    "{missing} of {total} recorded {group} are absent from this capture. If the recording did not reach the end of the tab, leave them unticked.":
        "Brak w tym nagraniu: {missing} z {total} zapisanych ({group}). Jeśli nagranie nie doszło do końca zakładki, zostaw je niezaznaczone.",
    "{missing} of {total} recorded {group} ({share}) are absent from this capture — too many to be sales, so they are left alone. Capture that tab again if they really are gone.":
        "Brak w tym nagraniu: {missing} z {total} zapisanych ({group}, {share}) — to za dużo na sprzedaż, więc zostają bez zmian. Jeśli naprawdę zniknęły, nagraj tę zakładkę ponownie.",
    "Import applied":
        "Import zastosowany",
    "Wrote {written} record(s), {moved} of them a change.\n\nRecorded as import #{journal}. The Import page lists it with what it moved, and can take it back.":
        "Zapisane wpisy: {written}, w tym zmiany: {moved}.\n\nZapisano jako import #{journal}. Strona Import pokazuje, co zmienił, i może go cofnąć.",
    "set mastered":
        "zestaw opanowany",
    "Its recipe asks for {needed}, but the set is built and nothing else is built from it":
        "Receptura wymaga {needed}, ale zestaw jest zbudowany i nic innego się z tego nie buduje",
    "Its recipe asks for {needed}, but the set is mastered and nothing else is built from it":
        "Receptura wymaga {needed}, ale zestaw jest opanowany i nic innego się z tego nie buduje",
    "Its recipe asks for {needed}":
        "Receptura wymaga {needed}",
    "Inventory":
        "Ekwipunek",
    "Progress":
        "Postęp",
    "Duplicates":
        "Duplikaty",
    "Add and correct":
        "Dodaj i popraw",
    "Nothing tracked has parts or a finished copy recorded yet. Use Collection → Add and correct, or import a recording on the Import page.":
        "Żaden śledzony przedmiot nie ma jeszcze zapisanych części ani gotowego egzemplarza. Użyj Kolekcja → Dodaj i popraw albo zaimportuj nagranie na stronie Import.",
    "Parts held":
        "Posiadane części",
    "Built":
        "Zbudowane",
    "Double-click a row to see what the set still needs, or click a heading to reorder the list.":
        "Dwukrotne kliknięcie wiersza pokazuje, czego zestawowi brakuje, a kliknięcie nagłówka sortuje listę.",
    "These numbers were read by an older version":
        "Te liczby odczytała starsza wersja",
    "Stack counts in particular: a fixed piece of tile artwork used to be read as a count on things that do not stack, so a Warframe can appear here four times over. Re-import the recording to replace them — nothing else needs doing.":
        "Zwłaszcza liczby w stosach: stały fragment grafiki kafelka bywał czytany jako liczba przy rzeczach, które się nie stosują w stosy, więc Warframe może tu występować 4 razy. Zaimportuj nagranie ponownie, aby je zastąpić — nic więcej nie trzeba.",
    "sets complete":
        "zestawy kompletne",
    "sets partial":
        "zestawy częściowe",
    "copies built":
        "zbudowane egzemplarze",
    "items touched":
        "zapisane przedmioty",
    "Nothing recorded yet":
        "Nic jeszcze nie zapisano",
    "The inventory only knows what you tell it. The game shows what is in your pockets and never what you have already built, so a part you spent looks the same as one you never had. There are two ways to fill it in:\n\n1. Add entries by hand under Collection → Add and correct — quick for a handful of items you already know you have or have built.\n\n2. Record a screen capture of your inventory and read it in on the Import page — the way to capture everything at once, including duplicates and quantities.\n\nAn empty list here is not a bug: it means nothing has been recorded, not that you own nothing.":
        "Ekwipunek wie tylko to, co mu podasz. Gra pokazuje, co masz w kieszeni, a nigdy tego, co już zbudowano, więc zużyta część wygląda jak ta, której nigdy nie było. Można go uzupełnić na 2 sposoby:\n\n1. Dodaj wpisy ręcznie w Kolekcja → Dodaj i popraw — szybko dla kilku przedmiotów, o których wiesz, że je masz lub masz zbudowane.\n\n2. Nagraj ekran z ekwipunkiem i wczytaj nagranie na stronie Import — tak zapiszesz wszystko naraz, łącznie z duplikatami i liczbami.\n\nPusta lista to nie błąd: oznacza, że nic nie zapisano, a nie, że niczego nie masz.",
    "Parts free to trade — extras worth ducats":
        "Części do handlu — nadwyżki warte dukaty",
    "Duplicate built items — check before you sell":
        "Podwójnie zbudowane przedmioty — sprawdź przed sprzedażą",
    "No part is held beyond what its set needs.":
        "Żadnej części nie ma więcej, niż potrzebuje jej zestaw.",
    "You have":
        "Masz",
    "Kept back":
        "Zatrzymane",
    "Spare":
        "Zbędne",
    "Why":
        "Dlaczego",
    "Ducats each":
        "Dukaty/szt.",
    "Sellable value":
        "Razem",
    "No duplicate built items recorded yet.":
        "Nie zapisano jeszcze podwójnie zbudowanych przedmiotów.",
    "{name} (needs {needed}x)":
        "{name} (potrzeba {needed}x)",
    "still needed for {names} — do not sell blindly":
        "wciąż potrzebne do: {names} — nie sprzedawaj na ślepo",
    "not needed elsewhere — safe ducat fodder":
        "niepotrzebne gdzie indziej — bezpieczne na dukaty",
    "Verdict":
        "Werdykt",
    "Add or update an entry":
        "Dodaj lub zmień wpis",
    "Name, e.g. {part} or {relic}": "Nazwa, np. {part} lub {relic}",
    "How many you hold in total, not how many to add":
        "Ile masz łącznie, a nie ile dodać",
    "How many you hold at this rank, not how many to add":
        "Ile masz na tej randze, a nie ile dodać",
    "Save as:":
        "Zapisz jako:",
    "Choose...":
        "Wybierz...",
    "Built item":
        "Zbudowany przedmiot",
    "Type a part, a finished item or a relic; the form works out which. The number is the new total, not an addition: found a third Lith Q3 and holding two, enter 3. A count of 0 removes the entry. Built items are worth entering: the game cannot show you what you have already spent parts on. A relic without a refinement in brackets is taken as {intact} — write it as it reads on the tile, e.g. {relic}.":
        "Wpisz część, gotowy przedmiot albo relikt; formularz sam rozpozna, co to jest. Liczba to nowy stan, a nie dodatek: jeśli trafił się trzeci Lith Q3, a były 2, wpisz 3. Liczba 0 usuwa wpis. Zbudowane przedmioty warto wpisać: gra nie pokaże, na co zużyto części. Relikt bez rafinacji w nawiasie liczy się jako {intact} — wpisz go tak, jak jest na kafelku, np. {relic}.",
    "Mastery":
        "Mistrzostwo",
    "Item, e.g. Rhino Prime":
        "Przedmiot, np. Rhino Prime",
    "Mastery is kept when an item is sold, so an import can set this but never take it back. Anything levelled and sold before the first scan has to be entered here.":
        "Mistrzostwo zostaje po sprzedaży przedmiotu, więc import może je ustawić, ale nigdy cofnąć. Wszystko, co wylevelowano i sprzedano przed pierwszym skanem, trzeba wpisać tutaj.",
    "Mastery for items you levelled and sold is imported from your Warframe profile — on the Import page.":
        "Mistrzostwo za przedmioty wylevelowane i sprzedane importuje się z profilu Warframe — na stronie Import.",
    "Recorded by source":
        "Zapisane według źródła",
    "Remove everything from this source":
        "Usuń wszystko z tego źródła",
    "Backup":
        "Kopia zapasowa",
    "Save a backup...":
        "Zapisz kopię zapasową...",
    "Restore from a backup...":
        "Przywróć z kopii...",
    "Save the inventory":
        "Zapisz ekwipunek",
    "Backup (*.json);;All files (*)":
        "Kopia zapasowa (*.json);;Wszystkie pliki (*)",
    "Could not write it: {error}":
        "Nie udało się zapisać: {error}",
    "A backup written by this tool":
        "Kopia zapasowa tego programu",
    "at an unknown time":
        "w nieznanym czasie",
    "Nothing was restored. {reason}":
        "Nic nie przywrócono. {reason}",
    "No item called {name}.":
        "Brak przedmiotu o nazwie {name}.",
    "{name} is now mastered.":
        "{name}: teraz opanowane.",
    "{name} is now not mastered.":
        "{name}: teraz nieopanowane.",
    "{done} of {total} tracked items.":
        "Opanowane: {done} z {total} śledzonych przedmiotów.",
    ("kind", "part"):
        "część",
    ("kind", "built item"):
        "zbudowany przedmiot",
    ("kind", "relic"):
        "relikt",
    "{name} is not counted: Forma, Kuva and the like are not inventory.":
        "{name}: nie jest liczone. Forma, Kuva i tym podobne nie należą do ekwipunku.",
    "Did you mean: {names}?":
        "Czy chodziło o: {names}?",
    "Enter a name first.":
        "Najpierw wpisz nazwę.",
    "{name} is both a part and a built item. Choose which one under Save as.":
        "{name} to zarówno część, jak i zbudowany przedmiot. Wybierz w polu Zapisz jako, o co chodzi.",
    "Nothing called {name}.":
        "Nic o nazwie {name}.",
    "{label}: built x{count}":
        "{label}: zbudowane x{count}",
    "On record: {label} ({kind}) — {held}. Save writes the number on the right, so use the arrow to add one.":
        'Masz: {label} ({kind}) — {held}. Zapisz wpisuje liczbę po prawej, więc strzałką można dodać 1.',
    "Removed":
        "Usunięto",
    "Nothing recorded yet.":
        "Nic jeszcze nie zapisano.",
    "read from a recording":
        "odczytane z nagrania",
    "from your Warframe profile":
        "z profilu Warframe",
    "recorded after a relic run":
        "zapisane po misji z reliktem",
    "entered by hand":
        "wpisane ręcznie",
    "restored by an undo":
        "przywrócone przez cofnięcie",
    "written by the self-test":
        "zapisane przez autotest",
    "Spare parts — {total} ducats from {copies} part(s) of {kinds} kind(s)":
        "Zbędne części — dukaty: {total}, części: {copies}, rodzaje: {kinds}",
    "{total} part(s) across {rows} kind(s) — {where}":
        "Części: {total}, rodzaje: {rows} — {where}",
    "{total} built item(s) across {rows} kind(s) — {where}":
        "Zbudowane przedmioty: {total}, rodzaje: {rows} — {where}",
    "{rows} item(s) marked as mastered, none held — {where}":
        "Przedmioty oznaczone jako opanowane, bez egzemplarza: {rows} — {where}",
    "Unticked readings are not written":
        "Niezaznaczone odczyty nie są zapisywane",
    "How many of these you actually have":
        "Ile ich naprawdę masz",
    "Wrong?":
        "Błąd?",
    "Show the alternatives for this reading":
        "Pokaż inne propozycje dla tego odczytu",
    "read \"{reading}\"":
        "odczytano „{reading}”",
    "What past imports wrote":
        "Co zapisały wcześniejsze importy",
    "Take this import back":
        "Cofnij ten import",
    "Read as":
        "Odczytano jako",
    "Was":
        "Było",
    "Now":
        "Jest",
    "Change":
        "Zmiana",
    "#{id}  ·  {time}  ·  {changed} change(s) of {rows}":
        "#{id}  ·  {time}  ·  zmiany: {changed} z {rows}",
    "(taken back)":
        "(cofnięty)",
    "{tiles} tile(s) read, {questions} needed review. From {source}.":
        "Odczytane kafelki: {tiles}, do sprawdzenia: {questions}. Źródło: {source}.",
    "Take import #{id} back?":
        "Cofnąć import #{id}?",
    "Import taken back":
        "Import cofnięty",
    "read as \"{reading}\"":
        "odczytano jako „{reading}”",
    "\"{reading}\"":
        "„{reading}”",
    "Ignore — this tile is not a second one":
        "Pomiń — ten kafelek to nie drugi egzemplarz",
    "Ignore — not a tracked item":
        "Pomiń — nieśledzony przedmiot",
    "Manual:":
        "Ręcznie:",
    "a name — a relic may carry its refinement, e.g. {relic}":
        "nazwa — relikt może mieć rafinację, np. {relic}",
    "How many:":
        "Ile:",
    "How many of this you actually have":
        "Ile tego naprawdę masz",
    "matches a known item":
        "pasuje do znanego przedmiotu",
    "will be written as “{name}”":
        "zostanie zapisane jako „{name}”",
    "no such name — did you mean “{name}”?":
        "nie ma takiej nazwy — czy chodziło o „{name}”?",
    "no such name — this will not be written":
        "nie ma takiej nazwy — to nie zostanie zapisane",
    "Click to see where this came from":
        "Kliknij, aby zobaczyć źródło",
    "Click to see this tile full size":
        "Kliknij, aby zobaczyć kafelek w pełnym rozmiarze",
    "Where this came from":
        "Skąd to pochodzi",
    "Close  (Esc)":
        "Zamknij  (Esc)",
    ("kind", "item"):
        "przedmiot",
    ("kind", "mastery"):
        "Mistrzostwo",
    ("category", "warframe"):
        "Warframe",
    ("category", "primary"):
        "Broń główna",
    ("category", "secondary"):
        "Broń boczna",
    ("category", "melee"):
        "Broń biała",
    ("category", "archwing"):
        "Archwing",
    ("category", "archgun"):
        "Archgun",
    ("category", "archmelee"):
        "Archmelee",
    ("category", "necramech"):
        "Necramech",
    ("category", "companion"):
        "Towarzysz",
    ("category", "companion_weapon"):
        "Broń Towarzysza",
    ("category", "beast"):
        "Bestia",
    ("category", "amp"):
        "Amp",
    ("category", "weapon"):
        "Broń",
    ("category", "special"):
        "Specjalne",
    ("category", "other"):
        "Inne",
    ("category", "component_only"):
        "tylko komponent",
    ("category", "reward_other"):
        "inna nagroda",
    ("category", "unknown"):
        "nieznane",
    "the {language} names of the game are not downloaded yet: update the game data, then read the recording again":
        "nazwy z gry (język: {language}) nie są jeszcze pobrane: zaktualizuj dane gry, a potem odczytaj nagranie ponownie",
    "the {language} names of the things that are not tracked are missing: update the game data, or they may be read as tracked ones":
        "brakuje nazw (język: {language}) rzeczy, które nie są śledzone: zaktualizuj dane gry, inaczej mogą być czytane jako śledzone",
    "{file} is {width}x{height} pixels, more than the limit of {limit} ([inventory] max_image_pixels in the config).":
        "{file} ma {width}x{height} pikseli, więcej niż limit {limit} ([inventory] max_image_pixels w konfiguracji).",
    "{file} is too large: {error}":
        "{file} jest za duży: {error}",
    "column fit too weak (score {score}) — is this an inventory recording?":
        "zbyt słabe dopasowanie kolumn (wynik {score}) — czy to nagranie ekwipunku?",
    "too few populated rows to estimate the row pitch":
        "za mało zapełnionych wierszy, żeby oszacować rozstaw wierszy",
    "row fit weak (score {score})":
        "słabe dopasowanie wierszy (wynik {score})",
    ("scan stage", "re-reading names"):
        "ponowny odczyt nazw",
    ("scan stage", "checking repeats"):
        "sprawdzanie powtórek",
    ("scan stage", "reading stack counts"):
        "odczyt liczb w stosach",
    ("scan stage", "reading"):
        "odczyt",
    "cancelled":
        "anulowano",
    "{stage} {done}, estimating...":
        "{stage} {done}, szacowanie...",
    "{minutes}:{seconds} left":
        "zostało {minutes}:{seconds}",
    "{seconds}s left":
        "zostało {seconds}s",
    "{stage} {percent}  ({done}/{total}, {words} words, {left})":
        "{stage} {percent}  ({done}/{total}, słowa: {words}, {left})",
    "this tile's own name reads \"{own}\", which is longer than \"{page}\" — the picture says which":
        "własna nazwa tego kafelka to „{own}”, dłuższa niż „{page}” — rozstrzyga obraz",
    "the tile reads as the blueprint of {name}, not the built item — the picture says which":
        "kafelek czyta się jako schemat ({name}), nie zbudowany przedmiot — rozstrzyga obraz",
    "no rank was read under the name, so this may be the blueprint of {name} — the picture says which":
        "pod nazwą nie odczytano rangi, więc to może być schemat ({name}) — rozstrzyga obraz",
    "this tile's own name reads \"{own}\", the page pass read \"{page}\" — the picture says which":
        "własna nazwa tego kafelka to „{own}”, a odczyt całej strony dał „{page}” — rozstrzyga obraz",
    "the stack count read differently in different frames ({counts}) — {value} is what most of them said":
        "liczba w stosie została w różnych klatkach odczytana różnie ({counts}) — większość mówiła {value}",
    "{name} has a Prime version, and a reading that lost the word would look exactly like this":
        "{name} ma wersję Prime, a odczyt, który zgubił to słowo, wyglądałby właśnie tak",
    "the reading does not clearly carry the word {word}":
        "w odczycie nie widać wyraźnie słowa {word}",
    "folder: {videos} recording(s) and {pictures} screenshot(s)":
        "folder: nagrania: {videos}, zrzuty ekranu: {pictures}",
    ("scan stage", "sampling"):
        "próbkowanie",
    "cancelled after {frames} frames — the partial result is still usable":
        "anulowano po {frames} klatkach — częściowy wynik nadal się nadaje",
    "this import shows the tab {tab}, which lists the whole inventory: record one tab at a time instead":
        "ten import pokazuje zakładkę {tab}, która wymienia cały ekwipunek: lepiej nagrywać po 1 zakładce",
    "tile grid remembered from an earlier scan: {rows}px rows, {columns}px columns":
        "siatka kafelków zapamiętana z wcześniejszego skanu: wiersze {rows}px, kolumny {columns}px",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s) (spread {spread}px)":
        "siatka kafelków zmierzona na obrazie: wiersze {rows}px, kolumny {columns}px, klatki: {frames} (rozrzut {spread}px)",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s)":
        "siatka kafelków zmierzona na obrazie: wiersze {rows}px, kolumny {columns}px, klatki: {frames}",
    ("scan stage", "sweeping the grid"):
        "przeszukiwanie siatki",

    # -- collection, ducats, rivens, trading, item window, market -----------
    "Everything recorded: what is held, what each set needs, and what drops it.":
        "Wszystko, co zapisane: co masz, czego potrzebuje każdy zestaw i skąd to wypada.",
    "Items":
        "Przedmioty",
    "Relics":
        "Relikty",
    "Everything you can hand to the kiosk without costing a set a piece. Checked against every recipe first.":
        "Wszystko, co można oddać w kiosku bez zabierania części jakiemuś zestawowi. Najpierw sprawdzone z każdą recepturą.",
    "{item} (needs {count}x)":
        "{item} (potrzeba {count}x)",
    "{ducats} in spare parts":
        "{ducats} w zbędnych częściach",
    "{ducats} in mastered sets":
        "{ducats} w opanowanych zestawach",
    "Nothing spare on the shelf.":
        "W zapasach nic zbędnego.",
    "{ducats} of those ducats sit in pieces that also form whole mastered sets below. Trade the parts or sell the set — not both, so they count once here.":
        "Dukaty z tych części, które tworzą też całe opanowane zestawy poniżej: {ducats}. Wymień części albo sprzedaj zestaw — nie oba naraz, więc tutaj liczą się tylko raz.",
    "Copies a set no longer has a claim on. A recipe holds its count back while the set is still worth building; once its mastery is banked, the whole holding is surplus — unless the item is itself a piece of something not yet mastered, which keeps its own pieces on the shelf.":
        "Egzemplarze, do których żaden zestaw nie ma już prawa. Receptura zatrzymuje swoją liczbę, dopóki warto budować zestaw; gdy Mistrzostwo jest już zdobyte, całość jest nadwyżką — chyba że przedmiot sam jest częścią czegoś jeszcze nieopanowanego, wtedy jego części zostają w zapasach.",
    "Spare part":
        "Zbędna część",
    "Each":
        "Za szt.",
    "Total":
        "Razem",
    "Click a part to see its set, a heading to reorder, or the last column once it has left the shelf":
        "Kliknij część, aby zobaczyć jej zestaw, nagłówek, aby posortować, albo ostatnią kolumnę, gdy części już nie ma",
    "{held} held, {kept} kept back for the recipe":
        "posiadane: {held}, zatrzymane dla receptury: {kept}",
    "The set is complete and mastered — it is offered whole further down as well, and it is worth more to a player than to the kiosk":
        "Zestaw jest kompletny i opanowany — niżej występuje też w całości, a dla gracza jest wart więcej niż w kiosku",
    "Its set is built, and a built item is not traded, so nothing is kept back. Mastery comes from levelling the one you built.":
        "Zestaw jest zbudowany, a zbudowanych przedmiotów się nie sprzedaje, więc nic nie jest zatrzymane. Mistrzostwo daje levelowanie tego zbudowanego.",
    "Its set is mastered, so nothing is kept back. Check you will not want to build one for its own sake.":
        "Zestaw jest opanowany, więc nic nie jest zatrzymane. Sprawdź, czy nie chcesz go zbudować dla siebie.",
    "No mastered set is sitting complete on the shelf.":
        "Żaden opanowany zestaw nie leży kompletny w zapasach.",
    "Click a set to see it, a heading to reorder, or the last column once it has left the shelf":
        "Kliknij zestaw, aby go zobaczyć, nagłówek, aby posortować, albo ostatnią kolumnę, gdy zestawu już nie ma",
    "Built more than once — {count}":
        "Zbudowane więcej niż raz — {count}",
    "Finished items you hold several of. Whether one is spare depends on what else eats it, which is the column on the right.":
        "Gotowe przedmioty, których masz po kilka. Czy któryś jest zbędny, zależy od tego, co jeszcze go zużywa; to pokazuje kolumna po prawej.",
    "Click an item to see it, a heading to reorder, or the last column once one has left the shelf":
        "Kliknij przedmiot, aby go zobaczyć, nagłówek, aby posortować, albo ostatnią kolumnę, gdy któregoś już nie ma",
    "Nothing is kept back: its set is already built, and a built item is not traded. Building another would earn no mastery.":
        "Nic nie jest zatrzymane: zestaw jest już zbudowany, a zbudowanych przedmiotów się nie sprzedaje. Kolejna budowa nie dałaby Mistrzostwa.",
    "Nothing is kept back: its set is already mastered, so the recipe has no further claim. Building one again would mean farming the pieces afresh.":
        "Nic nie jest zatrzymane: zestaw jest już opanowany, więc receptura nie ma do niego prawa. Ponowna budowa oznaczałaby farmienie części od nowa.",
    "Nothing is kept back — this is the whole holding.":
        "Nic nie jest zatrzymane — to cały stan.",
    "It’s gone":
        "Nie ma już",
    "Gone?":
        "Nie ma?",
    "Careful: {names} is built out of this. Selling one may cost you that set.":
        "Uwaga: z tego buduje się {names}. Sprzedaż może kosztować Cię ten zestaw.",
    "Mastery is kept.":
        "Mistrzostwo zostaje.",
    "No pieces of this set are recorded, so there is nothing to take off the shelf.":
        "Nie zapisano części tego zestawu, więc nie ma czego zdjąć z zapasów.",
    "These come off the shelf:\n\n{listing}\n\nMastery is kept — the points were banked at rank 30.":
        "Z zapasów schodzą:\n\n{listing}\n\nMistrzostwo zostaje — punkty przyznano przy randze 30.",
    "(bid {price}p)":
        "(oferta {price}p)",
    "Search items...":
        "Szukaj przedmiotów...",
    "Mastered":
        "Opanowane",
    "Not mastered":
        "Nieopanowane",
    "Select an item to see its set composition, ducat values and which relics drop each piece.":
        "Wybierz przedmiot, aby zobaczyć skład zestawu, wartości w dukatach i relikty z każdą częścią.",
    "{name}   built":
        "{name}   zbudowane",
    "No matches.":
        "Brak trafień.",
    "No set pieces recorded for this item — it may be built from a blueprint and raw materials only.":
        "Dla tego przedmiotu nie zapisano części zestawu — być może powstaje tylko ze schematu i surowców.",
    "Needed":
        "Potrzebne",
    "{held}  (need {count} more)":
        "{held}  (brakuje {count})",
    "Relics dropping {name}":
        "Relikty dające: {name}",
    "No relic data.":
        "Brak danych o reliktach.",
    "{relic}   ·   you hold {held}":
        "{relic}   ·   masz {held}",
    "{relic}   ·   none held":
        "{relic}   ·   brak w zapasach",
    "Search relics, e.g. Axi H3...":
        "Szukaj reliktów, np. Axi H3...",
    "Select a relic to see what it drops and whether it is vaulted.":
        "Wybierz relikt, aby zobaczyć, co daje i czy jest w Skarbcu.",
    "(vaulted)":
        "(w Skarbcu)",
    "({count} different relics share this name)":
        "(liczba różnych reliktów o tej nazwie: {count})",
    "VAULTED":
        "W SKARBCU",
    "{share} of sources vaulted":
        "{share} źródeł w Skarbcu",
    "Library":
        "Biblioteka",
    "What rivens for a weapon actually trade for — DE's weekly numbers for PC, real trades rather than listings. The roll dominates any single price; these are ballpark figures.":
        "Za ile naprawdę handluje się Rivenami do danej broni — tygodniowe liczby DE dla PC, faktyczne transakcje, nie ogłoszenia. O cenie decyduje przede wszystkim rzut; to wartości orientacyjne.",
    "This week could not be fetched: {error}":
        "Nie udało się pobrać tego tygodnia: {error}",
    "The week's riven prices could not be fetched: {error}\n\nThe next attempt happens on the next program start. The data changes once a week, so nothing is missed by waiting.":
        "Nie udało się pobrać cen Rivenów z tego tygodnia: {error}\n\nKolejna próba nastąpi przy następnym starcie programu. Dane zmieniają się raz w tygodniu, więc czekając nic nie tracisz.",
    "Reading the week…":
        "Odczytywanie tygodnia…",
    "No data yet — the first successful weekly fetch fills this page.":
        "Nie ma jeszcze danych — pierwsze udane pobranie tygodnia wypełni tę stronę.",
    "Weapons":
        "Broń",
    "The stored weeks hold no weapon rows.":
        "W zapisanych tygodniach nie ma wierszy z bronią.",
    "Filter by weapon name":
        "Filtruj po nazwie broni",
    "Every type":
        "Każdy rodzaj",
    "Weapon":
        "Broń",
    "Type":
        "Rodzaj",
    "Median unrolled":
        "Mediana bez rzutów",
    "Median rolled":
        "Mediana z rzutami",
    "Max rolled":
        "Maks. z rzutami",
    "Trades":
        "Transakcje",
    "Click a weapon for its week-by-week history, or a heading to reorder the list":
        "Kliknij broń, aby zobaczyć historię tydzień po tygodniu, albo nagłówek, aby posortować listę",
    "Faint rows have two trades or fewer on record — a rumour, not a price. Trades reads week / all stored weeks.":
        "Blade wiersze mają najwyżej 2 zapisane transakcje — to plotka, nie cena. Transakcje to: ten tydzień / wszystkie zapisane tygodnie.",
    "Weapons — {shown} of {total}":
        "Broń — {shown} z {total}",
    "Weapons — {total}":
        "Broń — {total}",
    "Veiled":
        "Zawoalowane",
    "What an unopened riven of each type went for this week — the baseline under every unveiled number above.":
        "Za ile poszedł w tym tygodniu nieotwarty Riven każdego rodzaju — dolny poziom pod wszystkimi liczbami powyżej.",
    "Avg":
        "Śr.",
    "Median":
        "Mediana",
    "Min–Max":
        "Min.–maks.",
    "{type} riven  ·  history grows locally — a week the tool never saw stays a gap":
        "Riven: {type}  ·  historia rośnie lokalnie — tydzień, którego program nie widział, zostaje luką",
    "Week":
        "Tydzień",
    "Trades unrolled":
        "Transakcje bez rzutów",
    "Avg rolled":
        "Śr. z rzutami",
    "Min–Max rolled":
        "Min.–maks. z rzutami",
    "Stddev rolled":
        "Odch. z rzutami",
    "Trades rolled":
        "Transakcje z rzutami",
    "Jan":
        "sty",
    "Feb":
        "lut",
    "Mar":
        "mar",
    "Apr":
        "kwi",
    ("month", "May"):
        "maj",
    "Jun":
        "cze",
    "Jul":
        "lip",
    "Aug":
        "sie",
    "Sep":
        "wrz",
    "Oct":
        "paź",
    "Nov":
        "lis",
    "Dec":
        "gru",
    "{month} {day}":
        "{day} {month}",
    "Prime sets you are missing parts of, as a message for the trading chat.":
        "Zestawy Prime, w których brakuje Ci części, jako wiadomość na czat handlowy.",
    "Prime parts no set of yours needs, as a message for the trading chat.":
        "Części Prime, których nie potrzebuje żaden Twój zestaw, jako wiadomość na czat handlowy.",
    "Sets missing at most":
        "Zestawy z brakami do",
    "parts (0 = no limit)":
        "części (0 = bez limitu)",
    "Cheapest seller asks at most":
        "Najtańszy sprzedawca chce najwyżej",
    "platinum (0 = no limit)":
        "Platyny (0 = bez limitu)",
    "Only sets I have not mastered":
        "Tylko nieopanowane zestawy",
    "Vaulted only":
        "Tylko w Skarbcu",
    "Include parts without a price":
        "Uwzględnij części bez ceny",
    "Trade for":
        "Wymiana za",
    "Message":
        "Wiadomość",
    "Copy message":
        "Kopiuj wiadomość",
    "Save as CSV...":
        "Zapisz jako CSV...",
    "Save as HTML...":
        "Zapisz jako HTML...",
    "Open in browser":
        "Otwórz w przeglądarce",
    "Save as CSV opens in a spreadsheet; Save as HTML makes a page to look at, print or send. Open in browser writes that page to {path}, replacing it each time.":
        "Zapisz jako CSV daje plik do arkusza kalkulacyjnego; Zapisz jako HTML tworzy stronę do oglądania, druku lub wysłania. Otwórz w przeglądarce zapisuje tę stronę w {path}, za każdym razem ją zastępując.",
    "Could not save the setting: {error}":
        "Nie udało się zapisać ustawienia: {error}",
    "Stock last changed: {stock}. Mastery last imported: {mastery}. Import first if either is old.":
        "Zapasy ostatnio zmienione: {stock}. Mistrzostwo ostatnio importowane: {mastery}. Jeśli któreś jest stare, najpierw zaimportuj.",
    "never recorded":
        "nigdy",
    "not recorded yet":
        "jeszcze nie",
    "Got one":
        "Mam 1",
    "No part matches the filters.":
        "Żadna część nie pasuje do filtrów.",
    "Count":
        "Liczba",
    "Needs":
        "Potrzeba",
    "Got it?":
        "Masz już?",
    "Nothing to copy: no part matches the filters.":
        "Nie ma czego kopiować: żadna część nie pasuje do filtrów.",
    "Click an item to see its set, a heading to reorder, or the last column once it is booked":
        "Kliknij przedmiot, aby zobaczyć jego zestaw, nagłówek, aby posortować, albo ostatnią kolumnę, aby go zaksięgować",
    "{price}p · {age}":
        "{price}p · {age}",
    "Could not write {path}: {error}":
        "Nie udało się zapisać {path}: {error}",
    "Save the list as CSV":
        "Zapisz listę jako CSV",
    "CSV (*.csv);;All files (*)":
        "CSV (*.csv);;Wszystkie pliki (*)",
    "Save the list as a web page":
        "Zapisz listę jako stronę WWW",
    "Web page (*.html);;All files (*)":
        "Strona WWW (*.html);;Wszystkie pliki (*)",
    "Saved the page to {path}.":
        "Zapisano stronę w {path}.",
    "Opened {path}":
        "Otwarto {path}",
    "Copied ({count} characters). Paste it into the chat.":
        "Skopiowano (znaków: {count}). Wklej na czat.",
    "Copied":
        "Skopiowano",
    "{date} ({age})":
        "{date} ({age})",
    "Piece":
        "Część",
    "needs {pieces}":
        "potrzeba: {pieces}",
    "{need}   (+{count} spare)":
        "{need}   (+{count} zbędne)",
    "Every piece is here — this set can be built.":
        "Wszystkie części są — ten zestaw można zbudować.",
    "Relics that drop the missing pieces. \"Held\" counts what is in your inventory, at the refinement it is stored at — a relic you own is a relic you can open whether or not it still drops.":
        "Relikty z brakującymi częściami. „Posiadane” liczy to, co jest w Twoim ekwipunku, z zapisaną rafinacją — posiadany relikt można otworzyć bez względu na to, czy nadal wypada.",
    "Double-click a relic to see everything it drops":
        "Dwukrotne kliknięcie reliktu pokazuje wszystko, co daje",
    "{held} of {total} pieces held":
        "posiadane części: {held} z {total}",
    "built x{count}":
        "zbudowane x{count}",
    "{count} (1 kept)":
        "{count} (1 zatrzymane)",
    "0 (1 to keep)":
        "0 (1 do zatrzymania)",
    ("list", "and"):
        "i",
    "Keep one {item} for myself, not for crafting {parents}":
        "Zachowaj 1x {item} dla siebie, nie na budowę: {parents}",
    "With the box ticked the tool counts one {item} more than {parents} needs, and holds that many sets of pieces back.":
        "Po zaznaczeniu program liczy o 1x {item} więcej, niż potrzeba na: {parents}, i zatrzymuje tyle kompletów części.",
    "Keep one {item} for myself, not for crafting the items built from it":
        "Zachowaj 1x {item} dla siebie, nie na budowę przedmiotów, które z tego powstają",
    "With the box ticked the tool counts one {item} more than the items built from it needs, and holds that many sets of pieces back.":
        "Po zaznaczeniu program liczy o 1x {item} więcej, niż potrzebują przedmioty z tego budowane, i zatrzymuje tyle kompletów części.",
    "No price here is newer than {age}.":
        "Żadna cena tutaj nie jest nowsza niż {age}.",
    "Refreshing is paused: warframe.market refused a request less than {age} ago.":
        "Aktualizowanie wstrzymane: warframe.market odmówił zapytania mniej niż {age} temu.",
    "{count} request(s) at two a second — about {seconds} second(s).":
        "Zapytania: {count}, po 2 na sekundę — około {seconds} s.",
    "Look up platinum prices ({count})":
        "Sprawdź ceny w Platynie ({count})",
    "Platinum prices are current":
        "Ceny w Platynie są aktualne",
    "{cost} Prices fetched in the last {age} are not asked again, except {count} that an older version of the tracker stored.":
        "{cost} Ceny pobrane w ciągu ostatnich {age} nie są pobierane ponownie, oprócz zapisanych przez starszą wersję programu ({count}).",
    "{cost} Prices fetched in the last {age} are not asked again.":
        "{cost} Ceny pobrane w ciągu ostatnich {age} nie są pobierane ponownie.",
    "Refresh all prices ({count})":
        "Odśwież wszystkie ceny ({count})",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone, except {count} that an older version of the tracker stored.":
        "{cost} Pyta ponownie, choć okres aktualności ceny to {age}; ceny sprawdzone mniej niż {recent} temu zostają, oprócz zapisanych przez starszą wersję programu ({count}).",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone.":
        "{cost} Pyta ponownie, choć okres aktualności ceny to {age}; ceny sprawdzone mniej niż {recent} temu zostają.",
    "Every price here was checked less than {age} ago.":
        "Każdą cenę tutaj sprawdzono mniej niż {age} temu.",
    "Nothing here is traded on warframe.market.":
        "Nic stąd nie jest przedmiotem handlu na warframe.market.",
    "Stopped: warframe.market refused a request in the meantime.":
        "Zatrzymano: w międzyczasie warframe.market odmówił zapytania.",
    "Fetching the market's item list…":
        "Pobieranie listy przedmiotów rynku…",
    "Asking warframe.market… {done} of {total}":
        "Pytanie warframe.market… {done} z {total}",
    "No refresh for {age}.":
        "Przerwa w aktualizowaniu: {age}.",
    "warframe.market has not been asked yet.":
        "warframe.market jeszcze nie był pytany.",
    "Prices from warframe.market, checked {dates}.":
        "Ceny z warframe.market, sprawdzone {dates}.",
    "the index is larger than {count} bytes":
        "indeks jest większy niż {count} bajtów",
    "warframe.market is rate-limiting this connection ({code}).":
        "warframe.market ogranicza to połączenie ({code}).",
    "warframe.market refused the request ({code}).":
        "warframe.market odmówił zapytania ({code}).",
    "warframe.market answered {code}":
        "warframe.market odpowiedział kodem {code}",
    "warframe.market sent something that is not JSON":
        "warframe.market przysłał coś, co nie jest JSON",
    "the item list came back empty":
        "lista przedmiotów wróciła pusta",
    "nothing in warframe.market's item list matches the stored game data":
        "nic na liście przedmiotów warframe.market nie pasuje do zapisanych danych gry",
    ("dative", "{count} days"):
        "{count} dni",
    "{count} days":
        "{count} dni",
    "the riven file did not parse: {error}":
        "nie udało się przetworzyć pliku Rivenów: {error}",
    "no sources.riven_prices_url is configured":
        "nie ustawiono sources.riven_prices_url",
    "the riven file parsed to {count} rows where a week has ~800 — refusing to store it":
        "plik Rivenów dał wierszy: {count}, a tydzień ma ich ok. 800 — nie zostanie zapisany",
    "the riven file is not readable text: {error}":
        "plik Rivenów nie jest czytelnym tekstem: {error}",
    "{first} to {last}":
        "od {first} do {last}",
    "Companions":
        "Towarzysze",
    "Companion Weapons":
        "Broń Towarzyszy",
    "Arch-Gun":
        "Archgun",
    "Parts (same ducat value)":
        "Części (ta sama wartość w dukatach)",
    "Platinum":
        "Platyna",
    "Parts or platinum":
        "Części lub Platyna",
    "{days} d ago":
        "{days} dn. temu",
    "needs {n}x {item}":
        "wymaga {n}x {item}",
    "{path} is not a folder of your own that only you can open":
        "{path} to nie jest Twój własny folder, który tylko Ty możesz otworzyć",
    # -- words for a first-time user, window sizes -----------------------------
    '{parts} parts and {items} built items read from a recording, last import {when}':
        'Odczytane z nagrania — części: {parts}, zbudowane przedmioty: {items}, ostatni import {when}',
    'Deleted {holdings}, and {imports} import(s) from the history.\n\n{where}\n\nThe tracker starts again now.':
        'Usunięto: {holdings}. Importy z historii: {imports}.\n\n{where}\n\nProgram uruchomi się teraz od nowa.',
    'Saved {holdings} and {dismissed} dismissed reading(s) to {path}.':
        'Zapisano w {path}. {holdings}. Odrzucone odczyty: {dismissed}.',
    'Recorded now: {holdings}.':
        'Teraz zapisane: {holdings}.',
    'In the backup: {holdings}, written {time}.':
        'W kopii: {holdings}, zapisana: {time}.',
    'Restored {holdings} and {dismissed} dismissed reading(s).':
        'Przywrócono: {holdings}. Odrzucone odczyty: {dismissed}.',
    'Remove everything listed as {where}?':
        'Usunąć wszystko, co figuruje jako {where}?',
    'Removed {holdings}.':
        'Usunięto: {holdings}.',
    '{total} part(s) across {rows} kind(s)':
        'części: {total}, rodzajów: {rows}',
    '{total} built item(s) across {rows} kind(s)':
        'zbudowane przedmioty: {total}, rodzajów: {rows}',
    '{total} relic(s) across {rows} kind(s)':
        'relikty: {total}, rodzajów: {rows}',
    '{rows} item(s) marked as mastered':
        'przedmioty oznaczone jako opanowane: {rows}',
    '{total} relic(s) across {rows} kind(s) — {where}':
        'relikty: {total}, rodzajów: {rows} — {where}',
    'the inventory has been deleted since':
        'od tamtej pory ekwipunek został usunięty',
    'The reading failed: {detail}':
        'Odczyt się nie powiódł: {detail}',
    '"Read the names" recognised no name in these regions.':
        '„Odczytaj nazwy” nie rozpoznało w tych obszarach żadnej nazwy.',
    'Nothing was recognised':
        'Nic nie rozpoznano',
    'No weapon matches the filter.':
        'Żadna broń nie pasuje do filtra.',
    'Warframe probably uses this key itself. A key the game leaves alone, such as a function key, is safer.':
        'Ten klawisz Warframe prawdopodobnie sam wykorzystuje. Bezpieczniejszy jest klawisz, którego gra nie używa, na przykład klawisz funkcyjny.',
    'parts with ducats':
        'części z dukatami',
    'set pieces':
        'części zestawów',
    'rewards not matched':
        'niedopasowane nagrody',
    'look-alike names':
        'łudząco podobne nazwy',
    "names in the game's language":
        'nazwy w języku gry',
    'relics the page lists as dropping':
        'relikty wypadające według strony',
    'relic names known':
        'znane nazwy reliktów',
    'names available':
        'dostępne nazwy',
    'could not reach {host}; check your internet connection':
        'nie można połączyć się z {host}; sprawdź połączenie z internetem',
    'could not reach the server; check your internet connection':
        'nie można połączyć się z serwerem; sprawdź połączenie z internetem',
    'something went wrong inside the tracker; the log file says more':
        'coś poszło nie tak wewnątrz programu; więcej w pliku logu',
    'create a report: Settings, tab Rewards':
        'utwórz raport: Ustawienia, zakładka Nagrody',
    '{key} is not a known key name':
        '{key} to nieznana nazwa klawisza',
    'does not load ({hint})':
        'nie ładuje się ({hint})',
    'Building the item list from {count} downloaded file(s)…':
        'Tworzenie listy przedmiotów z pobranych plików (liczba: {count})…',
    'Item list built — {total} name(s) to match against. Vault status is not in it; Setup fetches that.':
        'Lista przedmiotów gotowa — nazwy do porównywania: {total}. Nie ma w niej statusu Skarbca; pobiera go Konfiguracja.',
    'No game data yet — open Setup and press Download game data.':
        'Nie ma jeszcze danych gry — otwórz stronę Konfiguracja i naciśnij „Pobierz dane gry”.',
    'Could not build the item list: {message} — open Setup and press Download game data.':
        'Nie udało się utworzyć listy przedmiotów: {message} — otwórz stronę Konfiguracja i naciśnij „Pobierz dane gry”.',
    'Remove these lines and use the measured values?':
        'Usunąć te wiersze i użyć wartości zmierzonych?',
    'Wrong picture?':
        'Zły obraz?',
    'The kiosk pays {ducats} ducats. You have {held} now and {after} afterwards. {fate}':
        'Kiosk płaci dukaty: {ducats}. Masz teraz {held}, a potem będzie {after}. {fate}',
    'You have {held} now and {after} afterwards. Mastery is kept.':
        'Masz teraz {held}, a potem będzie {after}. Mistrzostwo zostaje.',
    'Every piece held and the mastery already banked. Building these earns no points, so the pieces are worth more at the kiosk than in the foundry — and the whole set is worth more to another player than to the kiosk.':
        'Wszystkie części są, a Mistrzostwo już zdobyte. Budowa nie daje punktów, więc części są więcej warte w kiosku niż w Warsztacie — a cały zestaw jest więcej wart dla innego gracza niż w kiosku.',
    'Marked as gone: {count} × {name}. You now have {after}.':
        'Oznaczono jako nieposiadane: {count} × {name}. Masz teraz: {after}.',
    'Marked as gone: 1 {name} set.':
        'Oznaczono jako nieposiadany: 1 zestaw {name}.',
    'Mark as gone?':
        'Już nie ma?',
    'Mark 1 built {name} as gone?':
        'Oznaczyć, że nie ma już 1 zbudowanej sztuki: {name}?',
    'Mark set as gone?':
        'Zestawu już nie ma?',
    'Mark 1 {name} set as gone?':
        'Oznaczyć, że nie ma już 1 zestawu {name}?',
    'The first figure is the lowest asking price; "bid" is the highest offer of a buyer.':
        'Pierwsza liczba to najniższa cena żądana przez sprzedających; „oferta” to najwyższa cena proponowana przez kupującego.',
    'No open fissure matches the buttons above.':
        'Żadna otwarta szczelina nie pasuje do przycisków powyżej.',
    'No relic of yours is of the era you picked.':
        'Żaden z Twoich reliktów nie jest z wybranej ery.',
    'No relics are recorded yet. Record your relics on the Import page, or add them under Collection → Add and correct.':
        'Nie zapisano jeszcze reliktów. Zapisz je na stronie Import albo dodaj w Kolekcja → Dodaj i popraw.',
    'None of your relics drops a part you are missing.':
        'Z żadnego z Twoich reliktów nie wypada część, której Ci brakuje.',
    'The letter and the number after a part: how rare it is in this relic, and the chance to get it from one opening.':
        'Litera i liczba po nazwie części: jak rzadka jest w tym relikcie i jaka jest szansa na zdobycie jej z jednego otwarcia.',
    'No game data yet. Every tile would match nothing and the review would come back empty — open Setup and press Download game data first. It reuses what is already downloaded.':
        'Nie ma jeszcze danych gry. Żaden kafelek by nie pasował i sprawdzanie byłoby puste — najpierw otwórz Konfigurację i naciśnij „Pobierz dane gry”. Użyje tego, co już pobrane.',
    'Whole inventory recorded':
        'Nagrano cały ekwipunek',
    'This import shows the tab {tab}, which lists your whole inventory. The tool does not track most of what is on it, and the review will ask you many questions. Better record one tab at a time: the first step on this page lists them.\n\nReview it anyway?':
        'Ten import pokazuje zakładkę {tab}, która wymienia cały Twój ekwipunek. Większości z niej program nie śledzi, więc przy sprawdzaniu będzie dużo pytań. Lepiej nagrywać po 1 zakładce: wymienia je pierwszy krok na tej stronie.\n\nMimo to sprawdzić?',
    'Discard the scan?':
        'Odrzucić skan?',
    'There is nothing to match tiles against yet — open Setup and press Download game data first.':
        'Nie ma jeszcze z czym porównywać kafelków — najpierw otwórz Konfigurację i naciśnij „Pobierz dane gry”.',
    'No game data yet':
        'Brak danych gry',
    'There is no game data yet, so no tile could match anything — open Setup, press Download game data, and scan again.':
        'Nie ma jeszcze danych gry, więc żaden kafelek nie mógł niczemu pasować — otwórz Konfigurację, naciśnij „Pobierz dane gry” i skanuj ponownie.',
    'No inventory was found in this recording. Record one tab of the inventory per recording or screenshot, as the guide says under "Record your inventory".':
        'W tym nagraniu nie znaleziono ekwipunku. Nagrywaj po 1 zakładce ekwipunku na każde nagranie lub zrzut ekranu, jak opisuje poradnik w części „Record your inventory”.',
    'Continue without them?':
        'Kontynuować bez nich?',
    'Mark as not mastered':
        'Oznacz jako nieopanowane',
    'Restore this backup?':
        'Przywrócić tę kopię?',
    'Replace what is recorded with the backup?':
        'Zastąpić to, co zapisane, kopią zapasową?',
    '{label}: removed':
        '{label}: usunięto',
    'Remove this source?':
        'Usunąć to źródło?',
    'Mastery cannot be re-scanned, so save a backup first if you are unsure.':
        'Mistrzostwa nie da się zeskanować ponownie, więc w razie wątpliwości najpierw zapisz kopię zapasową.',
    'No relics yet. Use the Import page.':
        'Nie ma jeszcze reliktów. Użyj strony Import.',
    'No game data yet. Open Setup.':
        'Nie ma jeszcze danych gry. Otwórz Konfigurację.',
    'Drawings over the game window. Mouse clicks go through them to the game, and nothing is sent to it. While the reward overlay is up, the tool looks at the heading of the reward screen to know when to take it away, and at your left clicks if it counts your pick.':
        'Rysunki nad oknem gry. Kliknięcia myszą przechodzą przez nie do gry i nic nie jest do niej wysyłane. Gdy widoczna jest nakładka nagród, program patrzy na nagłówek ekranu nagród, aby wiedzieć, kiedy ją usunąć, oraz na Twoje kliknięcia lewym przyciskiem, jeśli liczy Twój wybór.',
    "All back to the theme's colours":
        'Wszystkie z powrotem na kolory motywu',
    "Back to the theme's colour":
        'Z powrotem na kolor motywu',
    'No piece matches the filter and the buttons above.':
        'Żadna część nie pasuje do filtra i przycisków powyżej.',
    'Every piece held and the mastery still owed. Building these is the shortest way to move the number at the top of the page.':
        'Wszystkie części są, a Mistrzostwo wciąż czeka. Zbudowanie ich to najkrótsza droga, by podnieść liczbę u góry strony.',
    'Marked as built: 1 {name}. The parts it took came off your inventory.':
        'Oznaczono jako zbudowane: 1 {name}. Zużyte części zdjęto z ekwipunku.',
    'Mark as built?':
        'Zbudowane?',
    'Mark 1 {name} as built?':
        'Oznaczyć 1 {name} jako zbudowane?',
    'game window name {window_class}   ·   hotkey {hotkey}':
        'nazwa okna gry {window_class}   ·   klawisz skrótu {hotkey}',
    'not found — nothing matches {window_class}. "Detect..." (Settings, tab Capture) lists what is open.':
        'nie znaleziono — nic nie pasuje do {window_class}. Otwarte okna pokazuje „Wykryj...” (Ustawienia, zakładka Przechwytywanie).',
    'Press the hotkey on a reward screen and the tool switches to this page, with the four options ranked. Its window does not come to the front by itself.':
        'Naciśnij klawisz skrótu na ekranie nagród, a program przełączy się na tę stronę z 4 opcjami w kolejności. Jego okno nie wychodzi samo na wierzch.',
    'Key name, e.g. F8':
        'Nazwa klawisza, np. F8',
    'Game window name':
        'Nazwa okna gry',
    'Move pictures to the trash after':
        'Przenoś obrazy do kosza po',
    'No window name':
        'Brak nazwy okna',
    'Written to {path}.\nThe hotkey and the window name are in use from now on; no restart is needed.':
        'Zapisano w {path}.\nKlawisz skrótu i nazwa okna obowiązują od teraz; restart nie jest potrzebny.',
    '"{key}" is not a key name the tool knows (it wants names such as F8, PAUSE or BACKSLASH). Use "Choose a key..." and press the key instead.':
        '„{key}” to nie jest nazwa klawisza znana programowi (oczekuje nazw takich jak F8, PAUSE lub BACKSLASH). Użyj „Wybierz klawisz...” i naciśnij klawisz.',
    'Game window name is empty, so nothing was saved. It is the name the desktop knows the game\'s window by, and without it no screen can be read. With Warframe running, "Detect..." lists the open windows: double-click the game\'s.':
        'Nazwa okna gry jest pusta, więc nic nie zapisano. To nazwa, pod którą pulpit zna okno gry, i bez niej nie da się odczytać żadnego ekranu. Przy uruchomionym Warframe „Wykryj...” wyświetla otwarte okna: kliknij dwukrotnie okno gry.',
    'Delete your inventory now?':
        'Usunąć teraz Twój ekwipunek?',
    'Delete everything now?':
        'Usunąć teraz wszystko?',
    'Restart now?':
        'Uruchomić ponownie?',
    'Something is missing: {detail}. "Create report" (Settings, tab Rewards) lists every part.':
        'Czegoś brakuje: {detail}. „Utwórz raport” (Ustawienia, zakładka Nagrody) wymienia każdy składnik.',
    'Choose file...':
        'Wybierz plik...',
    'There is no X display, so the game window cannot be looked for. Warframe runs through XWayland on a Wayland desktop; if this stays, "Create report" (Settings, tab Rewards) tells more.':
        'Nie ma ekranu X, więc nie można szukać okna gry. Na pulpicie Wayland Warframe działa przez XWayland; jeśli tak zostaje, „Utwórz raport” (Ustawienia, zakładka Nagrody) powie więcej.',
    'No keyboard device can be read, although the "input" group is active. Is a keyboard connected? "Create report" (Settings, tab Rewards) lists what the tool sees.':
        'Nie można odczytać żadnej klawiatury, choć grupa „input” jest aktywna. Czy klawiatura jest podłączona? „Utwórz raport” (Ustawienia, zakładka Nagrody) pokazuje, co widzi program.',
    'The message and the web page are written in English, because other players read them.':
        'Wiadomość i strona WWW są po angielsku, bo czytają je inni gracze.',
    'Booked: 1 × {name}. You now have {count}.':
        'Zaksięgowano: 1 × {name}. Masz teraz: {count}.',
    'Undone. You have {count} × {name} again.':
        'Cofnięto. Masz znów: {count} × {name}.',
    'You are not missing a part of any Prime set.':
        'Nie brakuje Ci części żadnego zestawu Prime.',
    'No spare Prime part: every part you hold is still needed by a set of yours.':
        'Brak zbędnych części Prime: każda Twoja część jest jeszcze potrzebna któremuś z Twoich zestawów.',
    'Nothing was undone: the number of {name} has changed since.':
        'Niczego nie cofnięto: liczba sztuk ({name}) zmieniła się od tamtej pory.',
    'You have {held} now and {after} afterwards.':
        'Masz teraz {held}, a potem będzie {after}.',
    'Mark 1 {name} as gone?':
        'Oznaczyć, że nie ma już 1 sztuki: {name}?',
    'Adds 1 of this part to your stock; Undo above takes it back.':
        'Dodaje 1 sztukę tej części do Twoich zapasów; „Cofnij” powyżej to odwraca.',
    'Undo':
        'Cofnij',
    'Takes this one booking back':
        'Cofa tylko ten jeden wpis',
    'Nothing to show yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.':
        'Nie ma jeszcze czego pokazać: dane gry nie są pobrane. Otwórz Konfigurację (na dole po lewej) i naciśnij „Pobierz dane gry”.',
    'Nothing to show yet: no inventory is recorded. Record it on the Import page, or add items by hand under Collection → Add and correct.':
        'Nie ma jeszcze czego pokazać: nie zapisano ekwipunku. Zapisz go na stronie Import albo dodaj przedmioty ręcznie w Kolekcja → Dodaj i popraw.',
    'Take import back?':
        'Cofnąć import?',
    'Choose a key...':
        'Wybierz klawisz...',
    'The lookup failed: {error}':
        'Zapytanie się nie powiodło: {error}',
    'Next automatic run: within {minutes} minutes if pictures are missing, and after the next import':
        'Następne samoczynne uruchomienie: w ciągu {minutes} min, jeśli brakuje obrazów, oraz po następnym imporcie',
    'Marks everything this account has ever levelled to its rank cap, including items levelled and sold long ago. A scan cannot see those — nothing about them is on screen. With your account id in and the switch below on, the tool fetches your profile by itself, once a day.':
        'Zaznacza wszystko, co na tym koncie kiedykolwiek osiągnęło maksymalną rangę, także przedmioty dawno wylevelowane i sprzedane. Skan ich nie zobaczy — nic o nich nie ma na ekranie. Gdy ID konta jest wpisane, a przełącznik poniżej włączony, program samoczynnie pobiera profil raz dziennie.',
    'Next automatic fetch: within {minutes} minutes':
        'Następne samoczynne pobranie: w ciągu {minutes} min',
    'This relic is not in the game data.':
        'Tego reliktu nie ma w danych gry.',
    ('riven', 'Rifle'):
        'Karabin',
    ('riven', 'Shotgun'):
        'Strzelba',
    ('riven', 'Pistol'):
        'Pistolet',
    ('riven', 'Melee'):
        'Broń biała',
    ('riven', 'Archgun'):
        'Archgun',
    ('riven', 'Companion Weapon'):
        'Broń robotyki',
    ('mission', 'Capture'):
        'Uprowadzenie',
    ('mission', 'Extermination'):
        'Eksterminacja',
    # -- added by tests/tools/catalogue_sync.py -------------------------------
    'That is not an account id: it has 24 characters, only the digits 0 to 9 and the letters a to f.':
        'To nie jest ID konta: ma ono 24 znaki, tylko cyfry od 0 do 9 i litery od a do f.',
    'yesterday':
        'wczoraj',
    'last update {stamp} ({age})':
        'ostatnia aktualizacja {stamp} ({age})',
    'found, last written {when} ({age})':
        'znaleziono, ostatni zapis {when} ({age})',
    'Vault status refreshed {age}.':
        'Status skarbca odświeżony {age}.',
    'Type the name of an item first.':
        'Najpierw wpisz nazwę przedmiotu.',
    'Already taken back. The table still shows what the import wrote.':
        'Już cofnięty. Tabela nadal pokazuje to, co zapisał import.',
    'mods':
        'mody',
    'arcanes':
        'arkana',
    'This deletes every part, item, relic, mod and arcane you own, all mastery, the import history and the dismissed readings.\n\nSettings, the downloaded game data, prices and the riven history stay.\n\nA backup of what is deleted goes to the trash first; "Restore from a backup..." on the Collection page, tab "Add and correct", reads it.\n\nThe tracker then starts again.':
        'To usunie wszystkie Twoje części, przedmioty, relikty, Mody i Arkana, całe Mistrzostwo, historię importów i odrzucone odczyty.\n\nUstawienia, pobrane dane gry, ceny i historia Rivenów zostają.\n\nNajpierw kopia zapasowa usuwanych danych trafia do kosza; odczytuje ją „Przywróć z kopii...” na stronie Kolekcja, zakładka „Dodaj i popraw”.\n\nPotem program uruchomi się od nowa.',
    'Parts, built items, mastery, relics, mods, arcanes and the readings you have dismissed — everything you put in, and nothing that can be rebuilt from the manifests. Restoring replaces what is recorded.':
        'Części, zbudowane przedmioty, Mistrzostwo, relikty, Mody, Arkana i odrzucone odczyty — wszystko, co zostało wpisane, i nic, co da się odbudować z danych gry. Przywrócenie zastępuje to, co zapisane.',
    'This backup is from before mods and arcanes were kept; yours stay as they are.':
        'Ta kopia zapasowa pochodzi sprzed czasu, gdy zapisywano Mody i Arkana; Twoje zostają bez zmian.',
    'From {source}.':
        'Źródło: {source}.',
    ('kind', 'mod'):
        'Mod',
    ('kind', 'arcane'):
        'Arkanum',
    'read from a file':
        'odczytane z pliku',
    '{total} mod(s) and arcane(s) across {rows} kind(s) — {where}':
        'Mody i Arkana: {total}, rodzaje: {rows} — {where}',
    'warframe.market sent no list of orders':
        'warframe.market nie przysłał listy ofert',
    '{total} mod(s) and arcane(s) across {rows} kind(s)':
        'Mody i Arkana: {total}, rodzaje: {rows}',
    'Rank 0':
        'Ranga 0',
    'Max rank':
        'Maks. ranga',
    'Prices of mods and arcanes':
        'Ceny Modów i Arkanów',
    'Fetch the prices of mods and arcanes by itself':
        'Samoczynnie pobieraj ceny Modów i Arkanów',
    'While the tracker is open it asks warframe.market by itself, one request for each mod or arcane, what you hold first. Prices of Prime parts still come only when you press a button or the reward hotkey.':
        'Gdy program jest otwarty, sam pyta warframe.market: po jednym zapytaniu na każdy Mod lub Arkanum, najpierw o to, co posiadasz. Ceny części Prime nadal pojawiają się tylko po naciśnięciu przycisku lub klawisza skrótu nagród.',
    'Requests a minute, at most':
        'Najwięcej zapytań na minutę',
    'Ask for a price again after':
        'Ponownie pytaj o cenę po',
    '{current} of {total} prices are current.':
        'Aktualne ceny: {current} z {total}.',
    "warframe.market's item list has no mods or arcanes stored yet.":
        'Na zapisanej liście przedmiotów warframe.market nie ma jeszcze Modów ani Arkanów.',
    'Switched off.':
        'Wyłączone.',
    'Asking warframe.market now.':
        'Trwa pytanie warframe.market.',
    'Paused: warframe.market refused a request less than {age} ago.':
        'Wstrzymane: warframe.market odmówił zapytania mniej niż {age} temu.',
    'Waiting until {time}: the last request got no answer or failed.':
        'Czekanie do {time}: ostatnie zapytanie zostało bez odpowiedzi lub się nie powiodło.',
    'Waiting while a page looks up prices.':
        'Czekanie, aż strona skończy sprawdzać ceny.',
    'Asking for them one after the other.':
        'Pobieranie cen jedna po drugiej.',
    'Waiting: the requests for the rest failed; they are asked again after {age}.':
        'Czekanie: zapytania o resztę się nie powiodły; zostaną ponowione po przerwie ({age}).',
    'Resting: no price is old enough to ask for again.':
        'Przerwa: żadna cena nie jest na tyle stara, by pytać o nią ponownie.',
    'Last fetched: {name}, {when}.':
        'Ostatnio pobrano: {name}, {when}.',
    'Mods':
        'Mody',
    'Arcanes':
        'Arkana',
    'Mod':
        'Mod',
    'Arcane':
        'Arkanum',
    'Copies you can give away: of each mod, everything but one at its highest rank.':
        'Sztuki, które możesz oddać: z każdego Moda wszystko oprócz 1 o najwyższej randze.',
    'Arcanes you can give away: what goes beyond a full stack of the highest rank.':
        'Arkana, które możesz oddać: to, co wykracza poza pełny stos na najwyższą rangę.',
    'Mods you do not have and warframe.market trades.':
        'Mody, których nie masz, a którymi handluje się na warframe.market.',
    'Arcanes below a full stack of the highest rank, and how many unranked copies are still needed.':
        'Arkana bez pełnego stosu na najwyższą rangę i liczba sztuk bez rangi, których jeszcze brakuje.',
    'warframe.market’s list of mods and arcanes is not here yet. It comes by itself while the tracker is open, or press the button above.':
        'Listy Modów i Arkanów z warframe.market jeszcze tu nie ma. Pojawi się sama, gdy program jest otwarty, albo naciśnij przycisk powyżej.',
    'No mod is missing.':
        'Nie brakuje żadnego Moda.',
    'Every arcane is at a full stack.':
        'Każde Arkanum ma pełny stos.',
    'Nothing is recorded yet. Enter what you hold on the {page} page under Collection, or read a file in with the command “wf upgrades import FILE”.':
        'Nic jeszcze nie zapisano. Wpisz to, co posiadasz, na stronie {page} w sekcji Kolekcja albo wczytaj plik poleceniem „wf upgrades import FILE”.',
    'Everything spare is under {price}p.':
        'Wszystko zbędne kosztuje poniżej {price}p.',
    'No spare mod: of what warframe.market trades, you hold no copy you could give away.':
        'Brak zbędnych Modów: z tego, czym handluje się na warframe.market, nie masz żadnej sztuki do oddania.',
    'No spare arcane: nothing goes beyond a full stack.':
        'Brak zbędnych Arkanów: nic nie wykracza poza pełny stos.',
    'No price for these rows yet. Prices come by themselves while the tracker is open, or press the button below.':
        'Dla tych wierszy nie ma jeszcze ceny. Ceny pojawiają się same, gdy program jest otwarty, albo naciśnij przycisk poniżej.',
    'No price for these rows yet. Press the button below to ask for them.':
        'Dla tych wierszy nie ma jeszcze ceny. Naciśnij przycisk poniżej, aby o nie zapytać.',
    'Together: {platinum}p. Rows with too few offers are not counted.':
        'Razem: {platinum}p. Wiersze ze zbyt małą liczbą ofert się nie liczą.',
    'Which card is gone?':
        'Której karty już nie ma?',
    'Hide them':
        'Ukryj je',
    'Show them':
        'Pokaż je',
    'Fetch the market’s item list':
        'Pobierz listę przedmiotów rynku',
    'Prices fetched in the last {age} are not asked again.':
        'Ceny pobrane w ciągu ostatnich {age} nie są pobierane ponownie.',
    'Worth':
        'Wartość',
    'Not counted in the total: too few offers for a market price.':
        'Nie wlicza się do sumy: za mało ofert na cenę rynkową.',
    'The message is written in English, because other players read it.':
        'Wiadomość jest po angielsku, bo czytają ją inni gracze.',
    'Save as a text file...':
        'Zapisz jako plik tekstowy...',
    'Save the message as a text file':
        'Zapisz wiadomość jako plik tekstowy',
    'Markdown (*.md);;All files (*)':
        'Markdown (*.md);;Wszystkie pliki (*)',
    'Saved the message to {path}.':
        'Zapisano wiadomość w {path}.',
    'Double-click a row to correct what you hold of it.':
        'Kliknij dwukrotnie wiersz, aby poprawić, ile sztuk posiadasz.',
    'A ranked arcane counts as the unranked copies it holds.':
        'Arkanum z rangą liczy się jako tyle sztuk bez rangi, ile w sobie zawiera.',
    ('special of a mod', 'Requiem'):
        'Requiem',
    ('special of a mod', 'Riven'):
        'Riven',
    ('special of a mod', 'Operator'):
        'Operator',
    ('special of a mod', 'Conclave'):
        'Konklawe',
    ('special of a mod', 'flawed'):
        'wadliwy',
    ('special of a mod', 'hidden'):
        'ukryty',
    ('special of a mod', 'variant'):
        'wariant',
    '{owned} of {total} owned':
        'posiadane: {owned} z {total}',
    '{owned} of {total} collected':
        'zebrane: {owned} z {total}',
    'read {date}':
        'odczytano {date}',
    'Nothing is recorded yet. Double-click a row to enter what you hold, or read a file in with the command “wf upgrades import FILE”.':
        'Nic jeszcze nie zapisano. Kliknij dwukrotnie wiersz, aby wpisać, co posiadasz, albo wczytaj plik poleceniem „wf upgrades import FILE”.',
    'Owned':
        'Posiadane',
    'Missing':
        'Brakujące',
    'Search mods...':
        'Szukaj Modów...',
    'Search arcanes...':
        'Szukaj Arkanów...',
    'Max':
        'Maks.',
    'Have':
        'Masz',
    'Copies':
        'Sztuki',
    'To max rank':
        'Do maks. rangi',
    'rank not known':
        'ranga nieznana',
    '×{count} (charges)':
        '×{count} (ładunki)',
    'charges':
        'ładunki',
    'Rank {rank}':
        'Ranga {rank}',
    '{count} more':
        'jeszcze {count}',
    'done':
        'gotowe',
    'done, {count} spare':
        'gotowe, zbędne: {count}',
    'checked {date}':
        'sprawdzono {date}',
    '{count} mod(s) and arcane(s)':
        'Mody i Arkana: {count}',
    ('mod type', 'Warframe'):
        'Warframe',
    ('mod type', 'Primary'):
        'Broń główna',
    ('mod type', 'Secondary'):
        'Broń boczna',
    ('mod type', 'Melee'):
        'Broń biała',
    ('mod type', 'Stance'):
        'Postawa',
    ('mod type', 'Aura'):
        'Aura',
    ('mod type', 'Sentinel'):
        'Strażnik',
    ('mod type', 'Kavat'):
        'Kavat',
    ('mod type', 'Kubrow'):
        'Kubrow',
    ('mod type', 'Helminth Charger'):
        'Taran Helminth',
    ('mod type', 'Archwing'):
        'Archwing',
    ('mod type', 'Arch-Gun'):
        'Archgun',
    ('mod type', 'Arch-Melee'):
        'Archmelee',
    ('mod type', 'Railjack'):
        'Railjack',
    ('mod type', 'Parazon'):
        'Parazon',
    ('mod type', 'Requiem'):
        'Requiem',
    ('mod type', 'Riven'):
        'Riven',
    ('mod type', 'Operator'):
        'Operator',
    ('mod type', 'Conclave'):
        'Konklawe',
    ('mod type', 'Flawed'):
        'Wadliwy',
    ('mod type', 'Hidden'):
        'Ukryty',
    ('mod type', 'Variant'):
        'Wariant',
}

PLURALS: dict = {
    ("{n} day ago", "{n} days ago"): ("{n} dzień temu",
        "{n} dni temu",
        "{n} dni temu"),
    ("{n} relic still drops it", "{n} relics still drop it"):
        ("daje to jeszcze {n} relikt",
        "dają to jeszcze {n} relikty",
        "daje to jeszcze {n} reliktów"),
    ("Open next — {n} relic(s) can drop something you need",
     "Open next — {n} relic(s) can drop something you need"):
        ("Otwórz następne — {n} relikt może dać coś potrzebnego",
        "Otwórz następne — {n} relikty mogą dać coś potrzebnego",
        "Otwórz następne — {n} reliktów może dać coś potrzebnego"),
    ("Open next — {shown} of {n} relic(s) can drop something you need",
     "Open next — {shown} of {n} relic(s) can drop something you need"):
        ("Otwórz następne — relikty z czymś potrzebnym: {shown} z {n}",
        "Otwórz następne — relikty z czymś potrzebnym: {shown} z {n}",
        "Otwórz następne — relikty z czymś potrzebnym: {shown} z {n}"),
    ("Open now — {n} fissure(s)", "Open now — {n} fissure(s)"):
        ("Teraz otwarte — {n} szczelina",
        "Teraz otwarte — {n} szczeliny",
        "Teraz otwarte — {n} szczelin"),
    ("Ready to build — {n} complete set(s)", "Ready to build — {n} complete set(s)"):
        ("Gotowe do budowy — {n} kompletny zestaw",
        "Gotowe do budowy — {n} kompletne zestawy",
        "Gotowe do budowy — {n} kompletnych zestawów"),
    ("1 picture, {size} MB", "{n} pictures, {size} MB"):
        ("1 obraz, {size} MB",
        "{n} obrazy, {size} MB",
        "{n} obrazów, {size} MB"),
    ("{n} recording", "{n} recordings"):
        ("{n} nagranie",
        "{n} nagrania",
        "{n} nagrań"),
    ("{n} screenshot", "{n} screenshots"):
        ("{n} zrzut ekranu",
        "{n} zrzuty ekranu",
        "{n} zrzutów ekranu"),
    ("{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of.", "{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of."):
        ("{n} część trafiła do Warsztatu: to nagranie pokazuje gotowe przedmioty, których nie było w poprzednim, a budowa zużywa recepturę. Odznacz to, czego był zapas.",
        "{n} części trafiły do Warsztatu: to nagranie pokazuje gotowe przedmioty, których nie było w poprzednim, a budowa zużywa recepturę. Odznacz to, czego był zapas.",
        "{n} części trafiło do Warsztatu: to nagranie pokazuje gotowe przedmioty, których nie było w poprzednim, a budowa zużywa recepturę. Odznacz to, czego był zapas."),
    ("{n} tiles", "{n} tiles"):
        ("{n} kafelek",
        "{n} kafelki",
        "{n} kafelków"),
    ("{n} row(s) put back as they were.", "{n} row(s) put back as they were."):
        ("Przywrócono {n} wiersz.",
        "Przywrócono {n} wiersze.",
        "Przywrócono {n} wierszy."),
    ("\"{reading}\"  —  {n} tile(s)", "\"{reading}\"  —  {n} tile(s)"):
        ("„{reading}”  —  {n} kafelek",
        "„{reading}”  —  {n} kafelki",
        "„{reading}”  —  {n} kafelków"),
    ("{n} tiles claim to be this relic and they cannot all be right — the pictures say which", "{n} tiles claim to be this relic and they cannot all be right — the pictures say which"):
        ("{n} kafelek podaje się za ten relikt i nie wszystkie mogą mieć rację — rozstrzygają obrazy",
        "{n} kafelki podają się za ten relikt i nie wszystkie mogą mieć rację — rozstrzygają obrazy",
        "{n} kafelków podaje się za ten relikt i nie wszystkie mogą mieć rację — rozstrzygają obrazy"),
    ("{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake.", "{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake."):
        ("Rodzaje wolne, bo ich zestaw jest już opanowany (oznaczone poniżej): {n}. Z kiosku nic nie wraca, więc zajrzyj jeszcze raz, na wypadek gdyby warto było coś zbudować dla siebie.",
        "Rodzaje wolne, bo ich zestaw jest już opanowany (oznaczone poniżej): {n}. Z kiosku nic nie wraca, więc zajrzyj jeszcze raz, na wypadek gdyby warto było coś zbudować dla siebie.",
        "Rodzaje wolne, bo ich zestaw jest już opanowany (oznaczone poniżej): {n}. Z kiosku nic nie wraca, więc zajrzyj jeszcze raz, na wypadek gdyby warto było coś zbudować dla siebie."),
    ("Mastered sets — {total} ducats from {n} set(s)", "Mastered sets — {total} ducats from {n} set(s)"):
        ("Opanowane zestawy — dukaty: {total}, z {n} zestawu",
        "Opanowane zestawy — dukaty: {total}, z {n} zestawów",
        "Opanowane zestawy — dukaty: {total}, z {n} zestawów"),
    ("Week of {first} – {last}, published {published} · {n} week collected", "Week of {first} – {last}, published {published} · {n} weeks collected"):
        ("Tydzień {first} – {last}, opublikowany {published} · zebrano {n} tydzień",
        "Tydzień {first} – {last}, opublikowany {published} · zebrano {n} tygodnie",
        "Tydzień {first} – {last}, opublikowany {published} · zebrano {n} tygodni"),
    ("{n} more set(s) miss more than {limit} parts; 0 lists them all.", "{n} more set(s) miss more than {limit} parts; 0 lists them all."):
        ("Jeszcze {n} zestawowi brakuje więcej części niż {limit}; 0 pokazuje wszystkie.",
        "Jeszcze {n} zestawom brakuje więcej części niż {limit}; 0 pokazuje wszystkie.",
        "Jeszcze {n} zestawom brakuje więcej części niż {limit}; 0 pokazuje wszystkie."),
    ("Saved {n} row(s) to {path}.", "Saved {n} row(s) to {path}."):
        ("Zapisano {n} wiersz w {path}.",
        "Zapisano {n} wiersze w {path}.",
        "Zapisano {n} wierszy w {path}."),
    ("{n} price(s) here are older than {age}.", "{n} price(s) here are older than {age}."):
        ("{n} cena tutaj jest starsza niż {age}.",
        "{n} ceny tutaj są starsze niż {age}.",
        "{n} cen tutaj jest starszych niż {age}."),
    ("{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again.", "{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again."):
        ("{n} cenę tutaj zapisała starsza wersja programu; sprawdzenie pobierze ją ponownie.",
        "{n} ceny tutaj zapisała starsza wersja programu; sprawdzenie pobierze je ponownie.",
        "{n} cen tutaj zapisała starsza wersja programu; sprawdzenie pobierze je ponownie."),
    ("First fetches warframe.market's item list once: {n} part(s) are not in the stored one.", "First fetches warframe.market's item list once: {n} part(s) are not in the stored one."):
        ("Najpierw jednorazowo pobiera listę przedmiotów warframe.market: {n} części nie ma w zapisanej.",
        "Najpierw jednorazowo pobiera listę przedmiotów warframe.market: {n} części nie ma w zapisanej.",
        "Najpierw jednorazowo pobiera listę przedmiotów warframe.market: {n} części nie ma w zapisanej."),
    ("{count} of {n} parts have no price yet; Look up platinum prices asks for them.", "{count} of {n} parts have no price yet; Look up platinum prices asks for them."):
        ("Bez ceny: {count} z {n} części; pobiera je „Sprawdź ceny w Platynie”.",
        "Bez ceny: {count} z {n} części; pobiera je „Sprawdź ceny w Platynie”.",
        "Bez ceny: {count} z {n} części; pobiera je „Sprawdź ceny w Platynie”."),
    ("{count} of {n} parts are not traded on warframe.market.", "{count} of {n} parts are not traded on warframe.market."):
        ("Poza handlem na warframe.market: {count} z {n} części.",
        "Poza handlem na warframe.market: {count} z {n} części.",
        "Poza handlem na warframe.market: {count} z {n} części."),
    ("{count} of {n} parts had no seller on warframe.market at the last lookup.", "{count} of {n} parts had no seller on warframe.market at the last lookup."):
        ("Przy ostatnim sprawdzeniu bez sprzedawcy na warframe.market: {count} z {n} części.",
        "Przy ostatnim sprawdzeniu bez sprzedawcy na warframe.market: {count} z {n} części.",
        "Przy ostatnim sprawdzeniu bez sprzedawcy na warframe.market: {count} z {n} części."),
    ("{count} hour", "{count} hours"):
        ("{count} godzina",
        "{count} godziny",
        "{count} godzin"),
    ("dative", "{count} hour", "{count} hours"):
        ("{count} godziny",
        "{count} godzin",
        "{count} godzin"),
    # -- words for a first-time user, window sizes -----------------------------
    ('{n} row(s) left alone: changed since this import.', '{n} row(s) left alone: changed since this import.'):
        ('Pozostawiono bez zmian {n} wiersz: zmieniony od czasu tego importu.',
         'Pozostawiono bez zmian {n} wiersze: zmienione od czasu tego importu.',
         'Pozostawiono bez zmian {n} wierszy: zmienione od czasu tego importu.'),
    ('{n} row(s) already stood as before this import.', '{n} row(s) already stood as before this import.'):
        ('{n} wiersz był już taki jak przed tym importem.',
         '{n} wiersze były już takie jak przed tym importem.',
         '{n} wierszy było już takich jak przed tym importem.'),
    ('{n} mastery mark(s) kept: another import recorded them too.', '{n} mastery mark(s) kept: another import recorded them too.'):
        ('Zachowano {n} oznaczenie Mistrzostwa: zapisał je też inny import.',
         'Zachowano {n} oznaczenia Mistrzostwa: zapisał je też inny import.',
         'Zachowano {n} oznaczeń Mistrzostwa: zapisał je też inny import.'),
    ('inventory import {n} day old', 'inventory import {n} days old'):
        ('import ekwipunku sprzed {n} dnia',
         'import ekwipunku sprzed {n} dni',
         'import ekwipunku sprzed {n} dni'),
    ('mastery import {n} day old', 'mastery import {n} days old'):
        ('import Mistrzostwa sprzed {n} dnia',
         'import Mistrzostwa sprzed {n} dni',
         'import Mistrzostwa sprzed {n} dni'),
    ('vault status {n} day old', 'vault status {n} days old'):
        ('status Skarbca sprzed {n} dnia',
         'status Skarbca sprzed {n} dni',
         'status Skarbca sprzed {n} dni'),
    ('{n} copy stays for its recipe.', '{n} copies stay for its recipe.'):
        ('{n} sztuka zostaje dla receptury.',
         '{n} sztuki zostają dla receptury.',
         '{n} sztuk zostaje dla receptury.'),
    ('Mark {n} spare {name} as gone?', 'Mark all {n} spare {name} as gone?'):
        ('Oznaczyć, że nie ma już {n} zbędnej sztuki: {name}?',
         'Oznaczyć, że nie ma już wszystkich {n} zbędnych sztuk: {name}?',
         'Oznaczyć, że nie ma już wszystkich {n} zbędnych sztuk: {name}?'),
    ('{n} reading was never opened and will be skipped rather than guessed at.', '{n} readings were never opened and will be skipped rather than guessed at.'):
        ('{n} odczyt nie został nigdy otwarty i zostanie pominięty bez zgadywania.',
         '{n} odczyty nie zostały nigdy otwarte i zostaną pominięte bez zgadywania.',
         '{n} odczytów nie zostało nigdy otwartych i zostanie pominiętych bez zgadywania.'),
    ('It is your only spare copy. What its set still needs stays on the shelf.', '1 of your {n} spare copies goes. What its set still needs stays on the shelf.'):
        ('To Twoja jedyna zbędna kopia. To, czego jeszcze potrzebuje jej zestaw, zostaje w zapasach.',
         'Schodzi 1 z Twoich zbędnych kopii ({n}). To, czego jeszcze potrzebuje jej zestaw, zostaje w zapasach.',
         'Schodzi 1 z Twoich zbędnych kopii ({n}). To, czego jeszcze potrzebuje jej zestaw, zostaje w zapasach.'),
    ('{n} row(s) will be put back as they were.', '{n} row(s) will be put back as they were.'):
        ('{n} wiersz wróci do poprzedniego stanu.',
         '{n} wiersze wrócą do poprzedniego stanu.',
         '{n} wierszy wróci do poprzedniego stanu.'),
    ('{n} row(s) will be left alone: changed since this import.', '{n} row(s) will be left alone: changed since this import.'):
        ('{n} wiersz zostanie bez zmian: zmieniony po tym imporcie.',
         '{n} wiersze zostaną bez zmian: zmienione po tym imporcie.',
         '{n} wierszy zostanie bez zmian: zmienionych po tym imporcie.'),
    ('{n} row(s) already stand as before this import.', '{n} row(s) already stand as before this import.'):
        ('{n} wiersz jest już taki jak przed tym importem.',
         '{n} wiersze są już takie jak przed tym importem.',
         '{n} wierszy jest już takich jak przed tym importem.'),
    ('{n} mastery mark(s) will be kept: another import recorded them too.', '{n} mastery mark(s) will be kept: another import recorded them too.'):
        ('{n} oznaczenie mistrzostwa zostanie: zapisał je też inny import.',
         '{n} oznaczenia mistrzostwa zostaną: zapisał je też inny import.',
         '{n} oznaczeń mistrzostwa zostanie: zapisał je też inny import.'),
    ('{n} copy', '{n} copies'):
        ('{n} sztuka',
         '{n} sztuki',
         '{n} sztuk'),
    ('{price}p (only {n} offer)', '{price}p (only {n} offers)'):
        ('{price}p (tylko {n} oferta)',
         '{price}p (tylko {n} oferty)',
         '{price}p (tylko {n} ofert)'),
    ('only {n} offer', 'only {n} offers'):
        ('tylko {n} oferta',
         'tylko {n} oferty',
         'tylko {n} ofert'),
    ('Old prices: {n} row here was checked more than {age} ago, the oldest on {date}. Do not take it for today’s price.', 'Old prices: {n} rows here were checked more than {age} ago, the oldest on {date}. Do not take them for today’s prices.'):
        ('Stare ceny: {n} wiersz tutaj sprawdzono ponad {age} temu, najstarszy {date}. To nie jest dzisiejsza cena.',
         'Stare ceny: {n} wiersze tutaj sprawdzono ponad {age} temu, najstarszy {date}. To nie są dzisiejsze ceny.',
         'Stare ceny: {n} wierszy tutaj sprawdzono ponad {age} temu, najstarszy {date}. To nie są dzisiejsze ceny.'),
    ('{n} row here shows a price that came with the program, checked {dates}.', '{n} rows here show a price that came with the program, checked {dates}.'):
        ('{n} wiersz tutaj pokazuje cenę dostarczoną z programem, sprawdzoną {dates}.',
         '{n} wiersze tutaj pokazują cenę dostarczoną z programem, sprawdzoną {dates}.',
         '{n} wierszy tutaj pokazuje cenę dostarczoną z programem, sprawdzoną {dates}.'),
    ('{n} copy under {price}p is listed as well.', '{n} copies under {price}p are listed as well.'):
        ('Na liście jest też {n} sztuka poniżej {price}p.',
         'Na liście są też {n} sztuki poniżej {price}p.',
         'Na liście jest też {n} sztuk poniżej {price}p.'),
    ('{n} more copy under {price}p', '{n} more copies under {price}p'):
        ('jeszcze {n} sztuka poniżej {price}p',
         'jeszcze {n} sztuki poniżej {price}p',
         'jeszcze {n} sztuk poniżej {price}p'),
    ('{n} full stack {price}p', '{n} full stacks {price}p each'):
        ('{n} pełny stos {price}p',
         '{n} pełne stosy po {price}p',
         '{n} pełnych stosów po {price}p'),
}
