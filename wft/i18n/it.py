"""The Italian texts of the interface (`wft.i18n`): the English text is the key.

The words for the game's things are the Italian game's own (Reliquia, Schema,
Frattura Void, ducati, maestria, fucina, Arsenale, squadra); Prime, Forma,
Riven, Void and Platinum stay, and so do the inventory tabs of the game, which
its text tables lack. The reader is addressed with "tu". Names of items, relics
and missions never stand here: they follow the game's language. A key with a
second meaning is `(context, english)`; a plural is `(one, other)` and has both
Italian forms.
"""

TEXTS: dict = {
    # -- the window ---------------------------------------------------------
    "Playing": "In gioco",
    "Rewards": "Ricompense",
    "Fissures": "Fratture",
    "Plan": "Piano",
    "Overlays": "Overlay",
    "Collection": "Collezione",
    "Ducats": "Ducati",
    "Rivens": "Riven",
    "Import": "Importa",
    "Trading": "Scambi",
    "I want": "Cerco",
    "I offer": "Offro",
    "Setup": "Configurazione",
    "Settings": "Impostazioni",
    "{page} — under construction": "{page} — in costruzione",
    "relic & inventory helper": "aiuto per reliquie e inventario",
    '<b>Version {new} is available</b> (you have {current}). <a href="{page}">Release page</a> - how to install it: <b>{chapter}</b> in the guide ({guide}).':
        "<b>È disponibile la versione {new}</b> (hai la {current}). <a href=\"{page}\">Pagina della versione</a> - come installarla: <b>{chapter}</b> nella guida ({guide}).",
    "This is the portable download: take the file with <b>portable</b> in its name.":
        "Questo è il download portatile: prendi il file con <b>portable</b> nel nome.",
    "{count} part(s)": "Parti: {count}",
    "{count} built": "Costruiti: {count}",
    "{count} relic(s)": "Reliquie: {count}",
    "{mastered} of {total} mastered": "{mastered} di {total} padroneggiati",
    "inventory import from today": "inventario importato oggi",
    "inventory never imported": "inventario mai importato",
    "mastery import from today": "maestria importata oggi",
    "mastery import not recorded yet": "maestria non ancora importata",
    "vault status from today": "stato del Vault di oggi",
    "vault status never fetched": "stato del Vault mai scaricato",

    # -- the reward screen --------------------------------------------------
    "TAKE {position} — {name}": "PRENDI {position} — {name}",
    "NOTHING WORTH TAKING": "NIENTE VALE LA PENA",
    "TAKE THIS": "PRENDI QUESTO",
    "initial selection": "scelta iniziale",
    "new pick: platinum price": "nuova scelta: prezzo in Platinum",
    "Could not read the reward screen": "Impossibile leggere la schermata delle ricompense",
    "Open Warframe Tracker to see what happened.":
        "Apri Warframe Tracker per vedere cosa è successo.",
    "I took this   ({position})": "L'ho preso   ({position})",
    "already mastered": "già padroneggiato",
    "not mastered yet": "da padroneggiare",
    "{ducats} ducats": "{ducats} ducati",
    "{owned}/{total} pieces": "{owned}/{total} pezzi",
    "needs {part}": "manca: {part}",
    "needs {count} other pieces": "mancano altri {count} pezzi",
    "your relics give ~{chance:.0%}": "le tue reliquie danno ~{chance:.0%}",
    "FORMA": "FORMA",
    "NOT RECOGNISED": "NON RICONOSCIUTO",
    "MISSING": "MANCANTE",
    "COMPLETES SET": "COMPLETA IL SET",
    "{owned}/{total} parts": "{owned}/{total} parti",
    "NO OTHER SOURCE": "NESSUN'ALTRA FONTE",
    "SCARCE": "RARO",
    "BUILT": "COSTRUITO",
    "OWNED": "POSSEDUTO",
    "OWNED ×{count}": "POSSEDUTO ×{count}",
    "platinum: {price}": "Platinum: {price}",
    "{line}  ·  often sold": "{line}  ·  venduto spesso",
    "{line}  ·  rarely sold": "{line}  ·  venduto di rado",
    "waiting": "in attesa",
    "no seller": "nessun venditore",
    "not tradable": "non scambiabile",
    "market unreachable": "mercato irraggiungibile",
    "lookups paused": "richieste in pausa",
    "just now": "proprio ora",
    "{minutes} min ago": "{minutes} min fa",
    "{hours} h ago": "{hours} h fa",

    # -- the reasons of a recommendation -----------------------------------
    "Forma": "Forma",
    "not recognised": "non riconosciuto",
    "missing": "mancante",
    "owned {count}/{wanted}": "posseduti {count}/{wanted}",
    "{item} wants {count}": "{item} ne vuole {count}",
    "needed for {item}": "serve per {item}",
    "completes the set ({total} parts)": "completa il set ({total} parti)",
    "no relic drops it and you hold none":
        "nessuna reliquia lo dà e non ne hai",
    "scarce — your relics give ~{chance:.0%}":
        "raro — le tue reliquie danno ~{chance:.0%}",
    "scarce — {count} relic still drops it":
        "raro — lo danno ancora reliquie: {count}",
    "vault status unknown": "stato del Vault sconosciuto",
    "owned": "posseduto",
    "owned x{count}": "posseduti x{count}",
    "{item} already built": "{item} già costruito",
    "{reason}, {ducats} ducats": "{reason}, {ducats} ducati",
    "nothing recognised": "niente di riconosciuto",
    "nothing worth taking": "niente vale la pena",
    "{name} — {reason}": "{name} — {reason}",
    "{headline}   (or {name} for {ducats} ducats)":
        "{headline}   (o {name} per {ducats} ducati)",

    # -- why a part is on offer (Ducats) -------------------------------------
    "spare copy": "copia di troppo",
    "set built": "set costruito",
    "whole set": "set intero",
    "mastered": "padroneggiato",

    # -- the Setup page ------------------------------------------------------
    "What the tool needs before it can read a reward screen. The first three steps are required; the others only help.":
        "Cosa serve al programma per poter leggere una schermata delle ricompense. I primi tre passi sono obbligatori; gli altri sono solo d'aiuto.",
    "Open the guide": "Apri la guida",
    "{pdf} is only in the release archive; this opens its source, {source}.":
        "{pdf} si trova solo nell'archivio della versione; questo apre il suo sorgente, {source}.",
    "There is no guide in this folder. {pdf} comes with the release archive.":
        "In questa cartella non c'è nessuna guida. {pdf} è incluso nell'archivio della versione.",
    "GUIDE.pdf": "GUIDE.pdf",
    "docs/GUIDE.md": "docs/GUIDE.md",
    "How to update": "How to update",
    "The desktop did not open {name}. Open the file yourself: {path}":
        "Il desktop non ha aperto {name}. Apri tu il file: {path}",
    "Game data": "Dati di gioco",
    "Keyboard access": "Accesso alla tastiera",
    "Hotkey": "Tasto rapido",
    "Game log (EE.log)": "Log di gioco (EE.log)",
    "Game window": "Finestra di gioco",
    "First reward screen": "Prima schermata ricompense",
    "Your inventory": "Il tuo inventario",
    "Program parts": "Componenti",
    "Done": "Fatto",
    "To do": "Da fare",
    "Note": "Nota",
    "Check": "Controlla",
    "Done.": "Fatto.",
    "Failed: {message}": "Non riuscito: {message}",
    "{done} of {total} required steps done. Next: {step}.":
        "{done} di {total} passi obbligatori completati. Prossimo: {step}.",
    "All required steps are done. Start a relic mission in Warframe and press {key} on the reward screen; the result appears on the Rewards page.":
        "Tutti i passi obbligatori sono completati. Avvia una missione con reliquia in Warframe e premi {key} sulla schermata delle ricompense; il risultato appare nella pagina Ricompense.",
    "today": "oggi",
    "Game data is loaded (last updated {stamp}, {age}).":
        "I dati di gioco sono caricati (ultimo aggiornamento {stamp}, {age}).",
    "That is older than {days} days; the button fetches what is new.":
        "Sono più vecchi di {days} giorni; il pulsante scarica le novità.",
    "Download game data": "Scarica i dati di gioco",
    "Update game data": "Aggiorna i dati di gioco",
    "The tool needs the names of Warframe's items and relics to recognise what the reward screen shows. The button downloads them from Digital Extremes, the game's maker. It needs an internet connection.":
        "Il programma ha bisogno dei nomi degli oggetti e delle reliquie di Warframe per riconoscere ciò che mostra la schermata delle ricompense. Il pulsante li scarica da Digital Extremes, l'azienda che crea il gioco. Serve una connessione a internet.",
    "The last attempt failed: {error}. Check the connection and press the button again.":
        "L'ultimo tentativo non è riuscito: {error}. Controlla la connessione e premi di nuovo il pulsante.",
    "The bundled parts load, and the system has what they borrow from it.":
        "I componenti inclusi si caricano e il sistema ha ciò che prendono in prestito da esso.",
    "The tool can read the keyboard, so it hears your hotkey while Warframe is in front.":
        "Il programma può leggere la tastiera, quindi sente il tuo tasto rapido mentre Warframe è in primo piano.",
    'You are in the "input" group, but this login session started before that. Log out of the desktop and log in again, once. Nothing else is needed.':
        "Sei nel gruppo “input”, ma questa sessione è iniziata prima. Esci dal desktop e accedi di nuovo, una sola volta. Non serve altro.",
    'Linux only lets a program read raw key presses if your user is in the "input" group. The tool needs that to hear the hotkey while Warframe has the focus. That is a wide permission: every program you run can then read all keystrokes. Run this command once in a terminal, then log out of the desktop and log in again:':
        "Linux permette a un programma di leggere direttamente i tasti premuti solo se il tuo utente è nel gruppo “input”. Il programma ne ha bisogno per sentire il tasto rapido mentre Warframe è attivo. È un permesso ampio: ogni programma che avvii potrà leggere tutti i tasti premuti. Esegui questo comando una volta in un terminale, poi esci dal desktop e accedi di nuovo:",
    "The bundled Python package evdev does not load, so the tool cannot read keys. Unpack the archive again and run ./install.sh from it.":
        "Il pacchetto Python evdev incluso non si carica, quindi il programma non può leggere i tasti. Estrai di nuovo l'archivio ed esegui ./install.sh da lì.",
    "The Python package python-evdev is not installed, so the tool cannot read keys. ./install.sh installs it; so does the package manager (package name: python-evdev).":
        "Il pacchetto Python python-evdev non è installato, quindi il programma non può leggere i tasti. ./install.sh lo installa; lo fa anche il gestore dei pacchetti (nome del pacchetto: python-evdev).",
    "Copy": "Copia",
    "The hotkey is {key}. Press it on the reward screen while Warframe is in front. You can choose another key at any time.":
        "Il tasto rapido è {key}. Premilo sulla schermata delle ricompense mentre Warframe è in primo piano. Puoi scegliere un altro tasto in qualsiasi momento.",
    "Choose the key you will press on Warframe's reward screen, for example F8 or Pause. Pick one the game does not use. Press the button, then the key.":
        "Scegli il tasto che premerai sulla schermata delle ricompense di Warframe, per esempio F8 o Pause. Scegline uno che il gioco non usa. Premi il pulsante, poi il tasto.",
    '"{key}" is not a key name the tool knows. Press the button and then the key, instead of typing it.':
        "“{key}” non è un nome di tasto che il programma conosce. Premi il pulsante e poi il tasto, invece di scriverne il nome.",
    "{key} is set, but it cannot be checked without python-evdev (see Keyboard access).":
        "{key} è impostato, ma non si può verificare senza python-evdev (vedi Accesso alla tastiera).",
    "Found, last written {when}. With it the tool knows which relics your squad opened.":
        "Trovato, ultima scrittura {when}. Grazie a esso il programma sa quali reliquie ha aperto la tua squadra.",
    "The game log is not where the settings say, but the tool found it in your Steam libraries. Use it, and the tool knows which relics your squad opened.":
        "Il log di gioco non è dove indicato nelle impostazioni, ma il programma l'ha trovato nelle tue librerie di Steam. Usalo, e il programma saprà quali reliquie ha aperto la tua squadra.",
    "Found elsewhere": "Trovato altrove",
    "The tool did not find the game log at the path in the settings (below). Warframe writes it when it runs, so start the game once. If the game is not installed through Steam, or sits in an unusual place, choose the file yourself. Without it the tool still works, but it is less sure about the names.":
        "Il programma non ha trovato il log di gioco nel percorso delle impostazioni (sotto). Warframe lo scrive mentre è in esecuzione, quindi avvia il gioco una volta. Se il gioco non è installato tramite Steam, o si trova in una posizione insolita, scegli tu il file. Senza di esso il programma funziona comunque, ma è meno sicuro dei nomi.",
    "Not found": "Non trovato",
    "Use this file": "Usa questo file",
    "Could not save: {error}": "Impossibile salvare: {error}",
    "Choose Warframe's EE.log": "Scegli l'EE.log di Warframe",
    "Log files (*.log);;All files (*)": "File di log (*.log);;Tutti i file (*)",
    "Warframe is running and the tool finds its window ({width}x{height}).":
        "Warframe è in esecuzione e il programma trova la sua finestra ({width}x{height}).",
    "Start Warframe to check that the tool finds its window. This is only a check, nothing is needed here.":
        "Avvia Warframe per controllare che il programma trovi la sua finestra. È solo un controllo, qui non serve fare nulla.",
    "Not running": "Non in esecuzione",
    "No display": "Nessun display",
    "The game window could not be looked for: {detail}":
        "Impossibile cercare la finestra di gioco: {detail}",
    "press {key}": "premi {key}",
    "press your hotkey": "premi il tuo tasto rapido",
    "Do a relic run and {press} on the reward screen. The tool reads it and shows here how many names it recognised. Nothing needs setting up for this: calibrate only if the names come out wrong, the default regions fit a 16:9 window.":
        "Fai una missione con reliquia e {press} sulla schermata delle ricompense. Il programma la legge e mostra qui quanti nomi ha riconosciuto. Non serve configurare nulla: calibra solo se i nomi risultano sbagliati, le aree predefinite vanno bene per una finestra 16:9.",
    "Waiting": "In attesa",
    "{recognised} of {total} names recognised ({age}). There is nothing to calibrate unless names you can read on the reward screen come out wrong.":
        "{recognised} nomi su {total} riconosciuti ({age}). Non c'è nulla da calibrare, a meno che nomi che riesci a leggere sulla schermata delle ricompense risultino sbagliati.",
    "The last reward screen could not be read":
        "Impossibile leggere l'ultima schermata delle ricompense",
    "0 of {total} names recognised on the last reward screen":
        "0 nomi su {total} riconosciuti nell'ultima schermata delle ricompense",
    "{what} ({age}). If it was a reward screen and you can read the names on it, the tool is probably looking in the wrong place; calibrating on this very screen takes one dragged box. If it was not a reward screen, press the hotkey on one instead.":
        "{what} ({age}). Se era una schermata delle ricompense e riesci a leggerne i nomi, il programma sta probabilmente guardando nel posto sbagliato; per calibrare su questa stessa schermata basta disegnare 1 riquadro. Se non era una schermata delle ricompense, premi invece il tasto rapido su una di esse.",
    "Calibrate with this screen": "Calibra con questa schermata",
    "Import your inventory. Without it the tool does not know what you already have, so it cannot say which reward you still need. The Import page reads a recording or screenshots of your inventory: Choose recording... or Choose folder...":
        "Importa il tuo inventario. Senza, il programma non sa cosa possiedi già e non può dire quale ricompensa ti serve ancora. La pagina Importa legge una registrazione o degli screenshot del tuo inventario: Scegli registrazione... o Scegli cartella...",
    "Not yet": "Non ancora",
    "Import your inventory": "Importa l'inventario",
    "{detail}. A new import replaces these numbers.":
        "{detail}. Una nuova importazione sostituisce questi numeri.",
    "Import again": "Importa di nuovo",

    # -- what readiness and its helpers find (Setup, `wf doctor` in English) --
    "not found ({hint})": "non trovato ({hint})",
    "could not run tesseract --list-langs": "impossibile eseguire tesseract --list-langs",
    "language data present": "dati della lingua presenti",
    "missing ({hint})": "mancante ({hint})",
    "not found ({hint}): no desktop notification":
        "non trovato ({hint}): nessuna notifica sul desktop",
    "not found: the game window cannot be captured":
        "non trovato: la finestra di gioco non può essere catturata",
    "does not load: {error}": "non si carica: {error}",
    "the window may not open on a Wayland desktop":
        "la finestra potrebbe non aprirsi su un desktop Wayland",
    "the overlays will not work": "gli overlay non funzioneranno",
    "{file} is not there: {effect}": "{file} non c'è: {effect}",
    "its system libraries cannot be checked (no ldd)":
        "le sue librerie di sistema non si possono controllare (manca ldd)",
    "system libraries missing: {libraries} - {effect}":
        "librerie di sistema mancanti: {libraries} - {effect}",
    "system libraries present": "librerie di sistema presenti",
    "all parts present": "tutti i componenti presenti",
    "{name}: {text}": "{name}: {text}",
    "part of this download: unpack the archive again":
        "parte di questo download: estrai di nuovo l'archivio",
    "package {package}": "pacchetto {package}",
    "'{package}' of your system, not part of this download":
        "“{package}” del tuo sistema, non fa parte di questo download",
    "download the game data": "scarica i dati di gioco",
    "not built yet - Setup -> Download game data":
        "non ancora creato - Configurazione -> Scarica i dati di gioco",
    "built, but no update time recorded": "creato, ma senza data di aggiornamento registrata",
    "{detail}, older than the {days}-day reminder":
        "{detail}, più vecchi del promemoria di {days} giorni",
    "python-evdev missing": "python-evdev mancante",
    "install python-evdev": "installa python-evdev",
    "{count} readable input device(s)": "{count} dispositivi di input leggibili",
    "member of 'input', but not active yet - log out and back in":
        "membro di “input”, ma non ancora attivo - esci e accedi di nuovo",
    "log out and back in so keyboard access starts":
        "esci e accedi di nuovo per attivare l'accesso alla tastiera",
    "not a member of 'input'; the hotkey cannot read input devices":
        "non fa parte di “input”; il tasto rapido non può leggere i dispositivi di input",
    "give yourself keyboard access": "concediti l'accesso alla tastiera",
    "no readable key device": "nessun dispositivo con tasti leggibile",
    "no keyboard device could be read": "impossibile leggere una tastiera",
    "none configured": "nessuno configurato",
    "choose a hotkey": "scegli un tasto rapido",
    "{key} (not validated, python-evdev missing)":
        "{key} (non verificato, python-evdev mancante)",
    "choose the hotkey again": "scegli di nuovo il tasto rapido",
    "not found at {path}": "non trovato in {path}",
    "no DISPLAY, cannot look": "manca DISPLAY, impossibile cercare",
    "not found - game not running?": "non trovata - il gioco non è in esecuzione?",
    "nothing imported yet": "non ancora importato nulla",
    "import your inventory": "importa il tuo inventario",
    "date unknown": "data sconosciuta",
    'KDE holds notifications back while a fullscreen window has focus, so the recommendation does not appear while the game is in front. To change that: System Settings > Notifications, Do Not Disturb mode, Enable automatically: untick "While a fullscreen application is focused".':
        "KDE trattiene le notifiche mentre è attiva una finestra a schermo intero, quindi il consiglio non appare mentre il gioco è in primo piano. Per cambiarlo: System Settings > Notifications, Do Not Disturb mode, Enable automatically: togli la spunta a “While a fullscreen application is focused”.",
    "English": "Inglese",
    "German": "Tedesco",
    "French": "Francese",
    "Spanish": "Spagnolo",
    "Italian": "Italiano",
    "Portuguese": "Portoghese",
    "Polish": "Polacco",
    "Turkish": "Turco",
    "The {language} names of the game are not downloaded yet; update the game data":
        "I nomi del gioco in {language} non sono ancora scaricati; aggiorna i dati di gioco",
    "Tesseract's {language} data is missing ({hint})":
        "Mancano i dati di Tesseract per {language} ({hint})",

    # -- shared building blocks ----------------------------------------------
    "All": "Tutti",
    "click to show": "clicca per mostrare",

    # -- the Rewards page ----------------------------------------------------
    "Open Setup": "Apri Configurazione",
    "Best on your shelf": "Il meglio che hai",
    "Closest to finishing": "Quasi completati",
    'Which did you take?  ·  press "I took this" on its card':
        "Quale hai preso?  ·  premi “L'ho preso” sulla sua scheda",
    "or type what you took": "o scrivi cosa hai preso",
    "Which relic was yours?": "Qual era la tua reliquia?",
    "Which {relic} did you refine?": "Quale {relic} hai rifinito?",
    "Which {relic} was yours?": "Quale {relic} era la tua?",
    '<a href="folder">Picture kept: {name}</a>':
        "<a href=\"folder\">Immagine conservata: {name}</a>",
    "Not ready  ·  {todo}": "Non pronto  ·  {todo}",
    "Ready  ·  press {key} on the reward screen":
        "Pronto  ·  premi {key} sulla schermata delle ricompense",
    "No relic recorded here can drop a piece you still need. Import your relics, or this page will only ever be useful after the run rather than before it.":
        "Nessuna reliquia registrata qui può dare un pezzo che ti serve ancora. Importa le tue reliquie, altrimenti questa pagina sarà utile solo dopo la missione e non prima.",
    "vaulted": "nel Vault",
    "<span style='color:{good}'>{percent}</span> chance of a part you need · <span style='color:{dim}'>{wants}</span>":
        "<span style='color:{good}'>{percent}</span> di probabilità di una parte che ti serve · <span style='color:{dim}'>{wants}</span>",
    "Nothing is close to finished. Import your inventory and this fills itself in.":
        "Niente è vicino al completamento. Importa il tuo inventario e questo si riempie da solo.",
    "no {name} is recorded as held": "nessuna {name} risulta posseduta",
    "none of the relics in play is recorded as held":
        "nessuna delle reliquie in gioco risulta posseduta",
    "{feedback}  ·  no relic taken off the shelf — {reason}":
        "{feedback}  ·  nessuna reliquia tolta dalle tue — {reason}",
    "{feedback}  ·  run as {relic}": "{feedback}  ·  usata come {relic}",
    "{feedback}  ·  no click seen, taken as your own card": "{feedback}  ·  nessun clic visto, presa come la tua scheda",
    "RESCAN — {hotkey}": "RILEGGI — {hotkey}",
    "RESCAN": "RILEGGI",
    "The last one was never recorded — nothing was added for it. ({name} was the pick.)":
        "L'ultima non è mai stata registrata — non è stato aggiunto nulla. ({name} era la scelta.)",
    "None of them read. If this keeps happening the capture is looking in the wrong place — Settings → Capture → Calibrate reward regions.":
        "Non è stato letto nessuno. Se continua a succedere, la cattura guarda nel posto sbagliato — Impostazioni → Cattura → Calibra le aree delle ricompense.",
    "{advice}  Saw: {seen}": "{advice}  Letto: {seen}",
    "Nothing on this screen was recognised. If you can read the names on it yourself, the regions are probably not where your screen has them: calibrating on this very screen takes one dragged box. If it was not a reward screen, ignore this.":
        "Non è stato riconosciuto nulla su questa schermata. Se tu riesci a leggerne i nomi, probabilmente le aree non sono dove si trovano sul tuo schermo: per calibrare su questa stessa schermata basta disegnare 1 riquadro. Se non era una schermata delle ricompense, ignora questo messaggio.",
    "This screen could not be read. If it was a reward screen, calibrating on this very screen takes one dragged box; if not, ignore this.":
        "Impossibile leggere questa schermata. Se era una schermata delle ricompense, per calibrare su di essa basta disegnare 1 riquadro; altrimenti ignora questo messaggio.",
    "Not recognised — type the name instead.":
        "Non riconosciuto — scrivi il nome.",
    "Recorded: {name} (+1)": "Registrato: {name} (+1)",
    "Recorded: {name}": "Registrato: {name}",
    "Clicking another card moves this rather than adding to it.":
        "Cliccando un'altra scheda la scelta si sposta, non si aggiunge.",
    "No part called {typed} — closest is {closest}":
        "Nessuna parte chiamata {typed} — la più simile è {closest}",
    "No part called {typed}": "Nessuna parte chiamata {typed}",

    # -- the capture and hotkey checks (Settings) ----------------------------
    "Relic": "Reliquia",
    "Relics in play": "Reliquie in gioco",
    "The Rewards page fills when the hotkey reads a reward screen. This shows what it is doing and lets you test it without waiting for a reward screen.":
        "La pagina Ricompense si riempie quando il tasto rapido legge una schermata delle ricompense. Qui si vede cosa sta facendo e puoi provarlo senza aspettare una schermata delle ricompense.",
    "The panel could not be created — check the log printed at startup. Nothing on this page will work until that is fixed.":
        "Impossibile creare il pannello — controlla il log stampato all'avvio. Nulla in questa pagina funzionerà finché non è risolto.",
    "(not configured)": "(non configurato)",
    "(not set)": "(non impostato)",
    "checking…": "controllo…",
    "Trigger test capture": "Cattura di prova",
    "Log": "Log",
    "found, {width}x{height}": "trovata, {width}x{height}",
    "the log names relics this database does not know — run an update":
        "il log nomina reliquie che questo database non conosce — esegui un aggiornamento",
    "none in the log yet — matching falls back to every prime part, which still works but is less certain":
        "ancora nessuna nel log — il confronto ripiega su tutte le parti prime, che funziona ma è meno sicuro",
    "log unreadable: {error}": "log illeggibile: {error}",
    "{detail} — Setup tests that the key arrives. If it does nothing in the game, the button below bypasses it.":
        "{detail} — Configurazione verifica che il tasto arrivi. Se nel gioco non fa nulla, il pulsante qui sotto lo aggira.",
    "{detail} — choose it on the Setup page":
        "{detail} — sceglilo nella pagina Configurazione",

    # -- one relic -----------------------------------------------------------
    "Common": "Comune",
    "Uncommon": "Non comune",
    "Rare": "Rara",
    "not tracked": "non seguito",
    "NEED  {held} of {need}": "SERVE  {held} di {need}",
    "built": "costruito",
    "have {held} of {need}": "ne hai {held} di {need}",
    "have {held}": "ne hai {held}",
    "vaulted — no more of these will drop": "nel Vault — non ne usciranno più",
    "available — still drops": "disponibile — esce ancora",
    "{count} held": "possedute: {count}",
    "none held": "nessuna posseduta",
    "odds shown for {refinement}": "probabilità mostrate per {refinement}",
    "On the shelf: {spread}": "Le tue: {spread}",
    "Reward": "Ricompensa",
    "Belongs to": "Appartiene a",
    "Rarity": "Rarità",
    "Chance": "Probabilità",
    "You": "Tu",
    "(unresolved)": "(non risolto)",

    # -- choosing the key ----------------------------------------------------
    "Test the key": "Prova il tasto",
    "Cancelled.": "Annullato.",
    "Cancel": "Annulla",
    "Stop testing": "Ferma la prova",
    "Press the key you want to use, now. {key} cancels.":
        "Premi ora il tasto che vuoi usare. {key} annulla.",
    "Choose a key first.": "Prima scegli un tasto.",
    "Press {key} now to check that it arrives.":
        "Premi ora {key} per controllare che arrivi.",
    "Received {name}. This key arrives.": "Ricevuto {name}. Questo tasto arriva.",
    "That was {name}; the hotkey is {key}. Press {key}.":
        "Era {name}; il tasto rapido è {key}. Premi {key}.",
    "Could not save the key: {error}": "Impossibile salvare il tasto: {error}",
    "{name} is saved. Press it now to check that it arrives.":
        "{name} è salvato. Premilo ora per controllare che arrivi.",
    '{problem} Setup, "Keyboard access", says what to do.':
        "{problem} Configurazione, “Accesso alla tastiera”, spiega cosa fare.",
    "No key was pressed. Try again.":
        "Nessun tasto premuto. Riprova.",
    'No key was pressed. Press "Test the key" to try again.':
        "Nessun tasto premuto. Premi “Prova il tasto” per riprovare.",
    "python-evdev is not installed, so keys cannot be read":
        "python-evdev non è installato, quindi i tasti non si possono leggere",
    "cannot list input devices ({error})":
        "impossibile elencare i dispositivi di input ({error})",
    "no readable input device — is this account in the 'input' group?":
        "nessun dispositivo di input leggibile — questo account è nel gruppo “input”?",
    "Game window not found (class {name}).":
        "Finestra di gioco non trovata (classe {name}).",

    # -- the overlay ---------------------------------------------------------
    "The overlay could not open its socket: {error}":
        "L'overlay non ha potuto aprire il suo socket: {error}",
    "The overlay reported: {message}": "L'overlay ha segnalato: {message}",
    "The overlay helper could not be started ({program}): {error}":
        "Impossibile avviare il processo dell'overlay ({program}): {error}",
    "The overlay helper did not answer within {seconds} seconds.":
        "Il processo dell'overlay non ha risposto entro {seconds} secondi.",
    "The overlay helper stopped: {reason}": "Il processo dell'overlay si è fermato: {reason}",
    "The overlay helper stopped (exit code {code}).":
        "Il processo dell'overlay si è fermato (codice di uscita {code}).",
    "The overlay helper ended before it connected.":
        "Il processo dell'overlay è terminato prima di connettersi.",
    "The overlay helper did not confirm in time.":
        "Il processo dell'overlay non ha confermato in tempo.",

    # -- calibrating ---------------------------------------------------------
    "Click the picture, then fit with the keyboard: arrow keys move by 1 pixel (with Ctrl by 10), Shift + arrows change the size, Alt + Left/Right change the gap between the cards, Tab switches between the red card and the green name band (Ctrl + Tab leaves the picture). The three small windows below the picture show the card's corner, the gap and the band's corner at 4x.":
        "Clicca sull'immagine, poi regola con la tastiera: le frecce spostano di 1 pixel (con Ctrl di 10), Shift + frecce cambiano la dimensione, Alt + Sinistra/Destra cambiano lo spazio tra le schede, Tab passa tra la scheda rossa e la fascia verde del nome (Ctrl + Tab lascia l'immagine). Le tre piccole finestre sotto l'immagine mostrano l'angolo della scheda, lo spazio e l'angolo della fascia ingranditi 4x.",
    "Calibrate the reward regions": "Calibra le aree delle ricompense",
    "Use the measured values": "Usa i valori misurati",
    "Remove your own reward-row values from config.toml, so the values measured for the program apply again.":
        "Rimuovi da config.toml i tuoi valori per la riga delle ricompense, così tornano validi quelli misurati per il programma.",
    "Adjusting:": "Stai regolando:",
    "the red card": "la scheda rossa",
    "the green name band": "la fascia verde del nome",
    "Gap between cards:": "Spazio tra le schede:",
    "Cards on this screen:": "Schede in questa schermata:",
    "Capture the game window": "Cattura la finestra di gioco",
    "Load a screenshot...": "Carica uno screenshot...",
    "Start from the current regions": "Parti dalle aree attuali",
    "Put the red card, the gap and the green band where the regions in effect now lie, to fit them from there.":
        "Mette la scheda rossa, lo spazio e la fascia verde dove si trovano le aree ora in vigore, per regolarle da lì.",
    "Read the names": "Leggi i nomi",
    "Crop the name regions out of this picture and read them, so the regions can be checked here rather than mid-mission.":
        "Ritaglia le aree dei nomi da questa immagine e le legge, così puoi controllarle qui invece che durante la missione.",
    "Mark again": "Segna di nuovo",
    "Save": "Salva",
    "Close": "Chiudi",
    "No picture yet.": "Ancora nessuna immagine.",
    'A picture comes from a relic run: do one, press {key} on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "L'immagine arriva da una missione con reliquia: fanne una, premi {key} sulla schermata delle ricompense e torna qui. Questa finestra offrirà allora quella schermata con “Usa l'ultima schermata ricompense”.",
    'A picture comes from a relic run: do one, press your hotkey (see Setup) on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "L'immagine arriva da una missione con reliquia: fanne una, premi il tuo tasto rapido (vedi Configurazione) sulla schermata delle ricompense e torna qui. Questa finestra offrirà allora quella schermata con “Usa l'ultima schermata ricompense”.",
    'Or, with Warframe open on a reward screen, "Capture the game window"; or "Load a screenshot..." of the game window alone.':
        "Oppure, con Warframe aperto su una schermata delle ricompense, “Cattura la finestra di gioco”; o “Carica uno screenshot...” della sola finestra di gioco.",
    "Calibrating is only needed when the names come out wrong. The default regions are measured for a 16:9 window.":
        "Calibrare serve solo quando i nomi risultano sbagliati. Le aree predefinite sono misurate per una finestra 16:9.",
    "Use the last reward screen ({age})": "Usa l'ultima schermata ricompense ({age})",
    "it could not be read at all": "non è stato possibile leggerla",
    "{recognised} of {total} names were recognised":
        "{recognised} nomi su {total} riconosciuti",
    "The last reward screen the hotkey read ({age}; {how}). It is the whole game window, kept in memory only.":
        "L'ultima schermata delle ricompense letta dal tasto rapido ({age}; {how}). È l'intera finestra di gioco, conservata solo in memoria.",
    "Game not found": "Gioco non trovato",
    "No window of class {name} is open.\n\nOpen Warframe on a reward screen, or load a screenshot instead.":
        "Nessuna finestra di classe {name} è aperta.\n\nApri Warframe su una schermata delle ricompense, oppure carica uno screenshot.",
    "Capture failed": "Cattura non riuscita",
    "The game window, captured just now.": "La finestra di gioco, catturata proprio ora.",
    "A screenshot of a reward screen": "Uno screenshot di una schermata delle ricompense",
    "Images (*.png *.jpg *.jpeg *.bmp);;All files (*)":
        "Immagini (*.png *.jpg *.jpeg *.bmp);;Tutti i file (*)",
    "Image too large": "Immagine troppo grande",
    "Not an image": "Non è un'immagine",
    "Could not read {path}.": "Impossibile leggere {path}.",
    "Loaded from {path}.": "Caricata da {path}.",
    "The game window is {window} and this picture is {picture}.":
        "La finestra di gioco è {window} e questa immagine è {picture}.",
    "This picture is {picture}, which is not the shape of a game window (the game is not running, so it cannot be compared with it).":
        "Questa immagine è {picture}, che non ha la forma di una finestra di gioco (il gioco non è in esecuzione, quindi non si può confrontare).",
    "{problem} The regions are measured as fractions of the game window, so the picture must show the game and nothing else — not the whole desktop, not a second monitor, not a window frame. Take the screenshot of the game window alone, or use the last reward screen instead.":
        "{problem} Le aree sono misurate come frazioni della finestra di gioco, quindi l'immagine deve mostrare il gioco e nient'altro — non l'intero desktop, non un secondo monitor, non la cornice di una finestra. Fai lo screenshot della sola finestra di gioco, oppure usa l'ultima schermata delle ricompense.",
    "Mark the leftmost reward card": "Segna la scheda più a sinistra",
    "Drag a box around the whole first reward on the left - artwork and name, without the coloured bar below it. The name band (green) and the other cards (orange) appear at once; then fit them with the keys.":
        "Trascina un riquadro intorno all'intera prima ricompensa a sinistra - immagine e nome, senza la barra colorata sotto. La fascia del nome (verde) e le altre schede (arancioni) appaiono subito; poi regolale con i tasti.",
    "Fit it, then save": "Regola, poi salva",
    "{key}: yours {value}, measured {builtin}":
        "{key}: il tuo {value}, misurato {builtin}",
    "The tool is using your own calibration from config.toml, not the measured values:\n{lines}":
        "Il programma usa la tua calibrazione di config.toml, non i valori misurati:\n{lines}",
    "Use the measured values?": "Usare i valori misurati?",
    "These lines are removed from [regions.reward] in\n{path}:\n\n{lines}":
        "Queste righe vengono rimosse da [regions.reward] in\n{path}:\n\n{lines}",
    "A tile width of {value} of the window is unusual. Four tiles should span roughly half the screen.":
        "Una larghezza di riquadro di {value} della finestra è insolita. Quattro riquadri dovrebbero occupare circa metà dello schermo.",
    "The row would be centred at {value}, which is a long way off centre. Did the first box land on the leftmost tile?":
        "La riga sarebbe centrata a {value}, molto lontano dal centro. Il primo riquadro è finito sulla scheda più a sinistra?",
    'The red frame is the first card, the orange ones the rest of the row, the green band is where the names are read (both lines of a wrapped name). Check the numbers below, then "Read the names" and save.':
        "La cornice rossa è la prima scheda, quelle arancioni il resto della riga, la fascia verde è dove si leggono i nomi (entrambe le righe di un nome a capo). Controlla i numeri qui sotto, poi “Leggi i nomi” e salva.",
    "card x {x}, y {y}, {w} x {h} px  ·  gap {gap} px  ·  name band y {band_y}, {band_height} px high  (picture {width} x {height})":
        "scheda x {x}, y {y}, {w} x {h} px  ·  spazio {gap} px  ·  fascia del nome y {band_y}, alta {band_height} px  (immagine {width} x {height})",
    "Reading...": "Lettura...",
    "Could not read: {error}": "Impossibile leggere: {error}",
    "(nothing)": "(niente)",
    "{problem}\n\nSave these regions anyway?":
        "{problem}\n\nSalvare comunque queste aree?",
    "Saved": "Salvato",
    "The reward regions are written to config.toml and are in effect now. Press the hotkey on a reward screen to check them.":
        "Le aree delle ricompense sono scritte in config.toml e sono subito attive. Premi il tasto rapido su una schermata delle ricompense per controllarle.",

    # -- the Fissures page ---------------------------------------------------
    "What is open right now, and which relic on your shelf is worth taking into it.":
        "Cosa è aperto in questo momento e quale delle tue reliquie conviene portarci.",
    "{hours} h {minutes}": "{hours} h {minutes}",
    "{minutes} min": "{minutes} min",
    "Every era": "Tutte le ere",
    "All boards": "Tutti i tipi",
    "Open now": "Aperte ora",
    "Open now — unavailable": "Aperte ora — non disponibili",
    "Open now — nothing current": "Aperte ora — niente di attuale",
    "The fissure board could not be read: {error}\n\nIt will be asked again in a couple of minutes. Everything else on this page comes from your own database and is unaffected.":
        "Impossibile leggere l'elenco delle fratture: {error}\n\nSarà richiesto di nuovo tra un paio di minuti. Tutto il resto di questa pagina viene dal tuo database e non ne è toccato.",
    "Reading the board…": "Lettura dell'elenco…",
    "No fissure is open right now.": "Nessuna frattura aperta al momento.",
    "Era": "Era",
    "Node": "Nodo",
    "Mission": "Missione",
    "Board": "Tipo",
    "Ends in": "Termina tra",
    "Normal": "Normale",
    "Steel Path": "Percorso d'Acciaio",
    "Void Storms": "Tempeste Void",
    "Takes a relic of any era": "Accetta reliquie di qualsiasi era",
    "Short run — ten reactant and out": "Missione breve — dieci reagenti e via",
    "Refresh the board": "Aggiorna l'elenco",
    "The service caches for two minutes, so asking faster than that returns the same answer.":
        "Il servizio tiene i dati in cache per due minuti, quindi chiedere più spesso restituisce la stessa risposta.",
    "Chance: how likely one opening gives you a part you still need. At Radiant: the same chance if the relic were refined to Radiant. Refining raises the chance of the rare part and lowers the common ones, so it helps only when what you need is the rare part.":
        "Probabilità: quanto è probabile che una sola apertura ti dia una parte che ti serve ancora. A Radiante: la stessa probabilità se la reliquia fosse rifinita a Radiante. Rifinire aumenta la probabilità della parte rara e riduce quella delle comuni, quindi aiuta solo se ti serve la parte rara.",
    "Held": "Possedute",
    "Refinement": "Rifinitura",
    "At Radiant": "A Radiante",
    "What you want from it": "Cosa ti serve da questa",
    "Vaulted — no more of these will drop": "Nel Vault — non ne usciranno più",
    "How likely one opening gives a part you still need.":
        "Quanto è probabile che una sola apertura dia una parte che ti serve ancora.",
    "The chance of a part you still need if this relic were refined to Radiant.":
        "La probabilità di una parte che ti serve se questa reliquia fosse rifinita a Radiante.",
    "The rare part you want goes from {now} to {after}.":
        "La parte rara che vuoi passa da {now} a {after}.",
    "+{count} more": "+ altri {count}",
    "Click a relic to see everything it drops":
        "Clicca una reliquia per vedere tutto ciò che dà",
    "no sources.fissures_url is configured": "nessun sources.fissures_url è configurato",
    "{host} answered {code}": "{host} ha risposto {code}",
    "{host} did not answer with JSON": "{host} non ha risposto con JSON",
    "the fissure list came back empty": "l'elenco delle fratture è arrivato vuoto",
    "warframestat.us is behind - its board still lists a fissure that ended {minutes} minutes ago, so the fissures opened since are missing from it":
        "warframestat.us è in ritardo - il suo elenco mostra ancora una frattura finita {minutes} minuti fa, quindi mancano quelle aperte dopo",
    "warframestat.us is serving an expired board — its newest fissure ended {minutes} minutes ago":
        "warframestat.us sta fornendo un elenco scaduto — la sua frattura più recente è finita {minutes} minuti fa",

    # -- the Plan page -------------------------------------------------------
    "Ranked by vault status, then how close a set is, then ducats.":
        "Ordinati per stato del Vault, poi per quanto è vicino il set, poi per ducati.",
    "Click an item to see what it needs and what drops it":
        "Clicca un oggetto per vedere cosa serve e cosa lo dà",
    "Nothing to plan yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.":
        "Ancora niente da pianificare: i dati di gioco non sono scaricati. Apri Configurazione (in basso a sinistra) e premi “Scarica i dati di gioco”.",
    "Nothing to plan yet. Record your inventory on the Import page, or add items by hand under Collection → Add and correct.":
        "Ancora niente da pianificare. Registra il tuo inventario nella pagina Importa, o aggiungi oggetti a mano in Collezione → Aggiungi e correggi.",
    "Mastered — {mastered} of {total} tracked items":
        "Padroneggiati — {mastered} di {total} oggetti seguiti",
    "Mastery is kept when an item is sold, so this counts what has been levelled rather than what is held. The farming sections below leave mastered sets out; the missing-pieces list keeps them, dimmed.":
        "La maestria resta quando un oggetto viene venduto, quindi qui si conta ciò che è stato livellato e non ciò che si possiede. Le sezioni di farming qui sotto escludono i set padroneggiati; l'elenco dei pezzi mancanti li mantiene, attenuati.",
    "Pieces you still need — {count}": "Pezzi che ti servono ancora — {count}",
    "Pieces you still need — {shown} of {count}": "Pezzi che ti servono ancora — {shown} di {count}",
    'Every part missing from a set you have started. Sorted by how close the set is, so the top of the list is what finishes something. Sets whose mastery is already banked are dimmed and sort last at equal distance. Filters combine — two chips means both, so "Vaulted" plus "Finishes a set" is the short list worth acting on.':
        "Ogni parte mancante di un set che hai iniziato. Ordinate per quanto è vicino il set, così in cima c'è ciò che completa qualcosa. I set la cui maestria è già ottenuta sono attenuati e, a pari distanza, vanno in fondo. I filtri si combinano — due filtri significano entrambi, quindi “Nel Vault” più “Completa un set” è la breve lista su cui vale la pena agire.",
    "Every set you have started is complete.": "Tutti i set che hai iniziato sono completi.",
    "Filter by item or part name": "Filtra per nome di oggetto o parte",
    "Finishes a set": "Completa un set",
    "Mastery still open": "Maestria da ottenere",
    "Vaulted": "Nel Vault",
    "Mastery already banked": "Maestria già ottenuta",
    "Everything": "Tutto",
    "Part": "Parte",
    "Set": "Set",
    "Need": "Servono",
    "Vault": "Vault",
    "Relics held": "Reliquie possedute",
    "available": "disponibile",
    "Category": "Categoria",
    "Pieces": "Pezzi",
    "Built it?": "Costruito?",
    "Built it": "Costruito",
    "Take the pieces off the shelf and put a copy in the arsenal.":
        "Toglie i pezzi dalle tue scorte e mette una copia nell'Arsenale.",
    "Click a set to see its pieces, or a heading to reorder them":
        "Clicca un set per vederne i pezzi, o un'intestazione per riordinare",
    "No pieces of this set are recorded, so there is nothing for the foundry to take.":
        "Nessun pezzo di questo set è registrato, quindi la fucina non ha nulla da prendere.",
    "The foundry takes these:\n\n{listing}\n\n{name} goes into the arsenal. Mastery comes later — a fresh build is rank 0 and the profile import notices when it reaches 30.":
        "La fucina prende questi:\n\n{listing}\n\n{name} va nell'Arsenale. La maestria arriva dopo — un oggetto appena costruito è al grado 0 e l'importazione del profilo si accorge quando arriva a 30.",

    # -- kept pictures and the grid measurement ------------------------------
    "No pictures yet": "Ancora nessuna immagine",
    "{pictures}, {day}": "{pictures}, {day}",
    "{pictures}, {first} to {last}": "{pictures}, dal {first} al {last}",
    "{missing} of {columns} columns carried no readable text in the sampled row":
        "{missing} colonne su {columns} senza testo leggibile nella riga campionata",
    "column pitch varied by {spread:.0f}px across frames — the recording may be scaled inconsistently":
        "la distanza tra le colonne è variata di {spread:.0f}px tra i fotogrammi — la registrazione potrebbe essere scalata in modo non uniforme",

    # -- settings, overlays, updates, profile and pictures ------------------
    "All files (*)": "Tutti i file (*)",
    "Dark": "Scuro",
    "Light": "Chiaro",
    "Reward overlay": "Overlay ricompense",
    "After you press the hotkey on the reward screen, the recommendation is drawn over the game itself: a frame and TAKE THIS on the card to take, and a few lines under the player names of every card (platinum price, ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick shows on it. It goes away with the reward screen, after 15 seconds at the latest. While it is shown, the desktop notification is not sent. The Rewards page stays as it is. The preview in this card shows the overlay in the chosen colours.":
        "Dopo che premi il tasto rapido sulla schermata delle ricompense, il consiglio viene disegnato sopra il gioco: una cornice e PRENDI QUESTO sulla scheda da prendere, e alcune righe sotto i nomi dei giocatori di ogni scheda (prezzo in Platinum, ducati, maestria, cosa manca) su uno sfondo proprio. Clicca nel gioco la scheda che prendi e compare una spunta. Sparisce con la schermata delle ricompense, al più tardi dopo 15 secondi. Mentre è visibile, la notifica sul desktop non viene inviata. La pagina Ricompense resta com'è. L'anteprima in questo riquadro mostra l'overlay nei colori scelti.",
    "Show the recommendation over the game": "Mostra il consiglio sopra il gioco",
    "Count the card I click as my pick": "Conta la scheda che clicco come mia scelta",
    "Count your own card (the leftmost) when you click none":
        "Conta la tua scheda (quella a sinistra) se non ne clicchi nessuna",
    "If the reward screen closes and you clicked no card, you get the reward of your own relic, the leftmost card, and it is recorded (undo on the Rewards page). Switch this off if you choose with the keyboard or a controller: the tool sees no click then.":
        "Se la schermata delle ricompense si chiude senza che tu abbia cliccato una scheda, ricevi la ricompensa della tua reliquia, la scheda a sinistra, e viene registrata (si annulla nella pagina Ricompense). Disattivalo se scegli con la tastiera o un controller: in quel caso lo strumento non vede alcun clic.",
    "While the overlay is up, left clicks in the game are read to see which card you click. A tick shows on it, the last card you click counts, and it is recorded when the overlay goes away (undo on the Rewards page). Nothing is sent to the game and nothing is stored but the card.":
        "Mentre l'overlay è visibile, i clic sinistri nel gioco vengono letti per vedere quale scheda clicchi. Compare una spunta, vale l'ultima scheda cliccata e viene registrata quando l'overlay sparisce (si annulla nella pagina Ricompense). Nulla viene inviato al gioco e non si memorizza altro che la scheda.",
    "Colours": "Colori",
    "Red frame, green text": "Cornice rossa, testo verde",
    "Orange frame, blue text (colour-blind safe)":
        "Cornice arancione, testo blu (per daltonici)",
    "Theme {name}": "Tema {name}",
    "Custom colours": "Colori personalizzati",
    "The colours of the overlay, as the preview shows them. With Custom colours every part has a field of its own. Applies the next time the overlay is drawn. The colour for the best value of a line is also used on the Rewards page.":
        "I colori dell'overlay, come li mostra l'anteprima. Con Colori personalizzati ogni parte ha un campo proprio. Si applicano la prossima volta che l'overlay viene disegnato. Il colore del valore migliore di una riga si usa anche nella pagina Ricompense.",
    "Frame of the card to take": "Cornice della scheda da prendere",
    "Best value of a line": "Valore migliore di una riga",
    "Best value of a line (also on the Rewards page)":
        "Valore migliore di una riga (anche nella pagina Ricompense)",
    "Also the colour of the best values on the Rewards page.":
        "È anche il colore dei valori migliori nella pagina Ricompense.",
    "Other lines": "Altre righe",
    "Background of the lines": "Sfondo delle righe",
    "Tick on your pick": "Spunta sulla tua scelta",
    "Preview with made-up cards, on a bright picture (left) and a dark one (right).":
        "Anteprima con schede inventate, su un'immagine chiara (a sinistra) e una scura (a destra).",
    "Example Prime Blueprint": "Example Prime Blueprint",
    "Sample Prime Barrel": "Sample Prime Barrel",
    "Practice Prime Systems": "Practice Prime Systems",
    "Test Prime Receiver": "Test Prime Receiver",
    "Pick the colour in a dialog": "Scegli il colore in una finestra",
    "Show over the last reward screen": "Mostra sull'ultima schermata ricompense",
    "Draws the last reading over the game window for 5 seconds, without checking that the reward screen is still up":
        "Disegna l'ultima lettura sopra la finestra di gioco per 5 secondi, senza controllare che la schermata delle ricompense ci sia ancora",
    "Palette grid": "Griglia tavolozza",
    "Lays a grid with the letters A to E and the numbers 1 to 18 over the colour palette in the Arsenal, so you can name a cell (for example B7) instead of counting. Put the palette on screen, press Start, then align the grid once; it stays where you lock it.":
        "Sovrappone alla tavolozza dei colori nell'Arsenale una griglia con le lettere da A a E e i numeri da 1 a 18, così puoi nominare una cella (per esempio B7) invece di contare. Porta la tavolozza sullo schermo, premi Avvia e allinea la griglia una volta; resta dove la blocchi.",
    "While aligning: drag the grid with the left mouse button. Drag the yellow square at the bottom right, or hold Shift while dragging, to change its size. The arrow keys move it by 1 pixel, with Shift they change the size; hold Ctrl for 10 pixels. Enter or a double click locks it where it is, Esc takes back what you changed.":
        "Durante l'allineamento: trascina la griglia con il tasto sinistro del mouse. Trascina il quadrato giallo in basso a destra, o tieni premuto Shift mentre trascini, per cambiarne la dimensione. Le frecce la spostano di 1 pixel, con Shift cambiano la dimensione; tieni Ctrl per 10 pixel. Invio o un doppio clic la bloccano dov'è, Esc annulla ciò che hai cambiato.",
    "Start": "Avvia",
    "Stop": "Ferma",
    "Unlock": "Sblocca",
    "Align the grid again": "Allinea di nuovo la griglia",
    "Lock": "Blocca",
    "Keep the grid where it is; clicks go through again":
        "Tiene la griglia dov'è; i clic tornano a passare",
    "Reset position": "Azzera posizione",
    "Forget the stored position and align the grid anew":
        "Dimentica la posizione salvata e allinea di nuovo la griglia",
    "Cell names": "Nomi delle celle",
    "Write each cell's name into the cell": "Scrive il nome di ogni cella nella cella",
    "Font size": "Dimensione testo",
    " pt": " pt",
    "Line opacity": "Opacità linee",
    "Could not save": "Impossibile salvare",
    "Use a colour like {example}.": "Usa un colore come {example}.",
    "Hard to read on a light picture.": "Difficile da leggere su un'immagine chiara.",
    "Hard to read on the background of the lines.":
        "Difficile da leggere sullo sfondo delle righe.",
    "Close to the colour of the other lines: the best value will not stand out.":
        "Vicino al colore delle altre righe: il valore migliore non risalterà.",
    "Hard to read on the cards of the Rewards page.":
        "Difficile da leggere sulle schede della pagina Ricompense.",
    "Best values in this colour are hard to read on the cards of the Rewards page.":
        "I valori migliori in questo colore sono difficili da leggere sulle schede della pagina Ricompense.",
    "The reward screen is gone.": "La schermata delle ricompense non c'è più.",
    "Time is up.": "Tempo scaduto.",
    "Hidden.": "Nascosto.",
    "Stopped.": "Fermato.",
    "Not shown.": "Non mostrato.",
    "The overlay could not be shown.": "Impossibile mostrare l'overlay.",
    "No reward screen has been read yet. Press the hotkey on one first.":
        "Ancora nessuna schermata delle ricompense letta. Premi prima il tasto rapido su una.",
    "Not shown": "Non mostrato",
    "The last reading found nothing to show.":
        "L'ultima lettura non ha trovato nulla da mostrare.",
    "The game window was not found.": "Finestra di gioco non trovata.",
    "Showing for 5 seconds.": "Visibile per 5 secondi.",
    "Aligning at {where}": "Allineamento a {where}",
    "The position could not be stored: {error}":
        "Impossibile salvare la posizione: {error}",
    "Shown, locked at {where}": "Mostrata, bloccata a {where}",
    "Shown over the game.": "Mostrato sopra il gioco.",
    "Rewards page": "Pagina Ricompense",
    "unavailable: {error}": "non disponibile: {error}",
    "Log files: {folder} (one per week, the last {weeks} are kept)":
        "File di log: {folder} (uno a settimana, si conservano gli ultimi {weeks})",
    "Create report": "Crea report",
    "Open reports folder": "Apri cartella report",
    "Diagnostic reports: {folder} ({count} saved, the last {keep} are kept). One text file to pass on when something is wrong; nothing is sent.":
        "Report diagnostici: {folder} ({count} salvati, si conservano gli ultimi {keep}). Un file di testo da inoltrare quando qualcosa non va; nulla viene inviato.",
    "Written: {name}": "Scritto: {name}",
    "The report could not be written:\n{message}":
        "Impossibile scrivere il report:\n{message}",
    "Cannot create {folder}:\n{error}": "Impossibile creare {folder}:\n{error}",
    "Reward regions: measured values": "Aree delle ricompense: valori misurati",
    "Reward regions: your own calibration in config.toml ({count} values)":
        "Aree delle ricompense: la tua calibrazione in config.toml ({count} valori)",
    "Detection failed": "Rilevamento non riuscito",
    "Could not query X11 windows:\n{error}":
        "Impossibile interrogare le finestre X11:\n{error}",
    "No viewable windows found.": "Nessuna finestra visibile trovata.",
    "Not a key name": "Nome di tasto non valido",
    "A piece your collection still needs": "Un pezzo che manca alla collezione",
    "Missing from a set you have not mastered yet, against a duplicate or a piece of a set you already mastered. Lines above this one weigh every reward, lines below it tell the two kinds apart as before.":
        "Manca da un set che non hai ancora padroneggiato, contro un doppione o un pezzo di un set già padroneggiato. Le righe sopra questa valutano tutte le ricompense, quelle sotto distinguono i due tipi come prima.",
    "Hard to get any other way": "Difficile da ottenere altrimenti",
    "Few or no relics left that drop it, and you hold few or none.":
        'Poche reliquie, o nessuna, lo danno ancora, e ne hai poche o nessuna.',
    "Taking it leaves the set with nothing missing.":
        "Prendendolo, al set non manca più nulla.",
    "How far the set already is": "Avanzamento del set",
    "More pieces of its set in hand beats fewer.":
        "Avere più pezzi del suo set è meglio che averne meno.",
    "Item type": "Tipo di oggetto",
    "Warframe, weapon and so on, by the numbers below.":
        "Warframe, arma e così via, secondo i numeri qui sotto.",
    "Smaller set": "Set più piccolo",
    "Fewer pieces to collect for the same progress.":
        "Meno pezzi da raccogliere per lo stesso avanzamento.",
    "Fewer relics drop it": "Meno reliquie lo danno",
    "Harder to come back for later.": "Più difficile da recuperare in seguito.",
    "Rarer drop": "Ricompensa più rara",
    "Rare before uncommon before common.": "Rara prima di non comune prima di comune.",
    "More ducats": "Più ducati",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set (duplicates, pieces of a mastered set); above it for every reward.":
        "Sotto “Un pezzo che manca alla collezione” vale solo per le ricompense che non aggiungono nulla a un set (doppioni, pezzi di un set padroneggiato); sopra vale per tutte.",
    "More platinum": "Più Platinum",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set; above it for every reward. A price counts once it is known, so the recommendation can still change a moment after the reading. Needs \"Look up platinum prices for the reward screen\".":
        "Sotto “Un pezzo che manca alla collezione” vale solo per le ricompense che non aggiungono nulla a un set; sopra vale per tutte. Un prezzo conta quando è noto, quindi il consiglio può ancora cambiare un momento dopo la lettura. Richiede “Cerca i prezzi in Platinum per le ricompense”.",
    "Platinum prices": "Prezzi in Platinum",
    "Look up platinum prices for the reward screen":
        "Cerca i prezzi in Platinum per le ricompense",
    "Order of the recommendation": "Ordine del consiglio",
    "When the Rewards page compares two options, the first line of this list that tells them apart decides. Line 1 matters most. Forma is always last.":
        "Quando la pagina Ricompense confronta due opzioni, decide la prima riga di questo elenco che le distingue. La riga 1 conta di più. Forma è sempre ultima.",
    "Matters more": "Conta di più",
    "Matters less": "Conta di meno",
    "Item type: 1 comes first. The same number means the same weight. A type that is not listed counts as Anything else.":
        "Tipo di oggetto: 1 viene primo. Lo stesso numero significa lo stesso peso. Un tipo non elencato conta come Tutto il resto.",
    "Anything else": "Tutto il resto",
    "Reset to default": "Ripristina predefiniti",
    "Quick missions": "Missioni veloci",
    "The Fissures page marks these mission types in green: short runs, ten reactant and out. Void Storms never count as quick.":
        "La pagina Fratture segna in verde questi tipi di missione: partite brevi, dieci reagenti e via. Le Tempeste Void non contano mai come veloci.",
    "Delete my inventory...": "Elimina il mio inventario...",
    "Delete everything...": "Elimina tutto...",
    "Delete your inventory?": "Eliminare il tuo inventario?",
    "Delete my inventory": "Elimina inventario",
    "Nothing deleted": "Nulla eliminato",
    "The inventory could not be deleted:\n{error}":
        "Impossibile eliminare l'inventario:\n{error}",
    "There was nothing to back up.": "Non c'era nulla di cui fare il backup.",
    "The backup is in the trash as {name}. To use it, drag it out of the trash into your home folder first.":
        "Il backup è nel cestino come {name}. Per usarlo, prima trascinalo dal cestino nella tua cartella home.",
    "The trash was not available; the backup is at\n{path}":
        "Il cestino non era disponibile; il backup è in\n{path}",
    "Inventory deleted": "Inventario eliminato",
    "Update running": "Aggiornamento in corso",
    "The game data is being updated. Wait until it has finished, then delete.":
        "I dati di gioco si stanno aggiornando. Attendi che finisca, poi elimina.",
    "Delete everything?": "Eliminare tutto?",
    "Delete everything": "Elimina tutto",
    "Not everything was deleted": "Non tutto è stato eliminato",
    "{error}\n\nThe tracker starts again now with what is left.":
        "{error}\n\nIl tracker ora si riavvia con ciò che resta.",
    "How the tracker looks, the game data behind the recommendations, how a reward screen is captured and what counts as a quick fissure. First-time steps are on the Setup page.":
        "L'aspetto del tracker, i dati di gioco alla base dei consigli, come viene catturata una schermata delle ricompense e cosa conta come frattura veloce. I primi passi sono nella pagina Configurazione.",
    "{source}   ·   Version {number}   ·   {build}   ·   {time}":
        "{source}   ·   Versione {number}   ·   {build}   ·   {time}",
    "What's new": "Novità",
    "Appearance": "Aspetto",
    "Capture": "Cattura",
    "Reset": "Ripristina",
    "Theme": "Tema",
    "Text size": "Dimensione testo",
    "{size} pt": "{size} pt",
    "Dismissed readings": "Letture scartate",
    "Forget all": "Dimentica tutte",
    "Ask about these readings again on the next import.":
        "Alla prossima importazione verrà chiesto di nuovo di queste letture.",
    "The database could not be read — use Update now below to rebuild it.":
        "Impossibile leggere il database — usa “Aggiorna ora” qui sotto per ricostruirlo.",
    "{count} reading(s) dismissed during past imports":
        "Letture scartate nelle importazioni passate: {count}",
    "none yet": "ancora nessuna",
    "Dismissals cleared": "Scarti azzerati",
    "Forgot {count} dismissed reading(s). The next import will ask about them again.":
        "Dimenticate {count} letture scartate. La prossima importazione chiederà di nuovo di esse.",
    "config: {path}": "config: {path}",
    "Reference data": "Dati di riferimento",
    "Checking...": "Controllo...",
    "Update the reference data by itself, once a day":
        "Aggiorna da solo i dati di riferimento, una volta al giorno",
    "Update now": "Aggiorna ora",
    "Force re-download": "Riscarica tutto",
    "Manifests unchanged ({count} in index) — nothing to download.":
        "File di gioco invariati ({count} nell'indice) — nulla da scaricare.",
    "Automatic (from the game's log)": "Automatica (dal log del gioco)",
    "{language} (not tried on a real game)": "{language} (non provato su un gioco vero)",
    "Game language": "Lingua del gioco",
    "The game is set to": "Il gioco è impostato su",
    "This decides how the reward screen is read and how its rewards are named, not the language of the tracker's own texts. It applies to the next reading. The names of another language come with the next game data update.":
        "Decide come viene letta la schermata delle ricompense e come sono nominate le ricompense, non la lingua dei testi del tracker. Vale dalla prossima lettura. I nomi di un'altra lingua arrivano con il prossimo aggiornamento dei dati di gioco.",
    "Interface language": "Lingua dell'interfaccia",
    "The tracker is in": "Il tracker è in",
    "Automatic (the system's language)": "Automatica (lingua del sistema)",
    "{language} (translated by machine, not proofread)":
        "{language} (tradotto automaticamente, non revisionato)",
    "This decides the language of the tracker's own window, overlay and messages; the names of things in the game follow the game language below. It is read when the tracker starts.":
        "Decide la lingua della finestra, dell'overlay e dei messaggi del tracker; i nomi degli elementi del gioco seguono la lingua del gioco qui sotto. Viene letta all'avvio del tracker.",
    "Restart now": "Riavvia ora",
    "After a restart the tracker is in {language}.":
        "Dopo il riavvio il tracker sarà in {language}.",
    "The game data is being updated. Wait until it has finished, then restart.":
        "I dati di gioco si stanno aggiornando. Attendi che finisca, poi riavvia.",
    "Restart the tracker?": "Riavviare il tracker?",
    "What the Import page has read and not yet written is lost.":
        "Ciò che la pagina Importa ha letto e non ancora scritto va perso.",
    "Restart": "Riavvia",
    "the answer is larger than {limit} bytes":
        "la risposta è più grande di {limit} byte",
    "set by the variable {name}, which wins over the setting":
        "impostata dalla variabile {name}, che prevale sull'impostazione",
    "chosen in Settings": "scelta in Impostazioni",
    "the system's language": "lingua del sistema",
    "default, the system's language is none the tracker has":
        "predefinita, la lingua del sistema non è tra quelle del tracker",
    "Downloading {count} manifest(s)...":
        "Scaricamento di {count} file di gioco...",
    "In use: {language}.": "In uso: {language}.",
    "Program updates": "Aggiornamenti del programma",
    "Look for a new version of the tool by itself, once a day":
        "Cerca da solo una nuova versione del programma, una volta al giorno",
    "This asks GitHub, where the tool is published, for the number of the newest release - one request, nothing is sent about you, nothing is downloaded or installed. When there is a newer one, a notice with a link appears at the top of the window.":
        "Chiede a GitHub, dove il programma è pubblicato, il numero della versione più recente - una sola richiesta, nulla viene inviato su di te, nulla viene scaricato o installato. Se ce n'è una più nuova, in cima alla finestra appare un avviso con un link.",
    "Check for updates": "Cerca aggiornamenti",
    "Could not start a check.": "Impossibile avviare il controllo.",
    "Version {version} is available (you have {current}). See the notice at the top of the window.":
        "È disponibile la versione {version} (hai la {current}). Vedi l'avviso in cima alla finestra.",
    "You are up to date: {version}.": "Sei aggiornato: {version}.",
    "Could not check: {message}.": "Impossibile controllare: {message}.",
    "Detect...": "Rileva...",
    "{language} NAMES NOT UPDATED: {error}":
        "NOMI IN {language} NON AGGIORNATI: {error}",
    "Calibrate reward regions...": "Calibra le aree delle ricompense...",
    "One dragged box on a screenshot of a reward screen, and the Rewards page knows where to look — with a test that reads the names back before you trust it.":
        "Basta disegnare 1 riquadro su uno screenshot di una schermata delle ricompense e la pagina Ricompense sa dove guardare — con una prova che rilegge i nomi prima che tu ti fidi.",
    "Show the recommendation as a desktop notification":
        "Mostra il consiglio come notifica sul desktop",
    "Save capture settings": "Salva impostazioni cattura",
    "Building database...": "Creazione del database...",
    "Reward pictures": "Immagini delle ricompense",
    "Keep a picture of every reward screen":
        "Conserva un'immagine di ogni schermata delle ricompense",
    "Folder": "Cartella",
    "Choose folder...": "Scegli cartella...",
    "Open folder": "Apri cartella",
    "never": "mai",
    " days": " giorni",
    "Applying vault status from DE's drop tables...":
        "Applicazione dello stato del Vault dalle tabelle di drop di DE...",
    "One picture per reading, one folder per day, about 1.3 MB each at 4K. The pictures show the whole game window, so your squad's names are on them. Use them to look back at what was on the screen, or to measure the reading regions. Old day folders are moved to the trash when the program starts, but only those that hold nothing except these pictures.":
        "Un'immagine per lettura, una cartella al giorno, circa 1,3 MB ciascuna a 4K. Le immagini mostrano l'intera finestra di gioco, quindi contengono i nomi della tua squadra. Usale per rivedere cosa c'era sullo schermo, o per misurare le aree di lettura. Le vecchie cartelle giornaliere vengono spostate nel cestino all'avvio del programma, ma solo quelle che non contengono altro che queste immagini.",
    "No folder chosen": "Nessuna cartella scelta",
    "Folder for the reward pictures": "Cartella per le immagini delle ricompense",
    "Could not open": "Impossibile aprire",
    "VAULT STATUS NOT UPDATED: {error}": "STATO DEL VAULT NON AGGIORNATO: {error}",
    "No reference data yet, or it could not be read. Update now will fetch and rebuild it.":
        "Ancora nessun dato di riferimento, o non leggibile. “Aggiorna ora” lo scaricherà e ricostruirà.",
    "Reference data has never been downloaded. Click \"Update now\" to fetch the game's item and relic data before using the tool.":
        "I dati di riferimento non sono mai stati scaricati. Clicca “Aggiorna ora” per scaricare i dati di oggetti e reliquie del gioco prima di usare il programma.",
    "Last updated {stamp} — {age}. That is older than the configured {days}-day reminder; consider updating.":
        "Ultimo aggiornamento {stamp} — {age}. È più vecchio del promemoria configurato di {days} giorni; valuta di aggiornare.",
    "  note: {note}": "  nota: {note}",
    "The line turns into a reminder after {days} days.":
        "Dopo {days} giorni la riga diventa un promemoria.",
    "The tool updates it by itself once a day.":
        "Il programma lo aggiorna da solo una volta al giorno.",
    "Last updated {stamp} — {age}.": "Ultimo aggiornamento {stamp} — {age}.",
    "No database built yet.": "Ancora nessun database creato.",
    "automatic": "automatico",
    "button": "pulsante",
    "forced re-download": "riscaricamento forzato",
    "Updates itself once a day, but only after the first download: that one is the button's.":
        "Si aggiorna da solo una volta al giorno, ma solo dopo il primo download: quello lo fa il pulsante.",
    "Updates itself once a day; the next check is due now.":
        "Si aggiorna da solo una volta al giorno; il prossimo controllo è previsto ora.",
    "Updates itself once a day; the next check comes after {time}.":
        "Si aggiorna da solo una volta al giorno; il prossimo controllo è dopo le {time}.",
    "Updating by itself is off.": "L'aggiornamento automatico è disattivato.",
    "Last run {time} ({how}): {detail}": "Ultima esecuzione {time} ({how}): {detail}",
    "The automatic update of {time} failed: {detail}.":
        "L'aggiornamento automatico di {time} non è riuscito: {detail}.",
    "It tries again after {time}.": "Riprova dopo le {time}.",
    "new": "nuovo",
    "OK": "OK",
    "Uncheck all": "Deseleziona tutto",
    "Check all": "Seleziona tutto",
    "Mark as mastered": "Segna padroneggiati",
    "Mastery from your profile": "Maestria dal tuo profilo",
    "{added} new — {total} mastered in total":
        "{added} nuovi — {total} padroneggiati in totale",
    "Warframe’s profile records the affinity earned on every item the account has levelled, whether or not it is still owned — which is why this finds what a scan of the inventory cannot. The profile lists {total} item(s) at their rank cap. {already} of those are already marked here, so {added} would be added. {short} more have not reached their cap yet and are left alone.\n\nMastery cannot be un-set by a later scan, so it is worth a look before writing.":
        "Il profilo di Warframe registra l'affinità guadagnata con ogni oggetto che l'account ha livellato, che lo possieda ancora o no — per questo trova ciò che una scansione dell'inventario non può. Nel profilo risultano oggetti al grado massimo: {total}. Di questi, {already} sono già segnati qui, quindi ne verrebbero aggiunti {added}. Altri {short} non hanno ancora raggiunto il grado massimo e restano come sono.\n\nUna scansione successiva non può togliere la maestria, quindi conviene controllare prima di scrivere.",
    "Item": "Oggetto",
    "Affinity earned": "Affinità ottenuta",
    "{held} stored, {missing} still to fetch. They come from Warframe's own content host, one every tenth of a second, and only for things you hold — about {minutes} minute(s).":
        "{held} salvate, {missing} ancora da scaricare. Arrivano dal server di contenuti di Warframe, una ogni decimo di secondo, e solo per ciò che possiedi — circa {minutes} minuti.",
    "{held} stored, nothing missing. Pictures are fetched only for things you did not hold before.":
        "{held} salvate, non manca nulla. Le immagini vengono scaricate solo per cose che prima non avevi.",
    "No pictures yet. Import an inventory first — pictures are fetched for what you hold, not for the whole game.":
        "Ancora nessuna immagine. Importa prima un inventario — le immagini si scaricano per ciò che possiedi, non per tutto il gioco.",
    "Automatic fetching is off.": "Lo scaricamento automatico è disattivato.",
    "Next automatic run: after {time}, and after the next import":
        "Prossima esecuzione automatica: dopo le {time}, e dopo la prossima importazione",
    "Fetching pictures...": "Scaricamento immagini...",
    "Last run just now: {message}.": "Ultima esecuzione proprio ora: {message}.",
    "Open the Inventory to see them.": "Apri l'Inventario per vederle.",
    "after an import": "dopo un'importazione",
    "reload": "ricarica",
    "Item pictures": "Immagini degli oggetti",
    "Fetch missing pictures by themselves": "Scarica da solo le immagini mancanti",
    "Fetch missing pictures now": "Scarica ora le mancanti",
    "Review...": "Rivedi...",
    "Find your id once: log in at warframe.com, press F12, open Storage (Firefox) or Application (Chrome), then Cookies, https://www.warframe.com, select the cookie \"user-info\" and copy \"user_id\" from its parsed value into the field above. If the server ever refuses the tool, copy the address, open it in your browser, save the page as a file and load it here.":
        "Trova il tuo id una volta: accedi a warframe.com, premi F12, apri Storage (Firefox) o Application (Chrome), poi Cookies, https://www.warframe.com, seleziona il cookie “user-info” e copia “user_id” dal valore analizzato nel campo qui sopra. Se il server dovesse rifiutare il programma, copia l'indirizzo, aprilo nel browser, salva la pagina come file e caricalo qui.",
    "Not fetched yet.": "Non ancora scaricato.",
    "no answer": "nessuna risposta",
    "Last fetch {time} ({how}): {code} — {detail}":
        "Ultimo scaricamento {time} ({how}): {code} — {detail}",
    "Kept copy: {path}": "Copia conservata: {path}",
    "Enter your account id to fetch automatically.":
        "Inserisci l'id del tuo account per scaricare automaticamente.",
    "Next automatic fetch: after {time}": "Prossimo scaricamento automatico: dopo le {time}",
    "{count} requests in the last 24 hours. Many requests in a short time have already made Warframe's server lock an address out of the game's login. Wait before fetching again.":
        "Richieste nelle ultime 24 ore: {count}. Molte richieste in poco tempo hanno già portato il server di Warframe a bloccare un indirizzo dal login del gioco. Attendi prima di scaricare di nuovo.",
    "Fetching your profile...": "Scaricamento del profilo...",
    "Enter a valid account id first (24 hex characters).":
        "Inserisci prima un id account valido (24 caratteri esadecimali).",
    "Enter your account id first.": "Inserisci prima l'id del tuo account.",
    "Address copied. Open it in a browser, save what it shows as a file, then load that file here.":
        "Indirizzo copiato. Aprilo in un browser, salva ciò che mostra in un file, poi carica quel file qui.",
    "The profile page you saved": "La pagina del profilo che hai salvato",
    "Profile data (*.json *.txt *.html);;All files (*)":
        "Dati del profilo (*.json *.txt *.html);;Tutti i file (*)",
    "{count} item(s) in the profile, nothing new — {already} already marked, {short} not yet at their rank cap.":
        "Oggetti nel profilo: {count}, niente di nuovo — {already} già segnati, {short} non ancora al grado massimo.",
    "{done} of {total} tracked items are marked as mastered.":
        "{done} di {total} oggetti seguiti sono segnati come padroneggiati.",
    "Mastery from your Warframe profile": "Maestria dal tuo profilo di Warframe",
    "Account id — 24 hex characters": "Id account — 24 caratteri esadecimali",
    "Copy address": "Copia indirizzo",
    "Load saved profile...": "Carica profilo salvato...",
    "Fetch my profile once a day": "Scarica il mio profilo una volta al giorno",
    "Fetch my profile now": "Scarica ora il mio profilo",
    "the result could not be recorded: {error}":
        "impossibile registrare il risultato: {error}",
    "the answer could not be recorded: {error}":
        "impossibile registrare la risposta: {error}",
    "XTranslateCoordinates failed for window 0x{window}":
        "XTranslateCoordinates non riuscito per la finestra 0x{window}",
    "XQueryPointer failed": "XQueryPointer non riuscito",
    "cannot open X display (is DISPLAY set?)":
        "impossibile aprire il display X (DISPLAY è impostato?)",
    "XGetImage failed for window 0x{window} at {x},{y} {width}x{height} (window is {full_width}x{full_height})":
        "XGetImage non riuscito per la finestra 0x{window} a {x},{y} {width}x{height} (la finestra è {full_width}x{full_height})",
    "That backup is damaged: entry {position} of '{key}' is incomplete or has a value of the wrong kind.":
        "Quel backup è danneggiato: la voce {position} di “{key}” è incompleta o ha un valore del tipo sbagliato.",
    "That backup is damaged: '{key}' holds something that is not a name.":
        "Quel backup è danneggiato: “{key}” contiene qualcosa che non è un nome.",
    "Could not read that file: {error}": "Impossibile leggere quel file: {error}",
    "That file is not a backup written by this tool.":
        "Quel file non è un backup scritto da questo programma.",
    "That file is larger than {size} MB, which no backup of this tool is.":
        "Quel file supera i {size} MB, e nessun backup di questo programma li raggiunge.",
    "The database did not take the backup: {error}":
        "Il database non ha accettato il backup: {error}",
    "That backup is damaged: '{key}' is not a list.":
        "Quel backup è danneggiato: “{key}” non è un elenco.",
    "That JSON is not an inventory backup.": "Quel JSON non è un backup dell'inventario.",
    "That backup is damaged: its format is not a number.":
        "Quel backup è danneggiato: il suo formato non è un numero.",
    "That backup is format {version} and this build reads {format}. Update the tool rather than restoring it half-read.":
        "Quel backup è in formato {version} e questa build legge il {format}. Aggiorna il programma invece di ripristinarlo letto a metà.",
    "{filename} not available — its names cannot be dismissed":
        "{filename} non disponibile — i suoi nomi non si possono scartare",
    "items": "oggetti",
    "parts": "parti",
    "relics": "reliquie",
    "rewards": "ricompense",
    "textures": "texture",
    "{count} component blueprints registered as aliases of their component":
        "Schemi di componenti registrati come alias del loro componente: {count}",
    "{count} items built from a single blueprint got that blueprint registered as their one part":
        "Oggetti costruiti da un solo schema che l'hanno avuto registrato come loro unica parte: {count}",
    "{count} recipes produced an item with no resolvable name (e.g. {examples})":
        "Ricette con un oggetto senza nome risolvibile: {count} (es. {examples})",
    "{count} non-set relic rewards added (Forma and friends — Forma alone drops from 2180 relics)":
        "Ricompense di reliquie fuori dai set aggiunte: {count} (Forma e simili — la sola Forma esce da 2180 reliquie)",
    "{count} reward targets did not resolve to a known part; most common: {examples}":
        "Ricompense non ricondotte a una parte nota: {count}; le più comuni: {examples}",
    "{language} names: manifests unchanged.":
        "Nomi in {language}: file di gioco invariati.",
    "{language} names: downloading {count} manifest(s)...":
        "Nomi in {language}: scaricamento di {count} file di gioco...",
    "{count} fetched": "{count} scaricate",
    "{count} missing on the server": "{count} mancanti sul server",
    "{count} could not be read": "{count} non leggibili",
    "{line}; stopped: {reason}": "{line}; interrotto: {reason}",
    "{line}; stopped by you": "{line}; interrotto da te",
    "updated": "aggiornato",
    "manifests unchanged": "file di gioco invariati",
    "{count} manifest downloaded": "{count} file di gioco scaricato",
    "{count} manifests downloaded": "{count} file di gioco scaricati",
    "{head}, vault status refreshed": "{head}, stato del Vault aggiornato",
    "the page has no section {missing} - it is not the drop-table page this reads (sections found: {found})":
        "la pagina non ha la sezione {missing} - non è la pagina delle tabelle di drop che viene letta qui (sezioni trovate: {found})",
    "none": "nessuna",
    "the {section} section lists no relic - its table layout has changed":
        "la sezione {section} non elenca reliquie - la struttura della tabella è cambiata",
    "no reward table names a single relic - the table layout has changed or the page is incomplete":
        "nessuna tabella delle ricompense nomina una reliquia - la struttura è cambiata o la pagina è incompleta",
    "the database holds no relics yet - run a full update first":
        "il database non contiene ancora reliquie - esegui prima un aggiornamento completo",
    "none of the {count} relics the page drops is in the database (e.g. {examples})":
        "nessuna delle {count} reliquie date dalla pagina è nel database (es. {examples})",
    "every one of the {count} relic names in the database would be available - that is not a drop table, refusing to write it":
        "tutti i {count} nomi di reliquie del database risulterebbero disponibili - non è una tabella di drop, mi rifiuto di scriverlo",
    "{count} relic(s) drop according to the page but are not in the database yet - a full update loads them: {names}":
        "Reliquie che escono secondo la pagina ma non sono ancora nel database: {count} — un aggiornamento completo le carica: {names}",
    "{count} dropping relic(s) have no contents table on the page: {names}":
        "Reliquie che escono senza tabella del contenuto nella pagina: {count}: {names}",
    "{count} relic name(s) in the database appear nowhere on the page and count as vaulted":
        "Nomi di reliquie del database che non compaiono nella pagina, contati come nel Vault: {count}",
    "the page carries no 'Last Update' line; its date is unknown":
        "la pagina non ha la riga “Last Update”; la sua data è sconosciuta",
    "vault status left as it was (last refreshed {time} UTC)":
        "stato del Vault lasciato com'era (ultimo aggiornamento {time} UTC)",
    "vault status left as it was (never refreshed)":
        "stato del Vault lasciato com'era (mai aggiornato)",
    "sources.droptables_url is not set in {path}":
        "sources.droptables_url non è impostato in {path}",
    "there is no database at {path} yet - run a full update":
        "non c'è ancora un database in {path} - esegui un aggiornamento completo",
    "download of {url} failed: {error}":
        "download di {url} non riuscito: {error}",
    "the refused page is kept as {path}": "la pagina rifiutata è conservata come {path}",
    "the refused page ({size} bytes) is too large to be kept":
        "la pagina rifiutata ({size} byte) è troppo grande per essere conservata",
    "drop tables kept at {path} (page dated {date})":
        "tabelle di drop conservate in {path} (pagina del {date})",
    "drop tables kept at {path}": "tabelle di drop conservate in {path}",
    "the system's language, {why}": "lingua del sistema, {why}",
    "default, {why}": "predefinita, {why}",
    "set in Settings": "impostata in Impostazioni",
    "the game log cannot be read": "il log del gioco non si può leggere",
    "the game log names no language": "il log del gioco non nomina una lingua",
    "default, the game log names {code}, which the tracker does not know":
        "predefinita, il log del gioco nomina {code}, che il tracker non conosce",
    "from the game log": "dal log del gioco",
    "ENGLISH": "INGLESE",
    "GERMAN": "TEDESCO",
    "FRENCH": "FRANCESE",
    "SPANISH": "SPAGNOLO",
    "ITALIAN": "ITALIANO",
    "PORTUGUESE": "PORTOGHESE",
    "POLISH": "POLACCO",
    "TURKISH": "TURCO",
    "no OCR backend: 'tesseract' is missing ({hint})":
        "nessun motore OCR: manca “tesseract” ({hint})",
    "no OCR backend: install 'tesseract' and 'tesseract-data-eng', optionally 'tesserocr' for the faster in-process API":
        "nessun motore OCR: installa “tesseract” e “tesseract-data-eng”, facoltativamente “tesserocr” per l'API interna più veloce",
    "no answer recorded": "nessuna risposta registrata",
    "the server's copy is no newer than the one kept (from {time} UTC)":
        "la copia del server non è più recente di quella conservata (del {time} UTC)",
    "HTTP 200, but {reason}": "HTTP 200, ma {reason}",
    "HTTP 200, but could not save it: {error}":
        "HTTP 200, ma impossibile salvare: {error}",
    "nothing new — {already} already marked, {short} not yet at their rank cap":
        "niente di nuovo — {already} già segnati, {short} non ancora al grado massimo",
    "{count} item(s) reached their rank cap — review them before they are marked":
        "Oggetti che hanno raggiunto il grado massimo: {count} — controllali prima di segnarli",
    "{count} newly mastered: {names}": "Nuovi padroneggiati: {count} — {names}",
    "{names} (+{more} more)": "{names} (+{more} altri)",
    "{message}; server copy from {time} UTC":
        "{message}; copia del server delle {time} UTC",
    "That file is larger than {size} MB, which a profile is not.":
        "Quel file supera i {size} MB, un profilo non è così grande.",
    "That file is not the profile JSON.": "Quel file non è il JSON del profilo.",
    "That file": "Quel file",
    "The answer": "La risposta",
    "{source} is empty. The profile address answers with nothing when given a player name instead of an account id — check the id.":
        "{source} è vuoto. L'indirizzo del profilo non risponde nulla se riceve il nome di un giocatore invece dell'id dell'account — controlla l'id.",
    "{source} is not the profile JSON. Open the address in a browser and save the page it shows, not a screenshot of it.":
        "{source} non è il JSON del profilo. Apri l'indirizzo in un browser e salva la pagina che mostra, non uno screenshot.",
    "{source} has no XPInfo section. It may be a different Warframe endpoint, or the profile may be private.":
        "{source} non ha la sezione XPInfo. Può essere un altro endpoint di Warframe, oppure il profilo è privato.",
    "The profile carries no levelling history.":
        "Il profilo non contiene una cronologia di livellamento.",
    "no release is published yet": "non è ancora stata pubblicata una versione",
    "version {version} is available": "è disponibile la versione {version}",
    "up to date (latest release {version})":
        "aggiornato (ultima versione {version})",
    "the answer is not JSON": "la risposta non è JSON",
    "the answer is not a release": "la risposta non è una release",
    "the release has no version number as its tag":
        "la release non ha un numero di versione come tag",
    "the release has no web address of this project":
        "la release non ha un indirizzo web di questo progetto",
    "unknown": "sconosciuto",
    "Your parts, items, relics, mods, arcanes and mastery, with the import history and the dismissed readings. Settings, game data, prices and the riven history stay. A backup goes to the trash first, then the tracker starts again.":
        "Le tue parti, oggetti, reliquie, Mod, Arcane e maestria, con la cronologia delle importazioni e le letture scartate. Impostazioni, dati di gioco, prezzi e cronologia Riven restano. Prima va un backup nel cestino, poi il tracker si riavvia.",
    "The inventory as above, the settings, the downloaded game data, the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the tracker starts again as on its first launch.":
        "L'inventario come sopra, le impostazioni, i dati di gioco scaricati, il profilo salvato, i file di log, i report diagnostici, i prezzi e la cronologia Riven. I file vanno nel cestino e il tracker si riavvia come al primo avvio.",
    "This deletes your inventory and mastery, the import history, all settings (hotkey, reward regions, theme), the downloaded game data, the saved profile, the log files, the diagnostic reports, the prices and the riven history. The riven history cannot be downloaded again: the source only offers the current week.\n\nThe files go to the trash. Recordings and screenshots in your own folders stay, and so does the program itself.\n\nThe tracker then starts again as on its first launch.":
        "Elimina il tuo inventario e la maestria, la cronologia delle importazioni, tutte le impostazioni (tasto rapido, aree delle ricompense, tema), i dati di gioco scaricati, il profilo salvato, i file di log, i report diagnostici, i prezzi e la cronologia Riven. La cronologia Riven non si può riscaricare: la fonte offre solo la settimana in corso.\n\nI file vanno nel cestino. Registrazioni e screenshot nelle tue cartelle restano, così come il programma.\n\nPoi il tracker si riavvia come al primo avvio.",
    "Warframes": "Warframe",
    "Primary": "Primaria",
    "Secondary": "Secondaria",
    "Melee": "Corpo a corpo",
    "Archwing": "Archwing",
    "Archgun": 'Arch-Gun',
    "Archmelee": "Arch corpo a corpo",
    "Necramech": "Necramech",
    "Companion": "Compagno",
    "Companion Weapon": "Arma del compagno",
    "Beast": "Bestia",
    # Import and inventory
    "accepted by the scan at {score} — Enter confirms, pick another only if the reading says otherwise":
        "accettata dalla scansione a {score} — Invio conferma, scegline un'altra solo se la lettura dice altro",
    "{name} is already recognised on another tile — a second one is usually a skin named after it":
        "{name} è già riconosciuto su un altro riquadro — un secondo è di solito una skin con il suo nome",
    "several names fit this reading equally well":
        "più nomi corrispondono ugualmente bene a questa lettura",
    "the reading is too damaged to be sure":
        "la lettura è troppo rovinata per esserne certi",
    "Record":
        "Registra",
    "Record one inventory tab at a time, scrolling slowly from top to bottom, or take a screenshot of each screen (on KDE Spectacle does both; the guide has the keys). The tabs to record are Warframes, Weapons, Companions (tick ONLY SELLABLE there), Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. Leave out the tab that shows everything: most of it is not tracked, and what resembles a tracked name there becomes a question in the review. Put the files of one import in a folder of their own. A tile seen several times is read several times, and the repetition corrects the reading.":
        "Registra una scheda dell'inventario alla volta, scorrendo lentamente dall'alto in basso, o fai uno screenshot di ogni schermata (in KDE, Spectacle fa entrambe le cose; i tasti sono nella guida). Le schede da registrare sono Warframes, Weapons, Companions (lì spunta ONLY SELLABLE), Prime Parts, Vehicles, Archwing Weapons, Necramechs e Relics. Lascia stare la scheda che mostra tutto: la maggior parte non è seguita, e ciò che somiglia a un nome seguito diventa una domanda nella revisione. Metti i file di una importazione in una cartella a parte. Un riquadro visto più volte viene letto più volte, e la ripetizione corregge la lettura.",
    "Scan":
        "Scansiona",
    "Reading a 4K recording takes a few minutes. Progress and a time estimate are shown throughout, and it can be cancelled without losing what was already read.":
        "Leggere una registrazione in 4K richiede alcuni minuti. Avanzamento e tempo stimato sono sempre visibili, e si può annullare senza perdere ciò che è già stato letto.",
    "Review":
        "Controlla",
    "Uncertain readings are shown beside a picture of the tile they came from, grouped so each distinct reading is one decision rather than one per tile.":
        "Le letture incerte sono mostrate accanto a un'immagine del riquadro da cui vengono, raggruppate così ogni lettura distinta è una decisione invece di una per riquadro.",
    "Nothing reaches the database until this step. The final table lists every change against what is currently recorded, and each row can be unticked.":
        "Nulla arriva al database prima di questo passo. La tabella finale elenca ogni modifica rispetto a ciò che è registrato ora, e ogni riga si può deselezionare.",
    "Choose recording...":
        "Scegli registrazione...",
    "Every recording and screenshot in the folder, read as one import. One capture per category keeps cosmetics out of the scan, and cosmetics read as the Warframe they belong to are most of what ends up in the review queue.":
        "Tutte le registrazioni e gli screenshot della cartella, letti come una sola importazione. Una cattura per categoria tiene i cosmetici fuori dalla scansione, e i cosmetici letti come il Warframe a cui appartengono sono la maggior parte di ciò che finisce in revisione.",
    "No file selected.":
        "Nessun file selezionato.",
    "Start scan":
        "Avvia scansione",
    "No recording has been applied yet — the inventory is empty or hand-entered.":
        "Ancora nessuna registrazione applicata — l'inventario è vuoto o inserito a mano.",
    "Currently recorded from a recording: {parts} part(s) across {kinds} kind(s), {items} built item(s). Applying a new scan replaces these — a recording is a photo of the current state, not an addition to it.":
        "Registrato ora da una registrazione — parti: {parts}, tipi: {kinds}, oggetti costruiti: {items}. Applicare una nuova scansione li sostituisce — una registrazione è una foto dello stato attuale, non un'aggiunta.",
    "These were read by an older version of the reader (revision {stored}, now {current}). Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Questi sono stati letti da una versione precedente del lettore (revisione {stored}, ora {current}). In particolare le quantità erano sbagliate quasi tanto spesso quanto giuste prima di quella attuale. Una nuova scansione li sostituisce.",
    "These were read by an older version of the reader. Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Questi sono stati letti da una versione precedente del lettore. In particolare le quantità erano sbagliate quasi tanto spesso quanto giuste prima di quella attuale. Una nuova scansione li sostituisce.",
    "Choose inventory recording":
        "Scegli registrazione inventario",
    "Video files (*.mp4 *.mkv *.webm *.mov *.avi);;All files (*)":
        "File video (*.mp4 *.mkv *.webm *.mov *.avi);;Tutti i file (*)",
    "Choose a folder of captures":
        "Scegli una cartella di catture",
    "Nothing to read":
        "Niente da leggere",
    "That folder holds no recordings or screenshots.\n\nLooked for: {suffixes}":
        "Quella cartella non contiene registrazioni o screenshot.\n\nCercati: {suffixes}",
    "Scanning...":
        "Scansione...",
    "estimating…":
        "stima in corso…",
    "Cancel scan":
        "Annulla scansione",
    "There are no item names to match tiles against, so this scan would read every tile and recognise none of them.\n\nOpen Setup, press Download game data, then scan.":
        "Non ci sono nomi di oggetti con cui confrontare i riquadri, quindi questa scansione leggerebbe ogni riquadro senza riconoscerne nessuno.\n\nApri Configurazione, premi “Scarica i dati di gioco”, poi scansiona.",
    "This game language cannot be read yet":
        "Questa lingua del gioco non si può ancora leggere",
    "The game is set to {language}, and a recording of it cannot be read here yet:\n\n{problem}.":
        "Il gioco è impostato in {language} e una sua registrazione non si può ancora leggere qui:\n\n{problem}.",
    "Scanning {path}":
        "Scansione di {path}",
    "{stage} — estimating…":
        "{stage} — stima in corso…",
    "{stage} — about {minutes} min left":
        "{stage} — circa {minutes} min rimasti",
    "{stage} — about {seconds} s left":
        "{stage} — circa {seconds} s rimasti",
    "Cancelling…":
        "Annullamento…",
    "stopping — the frame being read has to finish first":
        "arresto — prima deve finire il fotogramma in lettura",
    "Scan failed":
        "Scansione non riuscita",
    "Could not open the review":
        "Impossibile aprire la revisione",
    "The scan finished but preparing the review failed:\n\n{error}\n\nThe scan itself is not lost — nothing has been written, and running it again after the fault is fixed will not cost anything else.":
        "La scansione è finita ma la preparazione della revisione è fallita:\n\n{error}\n\nLa scansione non è persa — non è stato scritto nulla, e rieseguirla dopo aver corretto il guasto non costerà altro.",
    "No grid found":
        "Nessuna griglia trovata",
    "Needs review":
        "Da controllare",
    "Accepted":
        "Accettate",
    "Search a reading or a name":
        "Cerca una lettura o un nome",
    "Narrow the list to rows whose reading, answer or reason contains this text. The filter above still applies.":
        "Restringe l'elenco alle righe la cui lettura, risposta o motivo contiene questo testo. Il filtro sopra resta attivo.",
    "↑↓ move  ·  Shift+↑↓ next/previous question  ·  Num 1-6 pick  ·  Num 0 ignore  ·  Num +/- or Ctrl+↑↓ count  ·  Enter next  ·  Esc back  ·  M type a name  ·  Space keep/drop  ·  click a tile to see where it came from":
        "↑↓ sposta  ·  Shift+↑↓ domanda successiva/precedente  ·  Num 1-6 scegli  ·  Num 0 ignora  ·  Num +/- o Ctrl+↑↓ quantità  ·  Invio avanti  ·  Esc indietro  ·  M scrivi un nome  ·  Spazio tieni/scarta  ·  clicca un riquadro per vedere da dove viene",
    "Discard import":
        "Scarta importazione",
    "Throw this scan away. Nothing has been written yet.":
        "Butta via questa scansione. Nulla è ancora stato scritto.",
    "Next question  (Enter)":
        "Prossima domanda  (Invio)",
    "Finish review":
        "Termina revisione",
    "No tile in the recording could be read. Check that the capture shows the inventory screen and that the names are legible in it.":
        "Nessun riquadro della registrazione è leggibile. Controlla che la cattura mostri la schermata dell'inventario e che i nomi vi siano leggibili.",
    "Nothing was recognised. {reason}":
        "Non è stato riconosciuto nulla. {reason}",
    "{sure} tile(s) read without a question, {asked} across {readings} reading(s) to answer. Every tile is in this list.":
        "Riquadri letti senza domande: {sure}; da risolvere: {asked} su {readings} letture. Tutti i riquadri sono in questo elenco.",
    "ignored":
        "ignorato",
    "{left} question(s) left  ·  {rows} row(s) shown":
        "domande rimaste: {left}  ·  righe mostrate: {rows}",
    "Every question answered  ·  {rows} row(s) shown":
        "Tutte le domande hanno risposta  ·  righe mostrate: {rows}",
    "Choose again":
        "Scegli di nuovo",
    "Review anyway":
        "Controlla comunque",
    "Discard this import?":
        "Scartare questa importazione?",
    "The scan and every decision made in the review will be thrown away. Nothing has been written to the database.":
        "La scansione e tutte le decisioni prese nella revisione saranno buttate via. Nulla è stato scritto nel database.",
    "Unreviewed readings":
        "Letture non controllate",
    "This capture showed the following counts. Applying replaces the recorded count for each checked row with what was seen.":
        "Questa cattura ha mostrato le seguenti quantità. Applicando, la quantità registrata di ogni riga spuntata viene sostituita con quella vista.",
    "Apply":
        "Applica",
    "Kind":
        "Tipo",
    "Name":
        "Nome",
    "Currently recorded":
        "Registrato ora",
    "Write this":
        "Scrivi questo",
    "Write to database":
        "Scrivi nel database",
    "Some typed names matched nothing":
        "Alcuni nomi scritti non corrispondono",
    "These were typed by hand but do not match anything in the database, so they cannot be written:\n\n  {names}\n\nGo back and correct them, or leave them — everything else on this page is unaffected.":
        "Questi sono stati scritti a mano ma non corrispondono a nulla nel database, quindi non si possono scrivere:\n\n  {names}\n\nTorna indietro e correggili, o lasciali — il resto di questa pagina non ne è toccato.",
    "{kind}, gone?{source}":
        "{kind}, sparito?{source}",
    "{kind}, built":
        "{kind}, costruito",
    "not mastered":
        "non padroneggiato",
    "rank 30 seen":
        "grado 30 visto",
    "Type a different number if the scan miscounted.":
        "Scrivi un altro numero se la scansione ha contato male.",
    "{lowered} row(s) at the top would write 0 or less than is recorded ({gone} gone?, {built} built). Look at those first.":
        "Righe in cima che scriverebbero 0 o meno di quanto registrato: {lowered} (spariti?: {gone}, costruiti: {built}). Guarda prima quelle.",
    "Rows marked \"gone?\" were recorded before and are absent from this capture. They are proposed as 0 and left unchecked: absence is weaker evidence than presence, since a category you did not capture looks exactly like one you sold. A part being built in the foundry is missing from every capture too: if you know it is there, leave the row unchecked. Rows from your own hand entries or relic picks are marked.":
        "Le righe segnate “sparito?” erano registrate prima e mancano in questa cattura. Sono proposte a 0 e lasciate deselezionate: l'assenza è una prova più debole della presenza, perché una categoria che non hai catturato sembra identica a una venduta. Anche una parte in costruzione nella fucina manca da ogni cattura: se sai che c'è, lascia la riga deselezionata. Le righe dei tuoi inserimenti a mano o delle scelte da reliquie sono segnate.",
    " (by hand)":
        " (a mano)",
    " (picked)":
        " (scelto)",
    " (test)":
        " (prova)",
    " (profile)":
        " (profilo)",
    "{category} parts":
        "parti: {category}",
    "built {category} items":
        "oggetti costruiti: {category}",
    "Too few tiles to judge: {groups}. Nothing there is proposed as gone.":
        "Troppi pochi riquadri per giudicare: {groups}. Lì nulla è proposto come sparito.",
    "{missing} of {total} recorded {group} are absent from this capture. If the recording did not reach the end of the tab, leave them unticked.":
        "Assenti in questa cattura: {missing} {group} su {total} registrati. Se la registrazione non è arrivata in fondo alla scheda, lasciali deselezionati.",
    "{missing} of {total} recorded {group} ({share}) are absent from this capture — too many to be sales, so they are left alone. Capture that tab again if they really are gone.":
        "Assenti in questa cattura: {missing} {group} su {total} registrati ({share}) — troppi per essere vendite, quindi restano come sono. Cattura di nuovo quella scheda se sono davvero spariti.",
    "Import applied":
        "Importazione applicata",
    "Wrote {written} record(s), {moved} of them a change.\n\nRecorded as import #{journal}. The Import page lists it with what it moved, and can take it back.":
        "Record scritti: {written}, di cui modifiche: {moved}.\n\nRegistrato come importazione #{journal}. La pagina Importa la elenca con ciò che ha spostato e può annullarla.",
    "set mastered":
        "set padroneggiato",
    "Its recipe asks for {needed}, but the set is built and nothing else is built from it":
        "La ricetta richiede {needed}, ma il set è costruito e nient'altro si costruisce con esso",
    "Its recipe asks for {needed}, but the set is mastered and nothing else is built from it":
        "La ricetta richiede {needed}, ma il set è padroneggiato e nient'altro si costruisce con esso",
    "Its recipe asks for {needed}":
        "La ricetta richiede {needed}",
    "Inventory":
        "Inventario",
    "Progress":
        "Avanzamento",
    "Duplicates":
        "Doppioni",
    "Add and correct":
        "Aggiungi e correggi",
    "Nothing tracked has parts or a finished copy recorded yet. Use Collection → Add and correct, or import a recording on the Import page.":
        "Nessun elemento seguito ha ancora parti o una copia finita registrata. Usa Collezione → Aggiungi e correggi, o importa una registrazione nella pagina Importa.",
    "Parts held":
        "Parti possedute",
    "Built":
        "Costruiti",
    "Double-click a row to see what the set still needs, or click a heading to reorder the list.":
        "Fai doppio clic su una riga per vedere cosa serve ancora al set, o clicca un'intestazione per riordinare l'elenco.",
    "These numbers were read by an older version":
        "Questi numeri sono stati letti da una versione precedente",
    "Stack counts in particular: a fixed piece of tile artwork used to be read as a count on things that do not stack, so a Warframe can appear here four times over. Re-import the recording to replace them — nothing else needs doing.":
        "In particolare le quantità: un elemento fisso della grafica dei riquadri veniva letto come quantità su cose che non si accumulano, quindi un Warframe può comparire qui più volte di quante dovrebbe. Reimporta la registrazione per sostituirle — non serve fare altro.",
    "sets complete":
        "set completi",
    "sets partial":
        "set parziali",
    "copies built":
        "copie costruite",
    "items touched":
        "oggetti toccati",
    "Nothing recorded yet":
        "Ancora nulla di registrato",
    "The inventory only knows what you tell it. The game shows what is in your pockets and never what you have already built, so a part you spent looks the same as one you never had. There are two ways to fill it in:\n\n1. Add entries by hand under Collection → Add and correct — quick for a handful of items you already know you have or have built.\n\n2. Record a screen capture of your inventory and read it in on the Import page — the way to capture everything at once, including duplicates and quantities.\n\nAn empty list here is not a bug: it means nothing has been recorded, not that you own nothing.":
        "L'inventario sa solo ciò che gli dici. Il gioco mostra ciò che hai in tasca e mai ciò che hai già costruito, quindi una parte usata sembra uguale a una mai avuta. Ci sono due modi per riempirlo:\n\n1. Aggiungi voci a mano in Collezione → Aggiungi e correggi — veloce per pochi oggetti che sai di avere o di aver costruito.\n\n2. Registra un video del tuo inventario e leggilo nella pagina Importa — il modo per catturare tutto insieme, doppioni e quantità compresi.\n\nUn elenco vuoto qui non è un errore: significa che non è stato registrato nulla, non che non possiedi nulla.",
    "Parts free to trade — extras worth ducats":
        "Parti libere da scambiare — doppioni che valgono ducati",
    "Duplicate built items — check before you sell":
        "Oggetti costruiti doppi — controlla prima di vendere",
    "No part is held beyond what its set needs.":
        "Nessuna parte è posseduta oltre ciò che serve al suo set.",
    "You have":
        "Ne hai",
    "Kept back":
        "Tenuti",
    "Spare":
        "Di troppo",
    "Why":
        "Perché",
    "Ducats each":
        "Ducati ciascuno",
    "Sellable value":
        "Valore vendibile",
    "No duplicate built items recorded yet.":
        "Ancora nessun oggetto costruito doppio registrato.",
    "{name} (needs {needed}x)":
        "{name} (ne servono {needed}x)",
    "still needed for {names} — do not sell blindly":
        "serve ancora per {names} — non vendere alla cieca",
    "not needed elsewhere — safe ducat fodder":
        "non serve altrove — sicuro da cambiare in ducati",
    "Verdict":
        "Giudizio",
    "Add or update an entry":
        "Aggiungi o aggiorna una voce",
    "Name, e.g. {part} or {relic}": "Nome, es. {part} o {relic}",
    "How many you hold in total, not how many to add":
        "Quanti ne hai in totale, non quanti aggiungere",
    "How many you hold at this rank, not how many to add":
        "Quanti ne hai a questo grado, non quanti aggiungere",
    "Save as:":
        "Salva come:",
    "Choose...":
        "Scegli...",
    "Built item":
        "Oggetto costruito",
    "Type a part, a finished item or a relic; the form works out which. The number is the new total, not an addition: found a third Lith Q3 and holding two, enter 3. A count of 0 removes the entry. Built items are worth entering: the game cannot show you what you have already spent parts on. A relic without a refinement in brackets is taken as {intact} — write it as it reads on the tile, e.g. {relic}.":
        "Scrivi una parte, un oggetto finito o una reliquia; il modulo capisce quale. Il numero è il nuovo totale, non un'aggiunta: se trovi una terza Lith Q3 e ne hai due, scrivi 3. Una quantità di 0 rimuove la voce. Vale la pena inserire gli oggetti costruiti: il gioco non può mostrarti su cosa hai già speso le parti. Una reliquia senza rifinitura tra parentesi vale come {intact} — scrivila come si legge sul riquadro, es. {relic}.",
    "Mastery":
        "Maestria",
    "Item, e.g. Rhino Prime":
        "Oggetto, es. Rhino Prime",
    "Mastery is kept when an item is sold, so an import can set this but never take it back. Anything levelled and sold before the first scan has to be entered here.":
        "La maestria resta quando un oggetto viene venduto, quindi un'importazione può impostarla ma mai toglierla. Ciò che è stato livellato e venduto prima della prima scansione va inserito qui.",
    "Mastery for items you levelled and sold is imported from your Warframe profile — on the Import page.":
        "La maestria degli oggetti livellati e venduti si importa dal tuo profilo di Warframe — nella pagina Importa.",
    "Recorded by source":
        "Registrato per origine",
    "Remove everything from this source":
        "Rimuovi tutto di questa origine",
    "Backup":
        "Backup",
    "Save a backup...":
        "Salva un backup...",
    "Restore from a backup...":
        "Ripristina da un backup...",
    "Save the inventory":
        "Salva l'inventario",
    "Backup (*.json);;All files (*)":
        "Backup (*.json);;Tutti i file (*)",
    "Could not write it: {error}":
        "Impossibile scriverlo: {error}",
    "A backup written by this tool":
        "Un backup scritto da questo programma",
    "at an unknown time":
        "a un'ora sconosciuta",
    "Nothing was restored. {reason}":
        "Non è stato ripristinato nulla. {reason}",
    "No item called {name}.":
        "Nessun oggetto chiamato {name}.",
    "{name} is now mastered.":
        "{name} ora è padroneggiato.",
    "{name} is now not mastered.":
        "{name} ora non è padroneggiato.",
    "{done} of {total} tracked items.":
        "{done} di {total} oggetti seguiti.",
    ("kind", "part"):
        "parte",
    ("kind", "built item"):
        "oggetto costruito",
    ("kind", "relic"):
        "reliquia",
    "{name} is not counted: Forma, Kuva and the like are not inventory.":
        "{name} non viene contato: Forma, Kuva e simili non sono inventario.",
    "Did you mean: {names}?":
        "Intendevi: {names}?",
    "Enter a name first.":
        "Scrivi prima un nome.",
    "{name} is both a part and a built item. Choose which one under Save as.":
        "{name} è sia una parte sia un oggetto costruito. Scegli quale in Salva come.",
    "Nothing called {name}.":
        "Nulla chiamato {name}.",
    "{label}: built x{count}":
        "{label}: costruiti x{count}",
    "On record: {label} ({kind}) — {held}. Save writes the number on the right, so use the arrow to add one.":
        "Registrato: {label} ({kind}) — {held}. Salva scrive il numero a destra, quindi usa la freccia per aggiungerne uno.",
    "Removed":
        "Rimosso",
    "Nothing recorded yet.":
        "Ancora nulla di registrato.",
    "read from a recording":
        "letto da una registrazione",
    "from your Warframe profile":
        "dal tuo profilo di Warframe",
    "recorded after a relic run":
        "registrato dopo una missione con reliquia",
    "entered by hand":
        "inserito a mano",
    "restored by an undo":
        "ripristinato da un annullamento",
    "written by the self-test":
        "scritto dall'autotest",
    "Spare parts — {total} ducats from {copies} part(s) of {kinds} kind(s)":
        "Parti di troppo — {total} ducati; pezzi: {copies}, tipi: {kinds}",
    "{total} part(s) across {rows} kind(s) — {where}":
        "Parti: {total}, tipi: {rows} — {where}",
    "{total} built item(s) across {rows} kind(s) — {where}":
        "Oggetti costruiti: {total}, tipi: {rows} — {where}",
    "{rows} item(s) marked as mastered, none held — {where}":
        "Oggetti segnati come padroneggiati e non posseduti: {rows} — {where}",
    "Unticked readings are not written":
        "Le letture deselezionate non vengono scritte",
    "How many of these you actually have":
        "Quanti ne hai davvero",
    "Wrong?":
        "Sbagliato?",
    "Show the alternatives for this reading":
        "Mostra le alternative per questa lettura",
    "read \"{reading}\"":
        "letto “{reading}”",
    "What past imports wrote":
        "Cosa hanno scritto le importazioni passate",
    "Take this import back":
        "Annulla questa importazione",
    "Read as":
        "Letto come",
    "Was":
        "Era",
    "Now":
        "Ora",
    "Change":
        "Modifica",
    "#{id}  ·  {time}  ·  {changed} change(s) of {rows}":
        "#{id}  ·  {time}  ·  modifiche: {changed} su {rows}",
    "(taken back)":
        "(annullata)",
    "{tiles} tile(s) read, {questions} needed review. From {source}.":
        "Riquadri letti: {tiles}, da controllare: {questions}. Da {source}.",
    "Take import #{id} back?":
        "Annullare l'importazione #{id}?",
    "Import taken back":
        "Importazione annullata",
    "read as \"{reading}\"":
        "letto come “{reading}”",
    "\"{reading}\"":
        "“{reading}”",
    "Ignore — this tile is not a second one":
        "Ignora — questo riquadro non è un secondo",
    "Ignore — not a tracked item":
        "Ignora — non è un oggetto seguito",
    "Manual:":
        "Manuale:",
    "a name — a relic may carry its refinement, e.g. {relic}":
        "un nome — una reliquia può avere la sua rifinitura, es. {relic}",
    "How many:":
        "Quanti:",
    "How many of this you actually have":
        "Quanti ne hai davvero",
    "matches a known item":
        "corrisponde a un oggetto noto",
    "will be written as “{name}”":
        "verrà scritto come “{name}”",
    "no such name — did you mean “{name}”?":
        "nessun nome così — intendevi “{name}”?",
    "no such name — this will not be written":
        "nessun nome così — non verrà scritto",
    "Click to see where this came from":
        "Clicca per vedere da dove viene",
    "Click to see this tile full size":
        "Clicca per vedere questo riquadro a grandezza intera",
    "Where this came from":
        "Da dove viene",
    "Close  (Esc)":
        "Chiudi  (Esc)",
    ("kind", "item"):
        "oggetto",
    ("kind", "mastery"):
        "maestria",
    ("category", "warframe"):
        'Warframe',
    ("category", "primary"):
        'Primaria',
    ("category", "secondary"):
        'Secondaria',
    ("category", "melee"):
        'Corpo a corpo',
    ("category", "archwing"):
        'Archwing',
    ("category", "archgun"):
        'Arch-Gun',
    ("category", "archmelee"):
        'Arch corpo a corpo',
    ("category", "necramech"):
        'Necramech',
    ("category", "companion"):
        'Compagno',
    ("category", "companion_weapon"):
        'Arma del compagno',
    ("category", "beast"):
        'Bestia',
    ("category", "amp"):
        'Amp',
    ("category", "weapon"):
        'Arma',
    ("category", "special"):
        'Speciale',
    ("category", "other"):
        'Altro',
    ("category", "component_only"):
        "solo componente",
    ("category", "reward_other"):
        "altra ricompensa",
    ("category", "unknown"):
        "sconosciuto",
    "the {language} names of the game are not downloaded yet: update the game data, then read the recording again":
        "i nomi del gioco in {language} non sono ancora scaricati: aggiorna i dati di gioco, poi rileggi la registrazione",
    "the {language} names of the things that are not tracked are missing: update the game data, or they may be read as tracked ones":
        "mancano i nomi in {language} delle cose non seguite: aggiorna i dati di gioco, altrimenti potrebbero essere lette come seguite",
    "{file} is {width}x{height} pixels, more than the limit of {limit} ([inventory] max_image_pixels in the config).":
        "{file} è di {width}x{height} pixel, più del limite di {limit} ([inventory] max_image_pixels nel config).",
    "{file} is too large: {error}":
        "{file} è troppo grande: {error}",
    "column fit too weak (score {score}) — is this an inventory recording?":
        "allineamento delle colonne troppo debole (punteggio {score}) — è una registrazione dell'inventario?",
    "too few populated rows to estimate the row pitch":
        "troppo poche righe piene per stimare la distanza tra le righe",
    "row fit weak (score {score})":
        "allineamento delle righe debole (punteggio {score})",
    ("scan stage", "re-reading names"):
        "rilettura dei nomi",
    ("scan stage", "checking repeats"):
        "controllo dei doppioni",
    ("scan stage", "reading stack counts"):
        "lettura delle quantità",
    ("scan stage", "reading"):
        "lettura",
    "cancelled":
        "annullata",
    "{stage} {done}, estimating...":
        "{stage} {done}, stima in corso...",
    "{minutes}:{seconds} left":
        "{minutes}:{seconds} rimasti",
    "{seconds}s left":
        "{seconds}s rimasti",
    "{stage} {percent}  ({done}/{total}, {words} words, {left})":
        "{stage} {percent}  ({done}/{total}, parole: {words}, {left})",
    "this tile's own name reads \"{own}\", which is longer than \"{page}\" — the picture says which":
        "il nome sul riquadro dice “{own}”, più lungo di “{page}” — decide l'immagine",
    "the tile reads as the blueprint of {name}, not the built item — the picture says which":
        "il riquadro si legge come lo schema di {name}, non l'oggetto costruito — decide l'immagine",
    "no rank was read under the name, so this may be the blueprint of {name} — the picture says which":
        "sotto il nome non è stato letto nessun grado, quindi potrebbe essere lo schema di {name} — decide l'immagine",
    "this tile's own name reads \"{own}\", the page pass read \"{page}\" — the picture says which":
        "il nome sul riquadro dice “{own}”, la lettura della pagina dice “{page}” — decide l'immagine",
    "the stack count read differently in different frames ({counts}) — {value} is what most of them said":
        "la quantità è stata letta diversamente in fotogrammi diversi ({counts}) — {value} è quella più frequente",
    "{name} has a Prime version, and a reading that lost the word would look exactly like this":
        "{name} ha una versione Prime, e una lettura che avesse perso la parola apparirebbe proprio così",
    "the reading does not clearly carry the word {word}":
        "la lettura non contiene chiaramente la parola {word}",
    "folder: {videos} recording(s) and {pictures} screenshot(s)":
        "cartella: registrazioni: {videos}, screenshot: {pictures}",
    ("scan stage", "sampling"):
        "campionamento",
    "cancelled after {frames} frames — the partial result is still usable":
        "annullata dopo {frames} fotogrammi — il risultato parziale è comunque utilizzabile",
    "this import shows the tab {tab}, which lists the whole inventory: record one tab at a time instead":
        "questa importazione mostra la scheda {tab}, che elenca tutto l'inventario: registra invece una scheda alla volta",
    "tile grid remembered from an earlier scan: {rows}px rows, {columns}px columns":
        "griglia dei riquadri ricordata da una scansione precedente: righe {rows}px, colonne {columns}px",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s) (spread {spread}px)":
        "griglia dei riquadri misurata sull'immagine: righe {rows}px, colonne {columns}px, da {frames} fotogrammi (dispersione {spread}px)",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s)":
        "griglia dei riquadri misurata sull'immagine: righe {rows}px, colonne {columns}px, da {frames} fotogrammi",
    ("scan stage", "sweeping the grid"):
        "esplorazione della griglia",

    # -- collection, ducats, rivens, trading, item window, market -----------
    "Everything recorded: what is held, what each set needs, and what drops it.":
        "Tutto ciò che è registrato: cosa possiedi, cosa serve a ogni set e cosa lo dà.",
    "Items":
        "Oggetti",
    "Relics":
        "Reliquie",
    "Everything you can hand to the kiosk without costing a set a piece. Checked against every recipe first.":
        "Tutto ciò che puoi consegnare al chiosco senza togliere un pezzo a un set. Prima confrontato con tutte le ricette.",
    "{item} (needs {count}x)":
        "{item} (ne servono {count}x)",
    "{ducats} in spare parts":
        "{ducats} in parti di troppo",
    "{ducats} in mastered sets":
        "{ducats} in set padroneggiati",
    "Nothing spare on the shelf.":
        "Niente di troppo tra le tue cose.",
    "{ducats} of those ducats sit in pieces that also form whole mastered sets below. Trade the parts or sell the set — not both, so they count once here.":
        "{ducats} di quei ducati stanno in pezzi che formano anche set padroneggiati interi qui sotto. Scambia le parti o vendi il set — non entrambi, quindi qui contano una volta.",
    "Copies a set no longer has a claim on. A recipe holds its count back while the set is still worth building; once its mastery is banked, the whole holding is surplus — unless the item is itself a piece of something not yet mastered, which keeps its own pieces on the shelf.":
        "Copie su cui un set non ha più diritto. Una ricetta trattiene la sua quantità finché vale la pena costruire il set; una volta ottenuta la maestria, tutto ciò che hai è in eccesso — a meno che l'oggetto sia a sua volta un pezzo di qualcosa non ancora padroneggiato, che tiene i propri pezzi.",
    "Spare part":
        "Parte di troppo",
    "Each":
        "Ciascuno",
    "Total":
        "Totale",
    "Click a part to see its set, a heading to reorder, or the last column once it has left the shelf":
        "Clicca una parte per vederne il set, un'intestazione per riordinare, o l'ultima colonna quando è uscita dalle tue scorte",
    "{held} held, {kept} kept back for the recipe":
        "{held} posseduti, {kept} tenuti per la ricetta",
    "The set is complete and mastered — it is offered whole further down as well, and it is worth more to a player than to the kiosk":
        "Il set è completo e padroneggiato — è offerto intero anche più sotto, e vale di più per un giocatore che per il chiosco",
    "Its set is built, and a built item is not traded, so nothing is kept back. Mastery comes from levelling the one you built.":
        "Il suo set è costruito, e un oggetto costruito non si scambia, quindi non si trattiene nulla. La maestria viene dal livellare quello che hai costruito.",
    "Its set is mastered, so nothing is kept back. Check you will not want to build one for its own sake.":
        "Il suo set è padroneggiato, quindi non si trattiene nulla. Controlla di non volerne costruire un altro solo per averlo.",
    "No mastered set is sitting complete on the shelf.":
        "Nessun set padroneggiato è completo tra le tue cose.",
    "Click a set to see it, a heading to reorder, or the last column once it has left the shelf":
        "Clicca un set per vederlo, un'intestazione per riordinare, o l'ultima colonna quando è uscito dalle tue scorte",
    "Built more than once — {count}":
        "Costruiti più volte — {count}",
    "Finished items you hold several of. Whether one is spare depends on what else eats it, which is the column on the right.":
        "Oggetti finiti che possiedi in più copie. Se una è di troppo dipende da cos'altro la consuma: è la colonna a destra.",
    "Click an item to see it, a heading to reorder, or the last column once one has left the shelf":
        "Clicca un oggetto per vederlo, un'intestazione per riordinare, o l'ultima colonna quando ne è uscito uno",
    "Nothing is kept back: its set is already built, and a built item is not traded. Building another would earn no mastery.":
        "Non si trattiene nulla: il suo set è già costruito, e un oggetto costruito non si scambia. Costruirne un altro non darebbe maestria.",
    "Nothing is kept back: its set is already mastered, so the recipe has no further claim. Building one again would mean farming the pieces afresh.":
        "Non si trattiene nulla: il suo set è già padroneggiato, quindi la ricetta non ha più diritti. Ricostruirlo vorrebbe dire farmare di nuovo i pezzi.",
    "Nothing is kept back — this is the whole holding.":
        "Non si trattiene nulla — questo è tutto ciò che hai.",
    "It’s gone":
        "È andato",
    "Gone?":
        "Sparito?",
    "Careful: {names} is built out of this. Selling one may cost you that set.":
        "Attenzione: {names} si costruisce con questo. Venderne uno può costarti quel set.",
    "Mastery is kept.":
        "La maestria resta.",
    "No pieces of this set are recorded, so there is nothing to take off the shelf.":
        "Nessun pezzo di questo set è registrato, quindi non c'è nulla da togliere.",
    "These come off the shelf:\n\n{listing}\n\nMastery is kept — the points were banked at rank 30.":
        "Questi escono dalle tue scorte:\n\n{listing}\n\nLa maestria resta — i punti sono stati ottenuti al grado 30.",
    "(bid {price}p)":
        "(richiesta {price}p)",
    "Search items...":
        "Cerca oggetti...",
    "Mastered":
        "Padroneggiati",
    "Not mastered":
        "Non padroneggiati",
    "Select an item to see its set composition, ducat values and which relics drop each piece.":
        "Seleziona un oggetto per vederne la composizione del set, i valori in ducati e quali reliquie danno ogni pezzo.",
    "{name}   built":
        "{name}   costruito",
    "No matches.":
        "Nessun risultato.",
    "No set pieces recorded for this item — it may be built from a blueprint and raw materials only.":
        "Nessun pezzo di set registrato per questo oggetto — forse si costruisce solo da uno schema e materie prime.",
    "Needed":
        "Necessari",
    "{held}  (need {count} more)":
        "{held}  (ne mancano {count})",
    "Relics dropping {name}":
        "Reliquie che danno {name}",
    "No relic data.":
        "Nessun dato sulle reliquie.",
    "{relic}   ·   you hold {held}":
        "{relic}   ·   ne hai {held}",
    "{relic}   ·   none held":
        "{relic}   ·   nessuna posseduta",
    "Search relics, e.g. Axi H3...":
        "Cerca reliquie, es. Axi H3...",
    "Select a relic to see what it drops and whether it is vaulted.":
        "Seleziona una reliquia per vedere cosa dà e se è nel Vault.",
    "(vaulted)":
        "(nel Vault)",
    "({count} different relics share this name)":
        "({count} reliquie diverse hanno questo nome)",
    "VAULTED":
        "NEL VAULT",
    "{share} of sources vaulted":
        "{share} delle fonti nel Vault",
    "Library":
        "Archivio",
    "What rivens for a weapon actually trade for — DE's weekly numbers for PC, real trades rather than listings. The roll dominates any single price; these are ballpark figures.":
        "A quanto vengono davvero scambiati i Riven di un'arma — i numeri settimanali di DE per PC, scambi reali e non annunci. Le statistiche del Riven pesano più di ogni singolo prezzo; sono cifre indicative.",
    "This week could not be fetched: {error}":
        "Impossibile scaricare questa settimana: {error}",
    "The week's riven prices could not be fetched: {error}\n\nThe next attempt happens on the next program start. The data changes once a week, so nothing is missed by waiting.":
        "Impossibile scaricare i prezzi Riven della settimana: {error}\n\nIl prossimo tentativo avviene al prossimo avvio del programma. I dati cambiano una volta a settimana, quindi aspettando non si perde nulla.",
    "Reading the week…":
        "Lettura della settimana…",
    "No data yet — the first successful weekly fetch fills this page.":
        "Ancora nessun dato — il primo scaricamento settimanale riuscito riempie questa pagina.",
    "Weapons":
        "Armi",
    "The stored weeks hold no weapon rows.":
        "Le settimane conservate non contengono righe di armi.",
    "Filter by weapon name":
        "Filtra per nome dell'arma",
    "Every type":
        "Tutti i tipi",
    "Weapon":
        "Arma",
    "Type":
        "Tipo",
    "Median unrolled":
        "Mediana senza roll",
    "Median rolled":
        "Mediana con roll",
    "Max rolled":
        "Massimo con roll",
    "Trades":
        "Scambi",
    "Click a weapon for its week-by-week history, or a heading to reorder the list":
        "Clicca un'arma per la cronologia settimana per settimana, o un'intestazione per riordinare l'elenco",
    "Faint rows have two trades or fewer on record — a rumour, not a price. Trades reads week / all stored weeks.":
        "Le righe sbiadite hanno al massimo due scambi registrati — una voce, non un prezzo. Scambi indica settimana / tutte le settimane conservate.",
    "Weapons — {shown} of {total}":
        "Armi — {shown} di {total}",
    "Weapons — {total}":
        "Armi — {total}",
    "Veiled":
        "Velati",
    "What an unopened riven of each type went for this week — the baseline under every unveiled number above.":
        "A quanto è andato questa settimana un Riven non aperto di ogni tipo — la base di ogni numero svelato qui sopra.",
    "Avg":
        "Media",
    "Median":
        "Mediana",
    "Min–Max":
        "Min–Max",
    "{type} riven  ·  history grows locally — a week the tool never saw stays a gap":
        "Riven {type}  ·  la cronologia cresce in locale — una settimana che il programma non ha visto resta un buco",
    "Week":
        "Settimana",
    "Trades unrolled":
        "Scambi senza roll",
    "Avg rolled":
        "Media con roll",
    "Min–Max rolled":
        "Min–Max con roll",
    "Stddev rolled":
        "Dev. std con roll",
    "Trades rolled":
        "Scambi con roll",
    "Jan":
        "gen",
    "Feb":
        "feb",
    "Mar":
        "mar",
    "Apr":
        "apr",
    ("month", "May"):
        "mag",
    "Jun":
        "giu",
    "Jul":
        "lug",
    "Aug":
        "ago",
    "Sep":
        "set",
    "Oct":
        "ott",
    "Nov":
        "nov",
    "Dec":
        "dic",
    "{month} {day}":
        "{day} {month}",
    "Prime sets you are missing parts of, as a message for the trading chat.":
        "Set Prime di cui ti mancano parti, come messaggio per la chat degli scambi.",
    "Prime parts no set of yours needs, as a message for the trading chat.":
        "Parti Prime che non servono a nessun tuo set, come messaggio per la chat degli scambi.",
    "Sets missing at most":
        "Set a cui mancano al massimo",
    "parts (0 = no limit)":
        "parti (0 = nessun limite)",
    "Cheapest seller asks at most":
        "Il venditore più economico chiede al massimo",
    "platinum (0 = no limit)":
        "Platinum (0 = nessun limite)",
    "Only sets I have not mastered":
        "Solo set non padroneggiati",
    "Vaulted only":
        "Solo nel Vault",
    "Include parts without a price":
        "Includi parti senza prezzo",
    "Trade for":
        "Scambia per",
    "Message":
        "Messaggio",
    "Copy message":
        "Copia messaggio",
    "Save as CSV...":
        "Salva come CSV...",
    "Save as HTML...":
        "Salva come HTML...",
    "Open in browser":
        "Apri nel browser",
    "Save as CSV opens in a spreadsheet; Save as HTML makes a page to look at, print or send. Open in browser writes that page to {path}, replacing it each time.":
        "Salva come CSV si apre in un foglio di calcolo; Salva come HTML crea una pagina da guardare, stampare o inviare. Apri nel browser scrive quella pagina in {path}, sostituendola ogni volta.",
    "Could not save the setting: {error}":
        "Impossibile salvare l'impostazione: {error}",
    "Stock last changed: {stock}. Mastery last imported: {mastery}. Import first if either is old.":
        "Scorte modificate l'ultima volta: {stock}. Ultima importazione della maestria: {mastery}. Importa prima se una delle due è vecchia.",
    "never recorded":
        "mai registrato",
    "not recorded yet":
        "non ancora registrato",
    "Got one":
        "Preso",
    "No part matches the filters.":
        "Nessuna parte corrisponde ai filtri.",
    "Count":
        "Numero",
    "Needs":
        "Serve",
    "Got it?":
        "Preso?",
    "Nothing to copy: no part matches the filters.":
        "Niente da copiare: nessuna parte corrisponde ai filtri.",
    "Click an item to see its set, a heading to reorder, or the last column once it is booked":
        "Clicca un oggetto per vederne il set, un'intestazione per riordinare, o l'ultima colonna quando è registrato",
    "{price}p · {age}":
        "{price}p · {age}",
    "Could not write {path}: {error}":
        "Impossibile scrivere {path}: {error}",
    "Save the list as CSV":
        "Salva l'elenco come CSV",
    "CSV (*.csv);;All files (*)":
        "CSV (*.csv);;Tutti i file (*)",
    "Save the list as a web page":
        "Salva l'elenco come pagina web",
    "Web page (*.html);;All files (*)":
        "Pagina web (*.html);;Tutti i file (*)",
    "Saved the page to {path}.":
        "Pagina salvata in {path}.",
    "Opened {path}":
        "Aperto {path}",
    "Copied ({count} characters). Paste it into the chat.":
        "Copiato ({count} caratteri). Incollalo nella chat.",
    "Copied":
        "Copiato",
    "{date} ({age})":
        "{date} ({age})",
    "Piece":
        "Pezzo",
    "needs {pieces}":
        "mancano {pieces}",
    "{need}   (+{count} spare)":
        "{need}   (+{count} di troppo)",
    "Every piece is here — this set can be built.":
        "Ci sono tutti i pezzi — questo set si può costruire.",
    "Relics that drop the missing pieces. \"Held\" counts what is in your inventory, at the refinement it is stored at — a relic you own is a relic you can open whether or not it still drops.":
        "Reliquie che danno i pezzi mancanti. “Possedute” conta ciò che è nel tuo inventario, alla rifinitura con cui è registrato — una reliquia che hai si può aprire, che esca ancora o no.",
    "Double-click a relic to see everything it drops":
        "Fai doppio clic su una reliquia per vedere tutto ciò che dà",
    "{held} of {total} pieces held":
        "{held} di {total} pezzi posseduti",
    "built x{count}":
        "costruiti x{count}",
    "{count} (1 kept)":
        "{count} (1 tenuto)",
    "0 (1 to keep)":
        "0 (1 da tenere)",
    ("list", "and"):
        "e",
    "Keep one {item} for myself, not for crafting {parents}":
        "Tieni un {item} per me, non per costruire {parents}",
    "With the box ticked the tool counts one {item} more than {parents} needs, and holds that many sets of pieces back.":
        "Con la casella spuntata il programma conta un {item} in più di quanto serve a {parents} e trattiene altrettanti set di pezzi.",
    "Keep one {item} for myself, not for crafting the items built from it":
        "Tieni un {item} per me, non per costruire gli oggetti che si fanno con esso",
    "With the box ticked the tool counts one {item} more than the items built from it needs, and holds that many sets of pieces back.":
        "Con la casella spuntata il programma conta un {item} in più di quanto serve agli oggetti che si fanno con esso e trattiene altrettanti set di pezzi.",
    "No price here is newer than {age}.":
        "Nessun prezzo qui è più recente di {age}.",
    "Refreshing is paused: warframe.market refused a request less than {age} ago.":
        "Aggiornamento in pausa: warframe.market ha rifiutato una richiesta meno di {age} fa.",
    "{count} request(s) at two a second — about {seconds} second(s).":
        "Richieste: {count}, a due al secondo — circa {seconds} secondi.",
    "Look up platinum prices ({count})":
        "Cerca prezzi in Platinum ({count})",
    "Platinum prices are current":
        "Prezzi in Platinum aggiornati",
    "{cost} Prices fetched in the last {age} are not asked again, except {count} that an older version of the tracker stored.":
        "{cost} I prezzi scaricati negli ultimi {age} non vengono richiesti di nuovo, tranne {count} salvati da una versione precedente del tracker.",
    "{cost} Prices fetched in the last {age} are not asked again.":
        "{cost} I prezzi scaricati negli ultimi {age} non vengono richiesti di nuovo.",
    "Refresh all prices ({count})":
        "Aggiorna tutti i prezzi ({count})",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone, except {count} that an older version of the tracker stored.":
        "{cost} Richiede di nuovo anche se un prezzo vale come attuale per {age}; uno controllato meno di {recent} fa viene lasciato, tranne {count} salvati da una versione precedente del tracker.",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone.":
        "{cost} Richiede di nuovo anche se un prezzo vale come attuale per {age}; uno controllato meno di {recent} fa viene lasciato.",
    "Every price here was checked less than {age} ago.":
        "Ogni prezzo qui è stato controllato meno di {age} fa.",
    "Nothing here is traded on warframe.market.":
        "Niente di questo viene scambiato su warframe.market.",
    "Stopped: warframe.market refused a request in the meantime.":
        "Interrotto: nel frattempo warframe.market ha rifiutato una richiesta.",
    "Fetching the market's item list…":
        "Scaricamento dell'elenco oggetti del mercato…",
    "Asking warframe.market… {done} of {total}":
        "Richiesta a warframe.market… {done} di {total}",
    "No refresh for {age}.":
        "Nessun aggiornamento per {age}.",
    "warframe.market has not been asked yet.":
        "warframe.market non è ancora stato interrogato.",
    "Prices from warframe.market, checked {dates}.":
        "Prezzi da warframe.market, controllati {dates}.",
    "the index is larger than {count} bytes":
        "l'indice è più grande di {count} byte",
    "warframe.market is rate-limiting this connection ({code}).":
        "warframe.market sta limitando le richieste di questa connessione ({code}).",
    "warframe.market refused the request ({code}).":
        "warframe.market ha rifiutato la richiesta ({code}).",
    "warframe.market answered {code}":
        "warframe.market ha risposto {code}",
    "warframe.market sent something that is not JSON":
        "warframe.market ha inviato qualcosa che non è JSON",
    "the item list came back empty":
        "l'elenco degli oggetti è arrivato vuoto",
    "nothing in warframe.market's item list matches the stored game data":
        "nulla nell'elenco oggetti di warframe.market corrisponde ai dati di gioco conservati",
    ("dative", "{count} days"):
        "{count} giorni",
    "{count} days":
        "{count} giorni",
    "the riven file did not parse: {error}":
        "il file dei Riven non è stato interpretato: {error}",
    "no sources.riven_prices_url is configured":
        "nessun sources.riven_prices_url è configurato",
    "the riven file parsed to {count} rows where a week has ~800 — refusing to store it":
        "il file dei Riven ha dato {count} righe dove una settimana ne ha circa 800 — mi rifiuto di salvarlo",
    "the riven file is not readable text: {error}":
        "il file dei Riven non è testo leggibile: {error}",
    "{first} to {last}":
        "dal {first} al {last}",
    "Companions":
        "Compagni",
    "Companion Weapons":
        "Armi dei compagni",
    "Arch-Gun":
        "Arch-Gun",
    "Parts (same ducat value)":
        "Parti (stessi ducati)",
    "Platinum":
        "Platinum",
    "Parts or platinum":
        "Parti o Platinum",
    "{days} d ago":
        "{days} g fa",
    "needs {n}x {item}":
        "servono {n}x {item}",
    "{path} is not a folder of your own that only you can open":
        "{path} non è una tua cartella che solo tu puoi aprire",
    # -- words for a first-time user, window sizes -----------------------------
    '{parts} parts and {items} built items read from a recording, last import {when}':
        'Letti da una registrazione — parti: {parts}, oggetti costruiti: {items}; ultima importazione {when}',
    'Deleted {holdings}, and {imports} import(s) from the history.\n\n{where}\n\nThe tracker starts again now.':
        'Eliminati — {holdings}; importazioni nella cronologia: {imports}.\n\n{where}\n\nIl tracker ora si riavvia.',
    'Saved {holdings} and {dismissed} dismissed reading(s) to {path}.':
        'Salvati in {path} — {holdings}; letture scartate: {dismissed}.',
    'Recorded now: {holdings}.':
        'Registrato ora — {holdings}.',
    'In the backup: {holdings}, written {time}.':
        'Nel backup — {holdings}; scritto {time}.',
    'Restored {holdings} and {dismissed} dismissed reading(s).':
        'Ripristinati — {holdings}; letture scartate: {dismissed}.',
    'Remove everything listed as {where}?':
        'Rimuovere tutto ciò che è registrato con origine {where}?',
    'Removed {holdings}.':
        'Rimossi — {holdings}.',
    '{total} part(s) across {rows} kind(s)':
        'parti: {total}, tipi: {rows}',
    '{total} built item(s) across {rows} kind(s)':
        'oggetti costruiti: {total}, tipi: {rows}',
    '{total} relic(s) across {rows} kind(s)':
        'Reliquie: {total}, tipi: {rows}',
    '{rows} item(s) marked as mastered':
        'oggetti segnati come padroneggiati: {rows}',
    '{total} relic(s) across {rows} kind(s) — {where}':
        'Reliquie: {total}, tipi: {rows} — {where}',
    'the inventory has been deleted since':
        "nel frattempo l'inventario è stato eliminato",
    'The reading failed: {detail}':
        'Lettura non riuscita: {detail}',
    '"Read the names" recognised no name in these regions.':
        '“Leggi i nomi” non ha riconosciuto nessun nome in queste aree.',
    'Nothing was recognised':
        'Non è stato riconosciuto nulla',
    'No weapon matches the filter.':
        'Nessuna arma corrisponde al filtro.',
    'Warframe probably uses this key itself. A key the game leaves alone, such as a function key, is safer.':
        'Probabilmente Warframe usa già questo tasto. È più sicuro un tasto che il gioco non usa, come un tasto funzione.',
    'parts with ducats':
        'parti con ducati',
    'set pieces':
        'pezzi dei set',
    'rewards not matched':
        'ricompense non abbinate',
    'look-alike names':
        'nomi simili',
    "names in the game's language":
        'nomi nella lingua del gioco',
    'relics the page lists as dropping':
        'reliquie che per la pagina escono',
    'relic names known':
        'nomi di reliquie noti',
    'names available':
        'nomi disponibili',
    'could not reach {host}; check your internet connection':
        'impossibile raggiungere {host}; controlla la connessione a Internet',
    'could not reach the server; check your internet connection':
        'impossibile raggiungere il server; controlla la connessione a Internet',
    'something went wrong inside the tracker; the log file says more':
        'qualcosa è andato storto nel tracker; il file di log dice di più',
    'create a report: Settings, tab Rewards':
        'crea un report: Impostazioni, scheda Ricompense',
    '{key} is not a known key name':
        '{key} non è un nome di tasto conosciuto',
    'does not load ({hint})':
        'non si carica ({hint})',
    'Building the item list from {count} downloaded file(s)…':
        "Creazione dell'elenco degli oggetti da {count} file scaricati…",
    'Item list built — {total} name(s) to match against. Vault status is not in it; Setup fetches that.':
        'Elenco degli oggetti creato — {total} nomi con cui confrontare. Lo stato del Vault non è incluso; lo scarica la Configurazione.',
    'No game data yet — open Setup and press Download game data.':
        'Ancora nessun dato di gioco — apri Configurazione e premi “Scarica i dati di gioco”.',
    'Could not build the item list: {message} — open Setup and press Download game data.':
        "Impossibile creare l'elenco degli oggetti: {message} — apri Configurazione e premi “Scarica i dati di gioco”.",
    'Remove these lines and use the measured values?':
        'Rimuovere queste righe e usare i valori misurati?',
    'Wrong picture?':
        'Immagine sbagliata?',
    'The kiosk pays {ducats} ducats. You have {held} now and {after} afterwards. {fate}':
        'Il chiosco paga {ducats} ducati. Ora ne hai {held}, dopo {after}. {fate}',
    'You have {held} now and {after} afterwards. Mastery is kept.':
        'Ora ne hai {held}, dopo {after}. La maestria resta.',
    'Every piece held and the mastery already banked. Building these earns no points, so the pieces are worth more at the kiosk than in the foundry — and the whole set is worth more to another player than to the kiosk.':
        'Tutti i pezzi posseduti e maestria già ottenuta. Costruirli non dà punti, quindi i pezzi valgono di più al chiosco che nella fucina — e il set intero vale di più per un altro giocatore che per il chiosco.',
    'Marked as gone: {count} × {name}. You now have {after}.':
        'Segnato come sparito: {count} × {name}. Ora ne hai {after}.',
    'Marked as gone: 1 {name} set.':
        'Segnato come sparito: 1 set {name}.',
    'Mark as gone?':
        'Segnare come sparito?',
    'Mark 1 built {name} as gone?':
        'Segnare 1 {name} costruito come sparito?',
    'Mark set as gone?':
        'Segnare il set come sparito?',
    'Mark 1 {name} set as gone?':
        'Segnare 1 set {name} come sparito?',
    'The first figure is the lowest asking price; "bid" is the highest offer of a buyer.':
        "La prima cifra è il prezzo richiesto più basso; “richiesta” è l'offerta più alta di un acquirente.",
    'No open fissure matches the buttons above.':
        'Nessuna frattura aperta corrisponde ai pulsanti qui sopra.',
    'No relic of yours is of the era you picked.':
        "Nessuna delle tue reliquie è dell'era scelta.",
    'No relics are recorded yet. Record your relics on the Import page, or add them under Collection → Add and correct.':
        'Ancora nessuna reliquia registrata. Registra le tue reliquie nella pagina Importa, o aggiungile in Collezione → Aggiungi e correggi.',
    'None of your relics drops a part you are missing.':
        'Nessuna delle tue reliquie dà una parte che ti manca.',
    'The letter and the number after a part: how rare it is in this relic, and the chance to get it from one opening.':
        'La lettera e il numero dopo una parte: quanto è rara in questa reliquia, e la probabilità di ottenerla con una sola apertura.',
    'No game data yet. Every tile would match nothing and the review would come back empty — open Setup and press Download game data first. It reuses what is already downloaded.':
        'Ancora nessun dato di gioco. Nessun riquadro corrisponderebbe a nulla e la revisione tornerebbe vuota — apri Configurazione e premi prima “Scarica i dati di gioco”. Riusa ciò che è già scaricato.',
    'Whole inventory recorded':
        "Registrato l'intero inventario",
    'This import shows the tab {tab}, which lists your whole inventory. The tool does not track most of what is on it, and the review will ask you many questions. Better record one tab at a time: the first step on this page lists them.\n\nReview it anyway?':
        'Questa importazione mostra la scheda {tab}, che elenca tutto il tuo inventario. Il programma non segue gran parte di ciò che contiene, e la revisione ti farà molte domande. Meglio registrare una scheda alla volta: il primo passo in questa pagina le elenca.\n\nControllarla comunque?',
    'Discard the scan?':
        'Scartare la scansione?',
    'There is nothing to match tiles against yet — open Setup and press Download game data first.':
        "Non c'è ancora nulla con cui confrontare i riquadri — apri Configurazione e premi prima “Scarica i dati di gioco”.",
    'No game data yet':
        'Ancora nessun dato di gioco',
    'There is no game data yet, so no tile could match anything — open Setup, press Download game data, and scan again.':
        'Non ci sono ancora dati di gioco, quindi nessun riquadro poteva corrispondere — apri Configurazione, premi “Scarica i dati di gioco” e scansiona di nuovo.',
    'No inventory was found in this recording. Record one tab of the inventory per recording or screenshot, as the guide says under "Record your inventory".':
        "In questa registrazione non è stato trovato nessun inventario. Registra una scheda dell'inventario per ogni registrazione o screenshot, come spiega la guida in “Record your inventory”.",
    'Continue without them?':
        'Continuare senza di esse?',
    'Mark as not mastered':
        'Segna non padroneggiati',
    'Restore this backup?':
        'Ripristinare questo backup?',
    'Replace what is recorded with the backup?':
        'Sostituire ciò che è registrato con il backup?',
    '{label}: removed':
        '{label}: rimosso',
    'Remove this source?':
        'Rimuovere questa origine?',
    'Mastery cannot be re-scanned, so save a backup first if you are unsure.':
        'La maestria non si può riscansionare, quindi se non sei sicuro salva prima un backup.',
    'No relics yet. Use the Import page.':
        'Ancora nessuna reliquia. Usa la pagina Importa.',
    'No game data yet. Open Setup.':
        'Ancora nessun dato di gioco. Apri Configurazione.',
    'Drawings over the game window. Mouse clicks go through them to the game, and nothing is sent to it. While the reward overlay is up, the tool looks at the heading of the reward screen to know when to take it away, and at your left clicks if it counts your pick.':
        "Disegni sopra la finestra di gioco. I clic del mouse li attraversano e arrivano al gioco, e al gioco non viene inviato nulla. Finché l'overlay delle ricompense è visibile, il programma guarda il titolo della schermata delle ricompense per sapere quando toglierlo, e i tuoi clic sinistri se conta la tua scelta.",
    "All back to the theme's colours":
        'Tutti ai colori del tema',
    "Back to the theme's colour":
        'Torna al colore del tema',
    'No piece matches the filter and the buttons above.':
        'Nessun pezzo corrisponde al filtro e ai pulsanti qui sopra.',
    'Every piece held and the mastery still owed. Building these is the shortest way to move the number at the top of the page.':
        'Tutti i pezzi posseduti e maestria ancora da ottenere. Costruirli è la via più breve per far salire il numero in cima alla pagina.',
    'Marked as built: 1 {name}. The parts it took came off your inventory.':
        'Segnato come costruito: 1 {name}. Le parti usate sono state tolte dal tuo inventario.',
    'Mark as built?':
        'Segnare come costruito?',
    'Mark 1 {name} as built?':
        'Segnare 1 {name} come costruito?',
    'game window name {window_class}   ·   hotkey {hotkey}':
        'nome della finestra di gioco {window_class}   ·   tasto rapido {hotkey}',
    'not found — nothing matches {window_class}. "Detect..." (Settings, tab Capture) lists what is open.':
        'non trovata — nulla corrisponde a {window_class}. “Rileva...” (Impostazioni, scheda Cattura) elenca ciò che è aperto.',
    'Press the hotkey on a reward screen and the tool switches to this page, with the four options ranked. Its window does not come to the front by itself.':
        'Premi il tasto rapido su una schermata delle ricompense e il programma passa a questa pagina, con le 4 opzioni in ordine. La sua finestra non viene in primo piano da sola.',
    'Key name, e.g. F8':
        'Nome del tasto, es. F8',
    'Game window name':
        'Nome della finestra di gioco',
    'Move pictures to the trash after':
        'Sposta le immagini nel cestino dopo',
    'No window name':
        'Nessun nome di finestra',
    'Written to {path}.\nThe hotkey and the window name are in use from now on; no restart is needed.':
        'Scritto in {path}.\nIl tasto rapido e il nome della finestra sono usati da subito; non serve riavviare.',
    '"{key}" is not a key name the tool knows (it wants names such as F8, PAUSE or BACKSLASH). Use "Choose a key..." and press the key instead.':
        '“{key}” non è un nome di tasto che il programma conosce (vuole nomi come F8, PAUSE o BACKSLASH). Usa “Scegli un tasto...” e premi il tasto.',
    'Game window name is empty, so nothing was saved. It is the name the desktop knows the game\'s window by, and without it no screen can be read. With Warframe running, "Detect..." lists the open windows: double-click the game\'s.':
        'Il nome della finestra di gioco è vuoto, quindi non è stato salvato nulla. È il nome con cui il desktop conosce la finestra del gioco, e senza non si può leggere nessuna schermata. Con Warframe in esecuzione, “Rileva...” elenca le finestre aperte: fai doppio clic su quella del gioco.',
    'Delete your inventory now?':
        'Eliminare ora il tuo inventario?',
    'Delete everything now?':
        'Eliminare tutto ora?',
    'Restart now?':
        'Riavviare ora?',
    'Something is missing: {detail}. "Create report" (Settings, tab Rewards) lists every part.':
        'Manca qualcosa: {detail}. “Crea report” (Impostazioni, scheda Ricompense) elenca ogni componente.',
    'Choose file...':
        'Scegli file...',
    'There is no X display, so the game window cannot be looked for. Warframe runs through XWayland on a Wayland desktop; if this stays, "Create report" (Settings, tab Rewards) tells more.':
        "Non c'è un display X, quindi la finestra di gioco non può essere cercata. Su un desktop Wayland, Warframe gira tramite XWayland; se il problema rimane, “Crea report” (Impostazioni, scheda Ricompense) dice di più.",
    'No keyboard device can be read, although the "input" group is active. Is a keyboard connected? "Create report" (Settings, tab Rewards) lists what the tool sees.':
        'Nessuna tastiera è leggibile, anche se il gruppo “input” è attivo. È collegata una tastiera? “Crea report” (Impostazioni, scheda Ricompense) elenca ciò che il programma vede.',
    'The message and the web page are written in English, because other players read them.':
        'Il messaggio e la pagina web sono scritti in inglese, perché li leggono altri giocatori.',
    'Booked: 1 × {name}. You now have {count}.':
        'Registrato: 1 × {name}. Ora ne hai {count}.',
    'Undone. You have {count} × {name} again.':
        'Annullato. Hai di nuovo {count} × {name}.',
    'You are not missing a part of any Prime set.':
        'Non ti manca nessuna parte di nessun set Prime.',
    'No spare Prime part: every part you hold is still needed by a set of yours.':
        'Nessuna parte Prime di troppo: ogni parte che possiedi serve ancora a un tuo set.',
    'Nothing was undone: the number of {name} has changed since.':
        'Non è stato annullato nulla: la quantità di {name} è cambiata nel frattempo.',
    'You have {held} now and {after} afterwards.':
        'Ora ne hai {held}, dopo {after}.',
    'Mark 1 {name} as gone?':
        'Segnare 1 {name} come sparito?',
    'Adds 1 of this part to your stock; Undo above takes it back.':
        'Aggiunge 1 di questa parte alle tue scorte; “Annulla” qui sopra lo toglie.',
    'Undo':
        'Annulla',
    'Takes this one booking back':
        'Annulla solo questa registrazione',
    'Nothing to show yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.':
        'Ancora niente da mostrare: i dati di gioco non sono scaricati. Apri Configurazione (in basso a sinistra) e premi “Scarica i dati di gioco”.',
    'Nothing to show yet: no inventory is recorded. Record it on the Import page, or add items by hand under Collection → Add and correct.':
        'Ancora niente da mostrare: nessun inventario è registrato. Registralo nella pagina Importa, o aggiungi oggetti a mano in Collezione → Aggiungi e correggi.',
    'Take import back?':
        "Annullare l'importazione?",
    'Choose a key...':
        'Scegli un tasto...',
    'The lookup failed: {error}':
        'Ricerca non riuscita: {error}',
    'Next automatic run: within {minutes} minutes if pictures are missing, and after the next import':
        'Prossima esecuzione automatica: entro {minutes} minuti se mancano immagini, e dopo la prossima importazione',
    'Marks everything this account has ever levelled to its rank cap, including items levelled and sold long ago. A scan cannot see those — nothing about them is on screen. With your account id in and the switch below on, the tool fetches your profile by itself, once a day.':
        "Segna tutto ciò che questo account ha mai portato al grado massimo, anche oggetti livellati e venduti molto tempo fa. Una scansione non può vederli — sullo schermo non c'è traccia. Inserito l'id dell'account e con l'interruttore qui sotto attivo, il programma scarica il profilo da solo, una volta al giorno.",
    'Next automatic fetch: within {minutes} minutes':
        'Prossimo scaricamento automatico: entro {minutes} minuti',
    'This relic is not in the game data.':
        'Questa reliquia non è nei dati di gioco.',
    ('riven', 'Rifle'):
        'Fucile',
    ('riven', 'Shotgun'):
        'Fucile a pompa',
    ('riven', 'Pistol'):
        'Pistola',
    ('riven', 'Melee'):
        'Corpo a corpo',
    ('riven', 'Archgun'):
        'Arch-Gun',
    ('riven', 'Companion Weapon'):
        'Arma compagno',
    ('mission', 'Capture'):
        'Cattura',
    ('mission', 'Extermination'):
        'Sterminio',
    # -- added by tests/tools/catalogue_sync.py -------------------------------
    'That is not an account id: it has 24 characters, only the digits 0 to 9 and the letters a to f.':
        'Questo non è un id account: ha 24 caratteri, solo le cifre da 0 a 9 e le lettere da a a f.',
    'yesterday':
        'ieri',
    'last update {stamp} ({age})':
        'ultimo aggiornamento {stamp} ({age})',
    'found, last written {when} ({age})':
        "trovato, scritto l'ultima volta {when} ({age})",
    'Vault status refreshed {age}.':
        'Stato del Vault aggiornato {age}.',
    'Type the name of an item first.':
        'Scrivi prima il nome di un oggetto.',
    'Already taken back. The table still shows what the import wrote.':
        "Già annullata. La tabella mostra ancora ciò che l'importazione aveva scritto.",
    'mods':
        'mod',
    'arcanes':
        'arcane',
    'This deletes every part, item, relic, mod and arcane you own, all mastery, the import history and the dismissed readings.\n\nSettings, the downloaded game data, prices and the riven history stay.\n\nA backup of what is deleted goes to the trash first; "Restore from a backup..." on the Collection page, tab "Add and correct", reads it.\n\nThe tracker then starts again.':
        'Elimina ogni parte, oggetto, reliquia, Mod e Arcane che possiedi, tutta la maestria, la cronologia delle importazioni e le letture scartate.\n\nImpostazioni, dati di gioco scaricati, prezzi e cronologia Riven restano.\n\nPrima un backup di ciò che viene eliminato va nel cestino; “Ripristina da un backup...” nella pagina Collezione, scheda “Aggiungi e correggi”, lo legge.\n\nPoi il tracker si riavvia.',
    'Parts, built items, mastery, relics, mods, arcanes and the readings you have dismissed — everything you put in, and nothing that can be rebuilt from the manifests. Restoring replaces what is recorded.':
        'Parti, oggetti costruiti, maestria, reliquie, Mod, Arcane e letture scartate — tutto ciò che hai inserito, e nulla che si possa ricostruire dai file di gioco. Il ripristino sostituisce ciò che è registrato.',
    'This backup is from before mods and arcanes were kept; yours stay as they are.':
        'Questo backup è di quando Mod e Arcane non venivano ancora conservati; i tuoi restano come sono.',
    'From {source}.':
        'Da {source}.',
    ('kind', 'mod'):
        'mod',
    ('kind', 'arcane'):
        'arcane',
    'read from a file':
        'letto da un file',
    '{total} mod(s) and arcane(s) across {rows} kind(s) — {where}':
        'Mod e Arcane: {total}, tipi: {rows} — {where}',
    'warframe.market sent no list of orders':
        'warframe.market non ha inviato un elenco di offerte',
    '{total} mod(s) and arcane(s) across {rows} kind(s)':
        'Mod e Arcane: {total}, tipi: {rows}',
    'Rank 0':
        'Grado 0',
    'Max rank':
        'Grado max',
    'Prices of mods and arcanes':
        'Prezzi di Mod e Arcane',
    'Fetch the prices of mods and arcanes by itself':
        'Scarica da solo i prezzi di Mod e Arcane',
    'While the tracker is open it asks warframe.market by itself, one request for each mod or arcane, what you hold first. Prices of Prime parts still come only when you press a button or the reward hotkey.':
        'Finché il tracker è aperto interroga warframe.market da solo, una richiesta per ogni Mod o Arcane, prima quelli che possiedi. I prezzi delle parti Prime arrivano sempre solo quando premi un pulsante o il tasto rapido delle ricompense.',
    'Requests a minute, at most':
        'Richieste al minuto, al massimo',
    'Ask for a price again after':
        'Richiedi di nuovo un prezzo dopo',
    '{current} of {total} prices are current.':
        'Prezzi aggiornati: {current} di {total}.',
    "warframe.market's item list has no mods or arcanes stored yet.":
        "Nell'elenco oggetti di warframe.market non sono ancora salvati Mod né Arcane.",
    'Switched off.':
        'Disattivato.',
    'Asking warframe.market now.':
        'Richiesta a warframe.market in corso.',
    'Paused: warframe.market refused a request less than {age} ago.':
        'In pausa: warframe.market ha rifiutato una richiesta meno di {age} fa.',
    'Waiting until {time}: the last request got no answer or failed.':
        "In attesa fino alle {time}: l'ultima richiesta non ha avuto risposta o è fallita.",
    'Waiting while a page looks up prices.':
        'In attesa mentre una pagina cerca i prezzi.',
    'Asking for them one after the other.':
        "Li richiede uno dopo l'altro.",
    'Waiting: the requests for the rest failed; they are asked again after {age}.':
        'In attesa: le richieste per gli altri sono fallite; verranno ripetute dopo {age}.',
    'Resting: no price is old enough to ask for again.':
        'A riposo: nessun prezzo è abbastanza vecchio da richiederlo di nuovo.',
    'Last fetched: {name}, {when}.':
        'Ultimo scaricato: {name}, {when}.',
    'Mods':
        'Mod',
    'Arcanes':
        'Arcane',
    'Mod':
        'Mod',
    'Arcane':
        'Arcane',
    'Copies you can give away: of each mod, everything but one at its highest rank.':
        'Copie che puoi cedere: di ogni Mod, tutto tranne 1 al suo grado più alto.',
    'Arcanes you can give away: what goes beyond a full stack of the highest rank.':
        'Arcane che puoi cedere: ciò che supera una pila completa del grado più alto.',
    'Mods you do not have and warframe.market trades.':
        'Mod che non possiedi e che si scambiano su warframe.market.',
    'Arcanes below a full stack of the highest rank, and how many unranked copies are still needed.':
        'Arcane senza ancora una pila completa del grado più alto, e quante copie senza grado mancano.',
    'warframe.market’s list of mods and arcanes is not here yet. It comes by itself while the tracker is open, or press the button above.':
        "L'elenco dei Mod e degli Arcane di warframe.market non c'è ancora. Arriva da solo mentre il tracker è aperto, oppure premi il pulsante qui sopra.",
    'No mod is missing.':
        'Non manca nessun Mod.',
    'Every arcane is at a full stack.':
        'Ogni Arcane ha una pila completa.',
    'Nothing is recorded yet. Enter what you hold on the {page} page under Collection, or read a file in with the command “wf upgrades import FILE”.':
        'Non è ancora registrato nulla. Inserisci ciò che possiedi nella pagina {page} in Collezione, oppure leggi un file con il comando “wf upgrades import FILE”.',
    'Everything spare is under {price}p.':
        'Tutto ciò che è di troppo vale meno di {price}p.',
    'No spare mod: of what warframe.market trades, you hold no copy you could give away.':
        'Nessun Mod di troppo: di ciò che si scambia su warframe.market non hai copie da cedere.',
    'No spare arcane: nothing goes beyond a full stack.':
        'Nessun Arcane di troppo: niente supera una pila completa.',
    'No price for these rows yet. Prices come by themselves while the tracker is open, or press the button below.':
        'Ancora nessun prezzo per queste righe. I prezzi arrivano da soli mentre il tracker è aperto, oppure premi il pulsante qui sotto.',
    'No price for these rows yet. Press the button below to ask for them.':
        'Ancora nessun prezzo per queste righe. Premi il pulsante qui sotto per richiederli.',
    'Together: {platinum}p. Rows with too few offers are not counted.':
        'In totale: {platinum}p. Le righe con troppo poche offerte non sono contate.',
    'Which card is gone?':
        'Quale scheda è andata?',
    'Hide them':
        'Nascondili',
    'Show them':
        'Mostrali',
    'Fetch the market’s item list':
        "Scarica l'elenco oggetti del mercato",
    'Prices fetched in the last {age} are not asked again.':
        'I prezzi scaricati negli ultimi {age} non vengono richiesti di nuovo.',
    'Worth':
        'Valore',
    'Not counted in the total: too few offers for a market price.':
        'Non contato nel totale: troppo poche offerte per un prezzo di mercato.',
    'The message is written in English, because other players read it.':
        'Il messaggio è scritto in inglese, perché lo leggono altri giocatori.',
    'Save as a text file...':
        'Salva come file di testo...',
    'Save the message as a text file':
        'Salva il messaggio come file di testo',
    'Markdown (*.md);;All files (*)':
        'Markdown (*.md);;Tutti i file (*)',
    'Saved the message to {path}.':
        'Messaggio salvato in {path}.',
    'Double-click a row to correct what you hold of it.':
        'Fai doppio clic su una riga per correggere quanto ne possiedi.',
    'A ranked arcane counts as the unranked copies it holds.':
        'Un Arcane con grado conta come le copie senza grado che contiene.',
    ('special of a mod', 'Requiem'):
        'Requiem',
    ('special of a mod', 'Riven'):
        'Riven',
    ('special of a mod', 'Operator'):
        'Operatore',
    ('special of a mod', 'Conclave'):
        'Conclave',
    ('special of a mod', 'flawed'):
        'difettoso',
    ('special of a mod', 'hidden'):
        'nascosto',
    ('special of a mod', 'variant'):
        'variante',
    '{owned} of {total} owned':
        'Posseduti: {owned} di {total}',
    '{owned} of {total} collected':
        'Raccolti: {owned} di {total}',
    'read {date}':
        'letto il {date}',
    'Nothing is recorded yet. Double-click a row to enter what you hold, or read a file in with the command “wf upgrades import FILE”.':
        'Non è ancora registrato nulla. Fai doppio clic su una riga per inserire ciò che possiedi, oppure leggi un file con il comando “wf upgrades import FILE”.',
    'Owned':
        'Posseduti',
    'Missing':
        'Mancanti',
    'Search mods...':
        'Cerca Mod...',
    'Search arcanes...':
        'Cerca Arcane...',
    'Max':
        'Max',
    'Have':
        'Hai',
    'Copies':
        'Copie',
    'To max rank':
        'Al grado max',
    'rank not known':
        'grado sconosciuto',
    '×{count} (charges)':
        '×{count} (cariche)',
    'charges':
        'cariche',
    'Rank {rank}':
        'Grado {rank}',
    '{count} more':
        'ancora {count}',
    'done':
        'completo',
    'done, {count} spare':
        'completo, {count} di troppo',
    'checked {date}':
        'controllato il {date}',
    '{count} mod(s) and arcane(s)':
        'Mod e Arcane: {count}',
    ('mod type', 'Warframe'):
        'Warframe',
    ('mod type', 'Primary'):
        'Primaria',
    ('mod type', 'Secondary'):
        'Secondaria',
    ('mod type', 'Melee'):
        'Corpo a corpo',
    ('mod type', 'Stance'):
        'Stile',
    ('mod type', 'Aura'):
        'Aura',
    ('mod type', 'Sentinel'):
        'Sentinella',
    ('mod type', 'Kavat'):
        'Kavat',
    ('mod type', 'Kubrow'):
        'Kubrow',
    ('mod type', 'Helminth Charger'):
        'Helminth Charger',
    ('mod type', 'Archwing'):
        'Archwing',
    ('mod type', 'Arch-Gun'):
        'Arch-Gun',
    ('mod type', 'Arch-Melee'):
        'Arch corpo a corpo',
    ('mod type', 'Railjack'):
        'Railjack',
    ('mod type', 'Parazon'):
        'Parazon',
    ('mod type', 'Requiem'):
        'Requiem',
    ('mod type', 'Riven'):
        'Riven',
    ('mod type', 'Operator'):
        'Operatore',
    ('mod type', 'Conclave'):
        'Conclave',
    ('mod type', 'Flawed'):
        'Difettoso',
    ('mod type', 'Hidden'):
        'Nascosto',
    ('mod type', 'Variant'):
        'Variante',
}

PLURALS: dict = {
    ("{n} day ago", "{n} days ago"): ("{n} giorno fa",
         "{n} giorni fa"),
    ("{n} relic still drops it", "{n} relics still drop it"):
        ("{n} reliquia lo dà ancora",
         "{n} reliquie lo danno ancora"),
    ("Open next — {n} relic(s) can drop something you need",
     "Open next — {n} relic(s) can drop something you need"):
        ("Da aprire ora — {n} reliquia può darti qualcosa che serve",
         "Da aprire ora — {n} reliquie possono darti qualcosa che serve"),
    ("Open next — {shown} of {n} relic(s) can drop something you need",
     "Open next — {shown} of {n} relic(s) can drop something you need"):
        ("Da aprire ora — {shown} di {n} reliquia può darti qualcosa che serve",
         "Da aprire ora — {shown} di {n} reliquie possono darti qualcosa che serve"),
    ("Open now — {n} fissure(s)", "Open now — {n} fissure(s)"):
        ("Aperte ora — {n} frattura",
         "Aperte ora — {n} fratture"),
    ("Ready to build — {n} complete set(s)", "Ready to build — {n} complete set(s)"):
        ("Pronti da costruire — {n} set completo",
         "Pronti da costruire — {n} set completi"),
    ("1 picture, {size} MB", "{n} pictures, {size} MB"):
        ("1 immagine, {size} MB",
         "{n} immagini, {size} MB"),
    ("{n} recording", "{n} recordings"):
        ("{n} registrazione",
         "{n} registrazioni"),
    ("{n} screenshot", "{n} screenshots"):
        ("{n} screenshot",
         "{n} screenshot"),
    ("{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of.", "{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of."):
        ("{n} pezzo è finito nella fucina: questa cattura mostra oggetti finiti che la precedente non aveva, e una costruzione consuma la ricetta. Deseleziona quelli che avevi di troppo.",
         "{n} pezzi sono finiti nella fucina: questa cattura mostra oggetti finiti che la precedente non aveva, e una costruzione consuma la ricetta. Deseleziona quelli che avevi di troppo."),
    ("{n} tiles", "{n} tiles"):
        ("{n} riquadro",
         "{n} riquadri"),
    ("{n} row(s) put back as they were.", "{n} row(s) put back as they were."):
        ("{n} riga rimessa com'era.",
         "{n} righe rimesse com'erano."),
    ("\"{reading}\"  —  {n} tile(s)", "\"{reading}\"  —  {n} tile(s)"):
        ("“{reading}”  —  {n} riquadro",
         "“{reading}”  —  {n} riquadri"),
    ("{n} tiles claim to be this relic and they cannot all be right — the pictures say which", "{n} tiles claim to be this relic and they cannot all be right — the pictures say which"):
        ("{n} riquadro dice di essere questa reliquia e non possono avere tutti ragione — decidono le immagini",
         "{n} riquadri dicono di essere questa reliquia e non possono avere tutti ragione — decidono le immagini"),
    ("{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake.", "{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake."):
        ("{n} di questi tipi è libero perché il suo set è già padroneggiato, segnato qui sotto. Dal chiosco non torna indietro nulla, quindi vale un secondo sguardo se potresti ancora costruirne uno solo per averlo.",
         "{n} di questi tipi sono liberi perché il loro set è già padroneggiato, segnati qui sotto. Dal chiosco non torna indietro nulla, quindi vale un secondo sguardo se potresti ancora costruirne uno solo per averlo."),
    ("Mastered sets — {total} ducats from {n} set(s)", "Mastered sets — {total} ducats from {n} set(s)"):
        ("Set padroneggiati — {total} ducati da {n} set",
         "Set padroneggiati — {total} ducati da {n} set"),
    ("Week of {first} – {last}, published {published} · {n} week collected", "Week of {first} – {last}, published {published} · {n} weeks collected"):
        ("Settimana dal {first} al {last}, pubblicata {published} · {n} settimana raccolta",
         "Settimana dal {first} al {last}, pubblicata {published} · {n} settimane raccolte"),
    ("{n} more set(s) miss more than {limit} parts; 0 lists them all.", "{n} more set(s) miss more than {limit} parts; 0 lists them all."):
        ("A {n} altro set mancano più di {limit} parti; 0 li elenca tutti.",
         "Ad altri {n} set mancano più di {limit} parti; 0 li elenca tutti."),
    ("Saved {n} row(s) to {path}.", "Saved {n} row(s) to {path}."):
        ("Salvata {n} riga in {path}.",
         "Salvate {n} righe in {path}."),
    ("{n} price(s) here are older than {age}.", "{n} price(s) here are older than {age}."):
        ("{n} prezzo qui è più vecchio di {age}.",
         "{n} prezzi qui sono più vecchi di {age}."),
    ("{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again.", "{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again."):
        ("{n} prezzo qui è stato salvato da una versione precedente del tracker; una ricerca lo richiede di nuovo.",
         "{n} prezzi qui sono stati salvati da una versione precedente del tracker; una ricerca li richiede di nuovo."),
    ("First fetches warframe.market's item list once: {n} part(s) are not in the stored one.", "First fetches warframe.market's item list once: {n} part(s) are not in the stored one."):
        ("Prima scarica una volta l'elenco oggetti di warframe.market: {n} parte non è in quello conservato.",
         "Prima scarica una volta l'elenco oggetti di warframe.market: {n} parti non sono in quello conservato."),
    ("{count} of {n} parts have no price yet; Look up platinum prices asks for them.", "{count} of {n} parts have no price yet; Look up platinum prices asks for them."):
        ("{count} di {n} parte non ha ancora un prezzo; Cerca prezzi in Platinum lo richiede.",
         "{count} di {n} parti non hanno ancora un prezzo; Cerca prezzi in Platinum li richiede."),
    ("{count} of {n} parts are not traded on warframe.market.", "{count} of {n} parts are not traded on warframe.market."):
        ("{count} di {n} parte non si scambia su warframe.market.",
         "{count} di {n} parti non si scambiano su warframe.market."),
    ("{count} of {n} parts had no seller on warframe.market at the last lookup.", "{count} of {n} parts had no seller on warframe.market at the last lookup."):
        ("{count} di {n} parte non aveva venditori su warframe.market all'ultima ricerca.",
         "{count} di {n} parti non avevano venditori su warframe.market all'ultima ricerca."),
    ("{count} hour", "{count} hours"):
        ("{count} ora",
         "{count} ore"),
    ("dative", "{count} hour", "{count} hours"):
        ("{count} ora",
         "{count} ore"),
    # -- words for a first-time user, window sizes -----------------------------
    ('{n} row(s) left alone: changed since this import.', '{n} row(s) left alone: changed since this import.'):
        ("{n} riga lasciata com'è: modificata dopo questa importazione.",
         '{n} righe lasciate come sono: modificate dopo questa importazione.'),
    ('{n} row(s) already stood as before this import.', '{n} row(s) already stood as before this import.'):
        ('{n} riga era già come prima di questa importazione.',
         '{n} righe erano già come prima di questa importazione.'),
    ('{n} mastery mark(s) kept: another import recorded them too.', '{n} mastery mark(s) kept: another import recorded them too.'):
        ("{n} indicazione di maestria mantenuta: l'ha registrata anche un'altra importazione.",
         "{n} indicazioni di maestria mantenute: le ha registrate anche un'altra importazione."),
    ('inventory import {n} day old', 'inventory import {n} days old'):
        ('inventario importato {n} giorno fa',
         'inventario importato {n} giorni fa'),
    ('mastery import {n} day old', 'mastery import {n} days old'):
        ('maestria importata {n} giorno fa',
         'maestria importata {n} giorni fa'),
    ('vault status {n} day old', 'vault status {n} days old'):
        ('stato del Vault di {n} giorno fa',
         'stato del Vault di {n} giorni fa'),
    ('{n} copy stays for its recipe.', '{n} copies stay for its recipe.'):
        ('{n} copia resta per la ricetta.',
         '{n} copie restano per la ricetta.'),
    ('Mark {n} spare {name} as gone?', 'Mark all {n} spare {name} as gone?'):
        ('Segnare come sparito {n} {name} di troppo?',
         'Segnare come spariti tutti gli esemplari di troppo di {name} ({n})?'),
    ('{n} reading was never opened and will be skipped rather than guessed at.', '{n} readings were never opened and will be skipped rather than guessed at.'):
        ('{n} lettura non è mai stata aperta e verrà saltata invece che indovinata.',
         '{n} letture non sono mai state aperte e verranno saltate invece che indovinate.'),
    ('It is your only spare copy. What its set still needs stays on the shelf.', '1 of your {n} spare copies goes. What its set still needs stays on the shelf.'):
        ('È la tua unica copia di troppo. Ciò che serve ancora al suo set resta nelle tue scorte.',
         'Se ne va 1 delle tue {n} copie di troppo. Ciò che serve ancora al suo set resta nelle tue scorte.'),
    ('{n} row(s) will be put back as they were.', '{n} row(s) will be put back as they were.'):
        ("{n} riga verrà rimessa com'era.",
         "{n} righe verranno rimesse com'erano."),
    ('{n} row(s) will be left alone: changed since this import.', '{n} row(s) will be left alone: changed since this import.'):
        ("{n} riga resterà com'è: modificata dopo questa importazione.",
         '{n} righe resteranno come sono: modificate dopo questa importazione.'),
    ('{n} row(s) already stand as before this import.', '{n} row(s) already stand as before this import.'):
        ("{n} riga è già com'era prima di questa importazione.",
         "{n} righe sono già com'erano prima di questa importazione."),
    ('{n} mastery mark(s) will be kept: another import recorded them too.', '{n} mastery mark(s) will be kept: another import recorded them too.'):
        ("{n} segno di maestria verrà mantenuto: lo ha registrato anche un'altra importazione.",
         "{n} segni di maestria verranno mantenuti: li ha registrati anche un'altra importazione."),
    ('{n} copy', '{n} copies'):
        ('{n} copia',
         '{n} copie'),
    ('{price}p (only {n} offer)', '{price}p (only {n} offers)'):
        ('{price}p (solo {n} offerta)',
         '{price}p (solo {n} offerte)'),
    ('only {n} offer', 'only {n} offers'):
        ('solo {n} offerta',
         'solo {n} offerte'),
    ('Old prices: {n} row here was checked more than {age} ago, the oldest on {date}. Do not take it for today’s price.', 'Old prices: {n} rows here were checked more than {age} ago, the oldest on {date}. Do not take them for today’s prices.'):
        ('Prezzi vecchi: {n} riga qui è stata controllata più di {age} fa, la più vecchia il {date}. Non è il prezzo di oggi.',
         'Prezzi vecchi: {n} righe qui sono state controllate più di {age} fa, la più vecchia il {date}. Non sono i prezzi di oggi.'),
    ('{n} row here shows a price that came with the program, checked {dates}.', '{n} rows here show a price that came with the program, checked {dates}.'):
        ('{n} riga qui mostra un prezzo arrivato con il programma, controllato {dates}.',
         '{n} righe qui mostrano un prezzo arrivato con il programma, controllato {dates}.'),
    ('{n} copy under {price}p is listed as well.', '{n} copies under {price}p are listed as well.'):
        ('Anche {n} copia sotto {price}p è in elenco.',
         'Anche {n} copie sotto {price}p sono in elenco.'),
    ('{n} more copy under {price}p', '{n} more copies under {price}p'):
        ('Ancora {n} copia sotto {price}p',
         'Ancora {n} copie sotto {price}p'),
    ('{n} full stack {price}p', '{n} full stacks {price}p each'):
        ('{n} pila completa {price}p',
         "{n} pile complete a {price}p l'una"),
}
