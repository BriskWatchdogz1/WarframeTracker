"""The French texts of the interface (`wft.i18n`): the English text is the key.

The words for the game's things are the French game's own (Relique, Schéma,
Fissure du Néant, Maîtrise, Fonderie, escouade, ducats); Prime, Forma, Riven
and Platinum stay. The reader is addressed with "vous". Names of items, relics
and missions never stand here: they follow the game's language. A key with a
second meaning is `(context, english)`; a plural is `(one, other)` and has both
French forms, the first one for 0 and 1.
"""

TEXTS: dict = {
    # -- the window ---------------------------------------------------------
    "Playing": "En jeu",
    "Rewards": "Récompenses",
    "Fissures": "Fissures",
    "Plan": "Plan",
    "Overlays": "Overlays",
    "Collection": "Collection",
    "Ducats": "Ducats",
    "Rivens": "Rivens",
    "Import": "Import",
    "Trading": "Échanges",
    "I want": "Je cherche",
    "I offer": "Je propose",
    "Setup": "Configuration",
    "Settings": "Paramètres",
    "{page} — under construction": "{page} — en construction",
    "relic & inventory helper": "aide reliques et inventaire",
    '<b>Version {new} is available</b> (you have {current}). <a href="{page}">Release page</a> - how to install it: <b>{chapter}</b> in the guide ({guide}).':
        "<b>La version {new} est disponible</b> (vous avez la {current}). <a href=\"{page}\">Page de la version</a> - pour l'installer\u00a0: <b>{chapter}</b> dans le guide ({guide}).",
    "This is the portable download: take the file with <b>portable</b> in its name.":
        "Ceci est le téléchargement portable\u00a0: prenez le fichier avec <b>portable</b> dans son nom.",
    "{count} part(s)": "Pièces\u00a0: {count}",
    "{count} built": "Fabriqués\u00a0: {count}",
    "{count} relic(s)": "Reliques\u00a0: {count}",
    "{mastered} of {total} mastered": "{mastered} sur {total} maîtrisés",
    "inventory import from today": "inventaire importé aujourd'hui",
    "inventory never imported": "inventaire jamais importé",
    "mastery import from today": "maîtrise importée aujourd'hui",
    "mastery import not recorded yet": "import de maîtrise pas encore enregistré",
    "vault status from today": "statut du coffre d'aujourd'hui",
    "vault status never fetched": "statut du coffre jamais récupéré",

    # -- the reward screen --------------------------------------------------
    "TAKE {position} — {name}": "PRENEZ {position} — {name}",
    "NOTHING WORTH TAKING": "RIEN À PRENDRE",
    "TAKE THIS": "À PRENDRE",
    "initial selection": "choix initial",
    "new pick: platinum price": "nouveau choix\u00a0: prix en Platinum",
    "Could not read the reward screen": "Écran de récompense illisible",
    "Open Warframe Tracker to see what happened.":
        "Ouvrez Warframe Tracker pour voir ce qui s'est passé.",
    "I took this   ({position})": "J'ai pris ça   ({position})",
    "already mastered": "déjà maîtrisé",
    "not mastered yet": "pas encore maîtrisé",
    "{ducats} ducats": "{ducats} ducats",
    "{owned}/{total} pieces": "{owned}/{total} pièces",
    "needs {part}": "manque\u00a0: {part}",
    "needs {count} other pieces": "il manque {count} autres pièces",
    "your relics give ~{chance:.0%}": "vos reliques\u00a0: ~{chance:.0%}",
    "FORMA": "FORMA",
    "NOT RECOGNISED": "NON RECONNU",
    "MISSING": "MANQUANT",
    "COMPLETES SET": "TERMINE LE SET",
    "{owned}/{total} parts": "{owned}/{total} pièces",
    "NO OTHER SOURCE": "AUCUNE AUTRE SOURCE",
    "SCARCE": "DIFFICILE",
    "BUILT": "FABRIQUÉ",
    "OWNED": "POSSÉDÉ",
    "OWNED ×{count}": "POSSÉDÉ ×{count}",
    "platinum: {price}": "platinum\u00a0: {price}",
    "{line}  ·  often sold": "{line}  ·  souvent vendu",
    "{line}  ·  rarely sold": "{line}  ·  rarement vendu",
    "waiting": "en attente",
    "no seller": "aucun vendeur",
    "not tradable": "non échangeable",
    "market unreachable": "marché injoignable",
    "lookups paused": "recherches en pause",
    "just now": "à l'instant",
    "{minutes} min ago": "il y a {minutes} min",
    "{hours} h ago": "il y a {hours} h",

    # -- the reasons of a recommendation -----------------------------------
    "Forma": "Forma",
    "not recognised": "non reconnu",
    "missing": "manquant",
    "owned {count}/{wanted}": "possédé {count}/{wanted}",
    "{item} wants {count}": "{item} en demande {count}",
    "needed for {item}": "nécessaire pour {item}",
    "completes the set ({total} parts)": "termine le set ({total} pièces)",
    "no relic drops it and you hold none":
        "aucune relique ne la donne et vous n'en avez aucune",
    "scarce — your relics give ~{chance:.0%}":
        "difficile à obtenir — vos reliques\u00a0: ~{chance:.0%}",
    "scarce — {count} relic still drops it":
        "difficile à obtenir — encore dans {count} relique",
    "vault status unknown": "statut du coffre inconnu",
    "owned": "possédé",
    "owned x{count}": "possédé x{count}",
    "{item} already built": "{item} déjà fabriqué",
    "{reason}, {ducats} ducats": "{reason}, {ducats} ducats",
    "nothing recognised": "rien de reconnu",
    "nothing worth taking": "rien à prendre",
    "{name} — {reason}": "{name} — {reason}",
    "{headline}   (or {name} for {ducats} ducats)":
        "{headline}   (ou {name} pour {ducats} ducats)",

    # -- why a part is on offer (Ducats) -------------------------------------
    "spare copy": "en trop",
    "set built": "set fabriqué",
    "whole set": "set entier",
    "mastered": "maîtrisé",

    # -- the Setup page ------------------------------------------------------
    "What the tool needs before it can read a reward screen. The first three steps are required; the others only help.":
        "Ce dont le programme a besoin avant de pouvoir lire un écran de récompense. Les 3 premières étapes sont obligatoires\u00a0; les autres sont seulement utiles.",
    "Open the guide": "Ouvrir le guide",
    "{pdf} is only in the release archive; this opens its source, {source}.":
        "{pdf} se trouve seulement dans l'archive de la version\u00a0; ceci ouvre sa source, {source}.",
    "There is no guide in this folder. {pdf} comes with the release archive.":
        "Il n'y a pas de guide dans ce dossier. {pdf} est fourni avec l'archive de la version.",
    "GUIDE.pdf": "GUIDE.pdf",
    "docs/GUIDE.md": "docs/GUIDE.md",
    "How to update": "How to update",
    "The desktop did not open {name}. Open the file yourself: {path}":
        "Le bureau n'a pas ouvert {name}. Ouvrez le fichier vous-même\u00a0: {path}",
    "Game data": "Données du jeu",
    "Keyboard access": "Accès au clavier",
    "Hotkey": "Raccourci",
    "Game log (EE.log)": "Journal du jeu (EE.log)",
    "Game window": "Fenêtre du jeu",
    "First reward screen": "Premier écran de récompense",
    "Your inventory": "Votre inventaire",
    "Program parts": "Composants du programme",
    "Done": "Terminé",
    "To do": "À faire",
    "Note": "Remarque",
    "Check": "Vérifier",
    "Done.": "Terminé.",
    "Failed: {message}": "Échec\u00a0: {message}",
    "{done} of {total} required steps done. Next: {step}.":
        "{done} étape(s) obligatoire(s) sur {total} terminée(s). Ensuite\u00a0: {step}.",
    "All required steps are done. Start a relic mission in Warframe and press {key} on the reward screen; the result appears on the Rewards page.":
        "Toutes les étapes obligatoires sont terminées. Lancez une mission à reliques dans Warframe et appuyez sur {key} à l'écran de récompense\u00a0; le résultat apparaît sur la page Récompenses.",
    "today": "aujourd'hui",
    "Game data is loaded (last updated {stamp}, {age}).":
        "Les données du jeu sont chargées (dernière mise à jour {stamp}, {age}).",
    "That is older than {days} days; the button fetches what is new.":
        "Cela date de plus de {days} jours\u00a0; le bouton récupère les nouveautés.",
    "Download game data": "Télécharger les données du jeu",
    "Update game data": "Actualiser les données du jeu",
    "The tool needs the names of Warframe's items and relics to recognise what the reward screen shows. The button downloads them from Digital Extremes, the game's maker. It needs an internet connection.":
        "Le programme a besoin des noms des objets et des reliques de Warframe pour reconnaître ce qu'affiche l'écran de récompense. Le bouton les télécharge chez Digital Extremes, le créateur du jeu. Une connexion Internet est nécessaire.",
    "The last attempt failed: {error}. Check the connection and press the button again.":
        "La dernière tentative a échoué\u00a0: {error}. Vérifiez la connexion et appuyez de nouveau sur le bouton.",
    "The bundled parts load, and the system has what they borrow from it.":
        "Les composants fournis se chargent, et le système a ce qu'ils lui empruntent.",
    "The tool can read the keyboard, so it hears your hotkey while Warframe is in front.":
        "Le programme peut lire le clavier, il entend donc votre raccourci quand Warframe est au premier plan.",
    'You are in the "input" group, but this login session started before that. Log out of the desktop and log in again, once. Nothing else is needed.':
        "Vous êtes dans le groupe «\u00a0input\u00a0», mais cette session a commencé avant. Déconnectez-vous du bureau et reconnectez-vous, 1 fois. Rien d'autre n'est nécessaire.",
    'Linux only lets a program read raw key presses if your user is in the "input" group. The tool needs that to hear the hotkey while Warframe has the focus. That is a wide permission: every program you run can then read all keystrokes. Run this command once in a terminal, then log out of the desktop and log in again:':
        "Linux ne laisse un programme lire les frappes brutes que si votre utilisateur est dans le groupe «\u00a0input\u00a0». Le programme en a besoin pour entendre le raccourci quand Warframe a le focus. C'est une permission étendue\u00a0: tout programme que vous lancez peut alors lire toutes les frappes. Exécutez cette commande 1 fois dans un terminal, puis déconnectez-vous du bureau et reconnectez-vous\u00a0:",
    "The bundled Python package evdev does not load, so the tool cannot read keys. Unpack the archive again and run ./install.sh from it.":
        "Le paquet Python evdev fourni ne se charge pas, le programme ne peut donc pas lire les touches. Décompressez de nouveau l'archive et lancez-y ./install.sh.",
    "The Python package python-evdev is not installed, so the tool cannot read keys. ./install.sh installs it; so does the package manager (package name: python-evdev).":
        "Le paquet Python python-evdev n'est pas installé, le programme ne peut donc pas lire les touches. ./install.sh l'installe, le gestionnaire de paquets aussi (nom du paquet\u00a0: python-evdev).",
    "Copy": "Copier",
    "The hotkey is {key}. Press it on the reward screen while Warframe is in front. You can choose another key at any time.":
        "Le raccourci est {key}. Appuyez dessus à l'écran de récompense quand Warframe est au premier plan. Vous pouvez choisir une autre touche à tout moment.",
    "Choose the key you will press on Warframe's reward screen, for example F8 or Pause. Pick one the game does not use. Press the button, then the key.":
        "Choisissez la touche que vous presserez à l'écran de récompense de Warframe, par exemple F8 ou Pause. Prenez-en une que le jeu n'utilise pas. Appuyez sur le bouton, puis sur la touche.",
    '"{key}" is not a key name the tool knows. Press the button and then the key, instead of typing it.':
        "«\u00a0{key}\u00a0» n'est pas un nom de touche connu du programme. Appuyez sur le bouton puis sur la touche, au lieu de la saisir.",
    "{key} is set, but it cannot be checked without python-evdev (see Keyboard access).":
        "{key} est définie, mais ne peut pas être vérifiée sans python-evdev (voir Accès au clavier).",
    "Found, last written {when}. With it the tool knows which relics your squad opened.":
        "Trouvé, écrit pour la dernière fois {when}. Il permet au programme de savoir quelles reliques votre escouade a ouvertes.",
    "The game log is not where the settings say, but the tool found it in your Steam libraries. Use it, and the tool knows which relics your squad opened.":
        "Le journal du jeu n'est pas à l'emplacement indiqué dans les paramètres, mais le programme l'a trouvé dans vos bibliothèques Steam. Utilisez-le, et le programme saura quelles reliques votre escouade a ouvertes.",
    "Found elsewhere": "Trouvé ailleurs",
    "The tool did not find the game log at the path in the settings (below). Warframe writes it when it runs, so start the game once. If the game is not installed through Steam, or sits in an unusual place, choose the file yourself. Without it the tool still works, but it is less sure about the names.":
        "Le programme n'a pas trouvé le journal du jeu au chemin indiqué dans les paramètres (ci-dessous). Warframe l'écrit quand il tourne, lancez donc le jeu 1 fois. Si le jeu n'est pas installé via Steam, ou se trouve à un endroit inhabituel, choisissez le fichier vous-même. Sans lui le programme fonctionne quand même, mais il est moins sûr des noms.",
    "Not found": "Introuvable",
    "Use this file": "Utiliser ce fichier",
    "Could not save: {error}": "Enregistrement impossible\u00a0: {error}",
    "Choose Warframe's EE.log": "Choisir le EE.log de Warframe",
    "Log files (*.log);;All files (*)": "Fichiers journaux (*.log);;Tous les fichiers (*)",
    "Warframe is running and the tool finds its window ({width}x{height}).":
        "Warframe est lancé et le programme trouve sa fenêtre ({width}x{height}).",
    "Start Warframe to check that the tool finds its window. This is only a check, nothing is needed here.":
        "Lancez Warframe pour vérifier que le programme trouve sa fenêtre. Ce n'est qu'une vérification, rien d'autre n'est requis ici.",
    "Not running": "Non lancé",
    "No display": "Pas d'affichage",
    "The game window could not be looked for: {detail}":
        "Impossible de chercher la fenêtre du jeu\u00a0: {detail}",
    "press {key}": "appuyez sur {key}",
    "press your hotkey": "appuyez sur votre raccourci",
    "Do a relic run and {press} on the reward screen. The tool reads it and shows here how many names it recognised. Nothing needs setting up for this: calibrate only if the names come out wrong, the default regions fit a 16:9 window.":
        "Faites une mission à reliques et {press} à l'écran de récompense. Le programme le lit et indique ici combien de noms il a reconnus. Rien à configurer pour cela\u00a0: ne calibrez que si les noms sortent faux, les zones par défaut conviennent à une fenêtre 16:9.",
    "Waiting": "En attente",
    "{recognised} of {total} names recognised ({age}). There is nothing to calibrate unless names you can read on the reward screen come out wrong.":
        "Noms reconnus\u00a0: {recognised} sur {total} ({age}). Rien à calibrer, sauf si des noms lisibles à l'écran de récompense sortent faux.",
    "The last reward screen could not be read":
        "Le dernier écran de récompense n'a pas pu être lu",
    "0 of {total} names recognised on the last reward screen":
        "Aucun des {total} noms reconnu au dernier écran de récompense",
    "{what} ({age}). If it was a reward screen and you can read the names on it, the tool is probably looking in the wrong place; calibrating on this very screen takes one dragged box. If it was not a reward screen, press the hotkey on one instead.":
        "{what} ({age}). Si c'était un écran de récompense avec des noms lisibles, le programme regarde sans doute au mauvais endroit\u00a0; calibrer sur cet écran même se fait en traçant 1 cadre. Sinon, appuyez sur le raccourci sur un écran de récompense.",
    "Calibrate with this screen": "Calibrer avec cet écran",
    "Import your inventory. Without it the tool does not know what you already have, so it cannot say which reward you still need. The Import page reads a recording or screenshots of your inventory: Choose recording... or Choose folder...":
        "Importez votre inventaire. Sans lui, le programme ignore ce que vous avez déjà et ne peut pas dire quelle récompense il vous manque. La page Import lit un enregistrement ou des captures d'écran de votre inventaire\u00a0: «\u00a0Choisir un enregistrement...\u00a0» ou «\u00a0Choisir un dossier...\u00a0»",
    "Not yet": "Pas encore",
    "Import your inventory": "Importer votre inventaire",
    "{detail}. A new import replaces these numbers.":
        "{detail}. Un nouvel import remplace ces chiffres.",
    "Import again": "Réimporter",

    # -- what readiness and its helpers find (Setup, `wf doctor` in English) --
    "not found ({hint})": "introuvable ({hint})",
    "could not run tesseract --list-langs": "tesseract --list-langs n'a pas pu s'exécuter",
    "language data present": "données de langue présentes",
    "missing ({hint})": "manquant ({hint})",
    "not found ({hint}): no desktop notification":
        "introuvable ({hint})\u00a0: pas de notification de bureau",
    "not found: the game window cannot be captured":
        "introuvable\u00a0: impossible de capturer la fenêtre du jeu",
    "does not load: {error}": "ne se charge pas\u00a0: {error}",
    "the window may not open on a Wayland desktop":
        "la fenêtre risque de ne pas s'ouvrir sur un bureau Wayland",
    "the overlays will not work": "les overlays ne fonctionneront pas",
    "{file} is not there: {effect}": "{file} est absent\u00a0: {effect}",
    "its system libraries cannot be checked (no ldd)":
        "ses bibliothèques système ne peuvent pas être vérifiées (pas de ldd)",
    "system libraries missing: {libraries} - {effect}":
        "bibliothèques système manquantes\u00a0: {libraries} - {effect}",
    "system libraries present": "bibliothèques système présentes",
    "all parts present": "tous les composants sont présents",
    "{name}: {text}": "{name}\u00a0: {text}",
    "part of this download: unpack the archive again":
        "fait partie de ce téléchargement\u00a0: décompressez de nouveau l'archive",
    "package {package}": "paquet {package}",
    "'{package}' of your system, not part of this download":
        "«\u00a0{package}\u00a0» de votre système, ne fait pas partie de ce téléchargement",
    "download the game data": "téléchargez les données du jeu",
    "not built yet - Setup -> Download game data":
        "pas encore construit - Configuration -> Télécharger les données du jeu",
    "built, but no update time recorded": "construit, mais sans date de mise à jour",
    "{detail}, older than the {days}-day reminder":
        "{detail}, plus ancien que le rappel à {days} j",
    "python-evdev missing": "python-evdev manquant",
    "install python-evdev": "installez python-evdev",
    "{count} readable input device(s)": "{count} périphérique(s) d'entrée lisible(s)",
    "member of 'input', but not active yet - log out and back in":
        "membre de «\u00a0input\u00a0», mais pas encore actif - déconnectez-vous puis reconnectez-vous",
    "log out and back in so keyboard access starts":
        "déconnectez-vous puis reconnectez-vous pour activer l'accès au clavier",
    "not a member of 'input'; the hotkey cannot read input devices":
        "pas membre de «\u00a0input\u00a0»\u00a0; le raccourci ne peut pas lire les périphériques d'entrée",
    "give yourself keyboard access": "accordez-vous l'accès au clavier",
    "no readable key device": "aucun périphérique à touches lisible",
    "no keyboard device could be read": "aucun clavier n'a pu être lu",
    "none configured": "aucun défini",
    "choose a hotkey": "choisissez un raccourci",
    "{key} (not validated, python-evdev missing)":
        "{key} (non vérifié, python-evdev manquant)",
    "choose the hotkey again": "choisissez de nouveau le raccourci",
    "not found at {path}": "introuvable à {path}",
    "no DISPLAY, cannot look": "pas de DISPLAY, recherche impossible",
    "not found - game not running?": "introuvable - le jeu est-il lancé\u00a0?",
    "nothing imported yet": "rien d'importé pour l'instant",
    "import your inventory": "importez votre inventaire",
    "date unknown": "date inconnue",
    'KDE holds notifications back while a fullscreen window has focus, so the recommendation does not appear while the game is in front. To change that: System Settings > Notifications, Do Not Disturb mode, Enable automatically: untick "While a fullscreen application is focused".':
        "KDE retient les notifications quand une fenêtre en plein écran a le focus, la recommandation n'apparaît donc pas quand le jeu est au premier plan. Pour changer cela\u00a0: Configuration du système > Notifications, mode Ne pas déranger, Activer automatiquement\u00a0: décochez «\u00a0Lorsqu'une application en plein écran a le focus\u00a0».",
    "English": "Anglais",
    "German": "Allemand",
    "French": "Français",
    "Spanish": "Espagnol",
    "Italian": "Italien",
    "Portuguese": "Portugais",
    "Polish": "Polonais",
    "Turkish": "Turc",
    "The {language} names of the game are not downloaded yet; update the game data":
        "Les noms du jeu en {language} ne sont pas encore téléchargés\u00a0; actualisez les données du jeu",
    "Tesseract's {language} data is missing ({hint})":
        "Les données Tesseract pour la langue {language} manquent ({hint})",

    # -- shared building blocks ----------------------------------------------
    "All": "Tout",
    "click to show": "cliquer pour afficher",

    # -- the Rewards page ----------------------------------------------------
    "Open Setup": "Ouvrir Configuration",
    "Best on your shelf": "Le meilleur de votre stock",
    "Closest to finishing": "Presque complets",
    'Which did you take?  ·  press "I took this" on its card':
        "Qu'avez-vous pris\u00a0?  ·  appuyez sur «\u00a0J'ai pris ça\u00a0» sur sa carte",
    "or type what you took": "ou saisissez ce que vous avez pris",
    "Which relic was yours?": "Quelle était votre relique\u00a0?",
    "Which {relic} did you refine?": "{relic}\u00a0: laquelle avez-vous raffinée\u00a0?",
    "Which {relic} was yours?": "{relic}\u00a0: laquelle était la vôtre\u00a0?",
    '<a href="folder">Picture kept: {name}</a>':
        '<a href="folder">Image conservée\u00a0: {name}</a>',
    "Not ready  ·  {todo}": "Pas prêt  ·  {todo}",
    "Ready  ·  press {key} on the reward screen":
        "Prêt  ·  appuyez sur {key} à l'écran de récompense",
    "No relic recorded here can drop a piece you still need. Import your relics, or this page will only ever be useful after the run rather than before it.":
        "Aucune relique enregistrée ici ne peut donner une pièce qui vous manque. Importez vos reliques, sinon cette page ne servira qu'après la mission plutôt qu'avant.",
    "vaulted": "au coffre",
    "<span style='color:{good}'>{percent}</span> chance of a part you need · <span style='color:{dim}'>{wants}</span>":
        "<span style='color:{good}'>{percent}</span> de chances d'obtenir une pièce manquante · <span style='color:{dim}'>{wants}</span>",
    "Nothing is close to finished. Import your inventory and this fills itself in.":
        "Rien n'est proche d'être complet. Importez votre inventaire et cette liste se remplira.",
    "no {name} is recorded as held": "aucune relique {name} n'est enregistrée comme possédée",
    "none of the relics in play is recorded as held":
        "aucune des reliques en jeu n'est enregistrée comme possédée",
    "{feedback}  ·  no relic taken off the shelf — {reason}":
        "{feedback}  ·  aucune relique retirée du stock — {reason}",
    "{feedback}  ·  run as {relic}": "{feedback}  ·  ouverte comme {relic}",
    "{feedback}  ·  no click seen, taken as your own card": "{feedback}  ·  aucun clic vu, prise comme votre propre carte",
    "RESCAN — {hotkey}": "RELIRE — {hotkey}",
    "RESCAN": "RELIRE",
    "The last one was never recorded — nothing was added for it. ({name} was the pick.)":
        "La dernière n'a jamais été enregistrée — rien n'a été ajouté. ({name} était le choix.)",
    "None of them read. If this keeps happening the capture is looking in the wrong place — Settings → Capture → Calibrate reward regions.":
        "Aucune n'a été lue. Si cela se répète, la capture regarde au mauvais endroit — Paramètres → Capture → Calibrer les zones de récompense.",
    "{advice}  Saw: {seen}": "{advice}  Lu\u00a0: {seen}",
    "Nothing on this screen was recognised. If you can read the names on it yourself, the regions are probably not where your screen has them: calibrating on this very screen takes one dragged box. If it was not a reward screen, ignore this.":
        "Rien n'a été reconnu sur cet écran. Si vous pouvez y lire les noms vous-même, les zones ne sont sans doute pas là où votre écran les affiche\u00a0: calibrer sur cet écran même se fait en traçant 1 cadre. Si ce n'était pas un écran de récompense, ignorez ceci.",
    "This screen could not be read. If it was a reward screen, calibrating on this very screen takes one dragged box; if not, ignore this.":
        "Cet écran n'a pas pu être lu. Si c'était un écran de récompense, calibrer sur cet écran même se fait en traçant 1 cadre\u00a0; sinon, ignorez ceci.",
    "Not recognised — type the name instead.":
        "Non reconnu — saisissez plutôt le nom.",
    "Recorded: {name} (+1)": "Enregistré\u00a0: {name} (+1)",
    "Recorded: {name}": "Enregistré\u00a0: {name}",
    "Clicking another card moves this rather than adding to it.":
        "Cliquer sur une autre carte déplace ce choix au lieu d'en ajouter un.",
    "No part called {typed} — closest is {closest}":
        "Aucune pièce nommée {typed} — la plus proche est {closest}",
    "No part called {typed}": "Aucune pièce nommée {typed}",

    # -- the capture and hotkey checks (Settings) ----------------------------
    "Relic": "Relique",
    "Relics in play": "Reliques en jeu",
    "The Rewards page fills when the hotkey reads a reward screen. This shows what it is doing and lets you test it without waiting for a reward screen.":
        "La page Récompenses se remplit quand le raccourci lit un écran de récompense. Ceci montre ce qu'elle fait et permet de la tester sans attendre un écran de récompense.",
    "The panel could not be created — check the log printed at startup. Nothing on this page will work until that is fixed.":
        "Le panneau n'a pas pu être créé — consultez le journal affiché au démarrage. Rien sur cette page ne fonctionnera tant que ce n'est pas corrigé.",
    "(not configured)": "(non configuré)",
    "(not set)": "(non défini)",
    "checking…": "vérification…",
    "Trigger test capture": "Lancer une capture test",
    "Log": "Journal",
    "found, {width}x{height}": "trouvée, {width}x{height}",
    "the log names relics this database does not know — run an update":
        "le journal cite des reliques que cette base de données ne connaît pas — lancez une mise à jour",
    "none in the log yet — matching falls back to every prime part, which still works but is less certain":
        "aucune dans le journal pour l'instant — la comparaison porte alors sur toutes les pièces Prime, ce qui fonctionne mais est moins sûr",
    "log unreadable: {error}": "journal illisible\u00a0: {error}",
    "{detail} — Setup tests that the key arrives. If it does nothing in the game, the button below bypasses it.":
        "{detail} — Configuration teste si la touche arrive. Si elle ne fait rien en jeu, le bouton ci-dessous la contourne.",
    "{detail} — choose it on the Setup page":
        '{detail} — choisissez-le sur la page Configuration',

    # -- one relic -----------------------------------------------------------
    "Common": "Commun",
    "Uncommon": "Inhabituel",
    "Rare": "Rare",
    "not tracked": "non suivi",
    "NEED  {held} of {need}": "REQUIS  {held} sur {need}",
    "built": "fabriqué",
    "have {held} of {need}": "{held} sur {need}",
    "have {held}": "en stock\u00a0: {held}",
    "vaulted — no more of these will drop": "au coffre — elle ne tombe plus",
    "available — still drops": "disponible — tombe encore",
    "{count} held": "possédées\u00a0: {count}",
    "none held": "aucune possédée",
    "odds shown for {refinement}": "chances affichées pour {refinement}",
    "On the shelf: {spread}": "En stock\u00a0: {spread}",
    "Reward": "Récompense",
    "Belongs to": "Appartient à",
    "Rarity": "Rareté",
    "Chance": "Chance",
    "You": "Vous",
    "(unresolved)": "(non résolu)",

    # -- choosing the key ----------------------------------------------------
    "Test the key": "Tester la touche",
    "Cancelled.": "Annulé.",
    "Cancel": "Annuler",
    "Stop testing": "Arrêter le test",
    "Press the key you want to use, now. {key} cancels.":
        "Appuyez maintenant sur la touche voulue. {key} annule.",
    "Choose a key first.": "Choisissez d'abord une touche.",
    "Press {key} now to check that it arrives.":
        "Appuyez maintenant sur {key} pour vérifier qu'elle arrive.",
    "Received {name}. This key arrives.": "{name} reçue. Cette touche arrive.",
    "That was {name}; the hotkey is {key}. Press {key}.":
        "C'était {name}\u00a0; le raccourci est {key}. Appuyez sur {key}.",
    "Could not save the key: {error}": "Impossible d'enregistrer la touche\u00a0: {error}",
    "{name} is saved. Press it now to check that it arrives.":
        "{name} est enregistrée. Appuyez dessus maintenant pour vérifier qu'elle arrive.",
    '{problem} Setup, "Keyboard access", says what to do.':
        "{problem} Configuration, «\u00a0Accès au clavier\u00a0», explique quoi faire.",
    "No key was pressed. Try again.":
        "Aucune touche n'a été pressée. Réessayez.",
    'No key was pressed. Press "Test the key" to try again.':
        "Aucune touche n'a été pressée. Appuyez sur «\u00a0Tester la touche\u00a0» pour réessayer.",
    "python-evdev is not installed, so keys cannot be read":
        "python-evdev n'est pas installé, les touches ne peuvent donc pas être lues",
    "cannot list input devices ({error})":
        "impossible de lister les périphériques d'entrée ({error})",
    "no readable input device — is this account in the 'input' group?":
        "aucun périphérique d'entrée lisible — ce compte est-il dans le groupe «\u00a0input\u00a0»\u00a0?",
    "Game window not found (class {name}).":
        "Fenêtre du jeu introuvable (classe {name}).",

    # -- the overlay ---------------------------------------------------------
    "The overlay could not open its socket: {error}":
        "L'overlay n'a pas pu ouvrir son socket\u00a0: {error}",
    "The overlay reported: {message}": "L'overlay a signalé\u00a0: {message}",
    "The overlay helper could not be started ({program}): {error}":
        "L'assistant de l'overlay n'a pas pu être lancé ({program})\u00a0: {error}",
    "The overlay helper did not answer within {seconds} seconds.":
        "L'assistant de l'overlay n'a pas répondu en {seconds} secondes.",
    "The overlay helper stopped: {reason}": "L'assistant de l'overlay s'est arrêté\u00a0: {reason}",
    "The overlay helper stopped (exit code {code}).":
        "L'assistant de l'overlay s'est arrêté (code de sortie {code}).",
    "The overlay helper ended before it connected.":
        "L'assistant de l'overlay s'est terminé avant de se connecter.",
    "The overlay helper did not confirm in time.":
        "L'assistant de l'overlay n'a pas confirmé à temps.",

    # -- calibrating ---------------------------------------------------------
    "Click the picture, then fit with the keyboard: arrow keys move by 1 pixel (with Ctrl by 10), Shift + arrows change the size, Alt + Left/Right change the gap between the cards, Tab switches between the red card and the green name band (Ctrl + Tab leaves the picture). The three small windows below the picture show the card's corner, the gap and the band's corner at 4x.":
        "Cliquez sur l'image, puis ajustez au clavier\u00a0: les flèches déplacent de 1 pixel (avec Ctrl de 10), Maj + flèches changent la taille, Alt + Gauche/Droite changent l'écart entre les cartes, Tab bascule entre la carte rouge et la bande verte du nom (Ctrl + Tab quitte l'image). Les 3 petites fenêtres sous l'image montrent le coin de la carte, l'écart et le coin de la bande en 4x.",
    "Calibrate the reward regions": "Calibrer les zones de récompense",
    "Use the measured values": "Utiliser les valeurs mesurées",
    "Remove your own reward-row values from config.toml, so the values measured for the program apply again.":
        "Retirez vos propres valeurs de rangée de récompense de config.toml pour que les valeurs mesurées pour le programme s'appliquent de nouveau.",
    "Adjusting:": "Ajustement\u00a0:",
    "the red card": "la carte rouge",
    "the green name band": "la bande verte du nom",
    "Gap between cards:": "Écart entre cartes\u00a0:",
    "Cards on this screen:": "Cartes sur cet écran\u00a0:",
    "Capture the game window": "Capturer la fenêtre du jeu",
    "Load a screenshot...": "Charger une capture...",
    "Start from the current regions": "Partir des zones actuelles",
    "Put the red card, the gap and the green band where the regions in effect now lie, to fit them from there.":
        "Placer la carte rouge, l'écart et la bande verte là où se trouvent les zones en vigueur, pour les ajuster à partir de là.",
    "Read the names": "Lire les noms",
    "Crop the name regions out of this picture and read them, so the regions can be checked here rather than mid-mission.":
        "Découper les zones de nom de cette image et les lire, pour les vérifier ici plutôt qu'en pleine mission.",
    "Mark again": "Marquer à nouveau",
    "Save": "Enregistrer",
    "Close": "Fermer",
    "No picture yet.": "Pas encore d'image.",
    'A picture comes from a relic run: do one, press {key} on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "Une image vient d'une mission à reliques\u00a0: faites-en une, appuyez sur {key} à l'écran de récompense et revenez ici. Cette fenêtre propose alors cet écran avec «\u00a0Utiliser le dernier écran de récompense\u00a0».",
    'A picture comes from a relic run: do one, press your hotkey (see Setup) on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "Une image vient d'une mission à reliques\u00a0: faites-en une, appuyez sur votre raccourci (voir Configuration) à l'écran de récompense et revenez ici. Cette fenêtre propose alors cet écran avec «\u00a0Utiliser le dernier écran de récompense\u00a0».",
    'Or, with Warframe open on a reward screen, "Capture the game window"; or "Load a screenshot..." of the game window alone.':
        "Ou, avec Warframe ouvert sur un écran de récompense, «\u00a0Capturer la fenêtre du jeu\u00a0»\u00a0; ou «\u00a0Charger une capture...\u00a0» de la seule fenêtre du jeu.",
    "Calibrating is only needed when the names come out wrong. The default regions are measured for a 16:9 window.":
        "La calibration n'est nécessaire que si les noms sortent faux. Les zones par défaut sont mesurées pour une fenêtre 16:9.",
    "Use the last reward screen ({age})": "Utiliser le dernier écran de récompense ({age})",
    "it could not be read at all": "il n'a pas pu être lu du tout",
    "{recognised} of {total} names were recognised":
        "Noms reconnus\u00a0: {recognised} sur {total}",
    "The last reward screen the hotkey read ({age}; {how}). It is the whole game window, kept in memory only.":
        "Le dernier écran de récompense lu par le raccourci ({age}\u00a0; {how}). C'est toute la fenêtre du jeu, gardée en mémoire seulement.",
    "Game not found": "Jeu introuvable",
    "No window of class {name} is open.\n\nOpen Warframe on a reward screen, or load a screenshot instead.":
        "Aucune fenêtre de classe {name} n'est ouverte.\n\nOuvrez Warframe sur un écran de récompense, ou chargez plutôt une capture.",
    "Capture failed": "Échec de la capture",
    "The game window, captured just now.": "La fenêtre du jeu, capturée à l'instant.",
    "A screenshot of a reward screen": "Une capture d'un écran de récompense",
    "Images (*.png *.jpg *.jpeg *.bmp);;All files (*)":
        "Images (*.png *.jpg *.jpeg *.bmp);;Tous les fichiers (*)",
    "Image too large": "Image trop grande",
    "Not an image": "Pas une image",
    "Could not read {path}.": "Impossible de lire {path}.",
    "Loaded from {path}.": "Chargée depuis {path}.",
    "The game window is {window} and this picture is {picture}.":
        "La fenêtre du jeu fait {window} et cette image {picture}.",
    "This picture is {picture}, which is not the shape of a game window (the game is not running, so it cannot be compared with it).":
        "Cette image fait {picture}, ce qui n'a pas la forme d'une fenêtre de jeu (le jeu n'est pas lancé, la comparaison est donc impossible).",
    "{problem} The regions are measured as fractions of the game window, so the picture must show the game and nothing else — not the whole desktop, not a second monitor, not a window frame. Take the screenshot of the game window alone, or use the last reward screen instead.":
        "{problem} Les zones sont mesurées en fractions de la fenêtre du jeu\u00a0: l'image doit montrer le jeu et rien d'autre — pas tout le bureau, ni un second écran, ni un cadre de fenêtre. Capturez la seule fenêtre du jeu, ou utilisez plutôt le dernier écran de récompense.",
    "Mark the leftmost reward card": "Marquez la carte de récompense la plus à gauche",
    "Drag a box around the whole first reward on the left - artwork and name, without the coloured bar below it. The name band (green) and the other cards (orange) appear at once; then fit them with the keys.":
        "Tracez un cadre autour de toute la première récompense à gauche - image et nom, sans la barre colorée en dessous. La bande du nom (verte) et les autres cartes (orange) apparaissent aussitôt\u00a0; ajustez-les ensuite au clavier.",
    "Fit it, then save": "Ajustez, puis enregistrez",
    "{key}: yours {value}, measured {builtin}":
        "{key}\u00a0: la vôtre {value}, mesurée {builtin}",
    "The tool is using your own calibration from config.toml, not the measured values:\n{lines}":
        "Le programme utilise votre propre calibration de config.toml, pas les valeurs mesurées\u00a0:\n{lines}",
    "Use the measured values?": "Utiliser les valeurs mesurées\u00a0?",
    "These lines are removed from [regions.reward] in\n{path}:\n\n{lines}":
        "Ces lignes sont retirées de [regions.reward] dans\n{path}\u00a0:\n\n{lines}",
    "A tile width of {value} of the window is unusual. Four tiles should span roughly half the screen.":
        "Une largeur de case de {value} de la fenêtre est inhabituelle. 4 cases devraient couvrir environ la moitié de l'écran.",
    "The row would be centred at {value}, which is a long way off centre. Did the first box land on the leftmost tile?":
        "La rangée serait centrée à {value}, bien loin du centre. Le premier cadre est-il bien sur la case la plus à gauche\u00a0?",
    'The red frame is the first card, the orange ones the rest of the row, the green band is where the names are read (both lines of a wrapped name). Check the numbers below, then "Read the names" and save.':
        "Le cadre rouge est la première carte, les orange le reste de la rangée, la bande verte l'endroit où les noms sont lus (les 2 lignes d'un nom coupé). Vérifiez les chiffres ci-dessous, puis «\u00a0Lire les noms\u00a0» et enregistrez.",
    "card x {x}, y {y}, {w} x {h} px  ·  gap {gap} px  ·  name band y {band_y}, {band_height} px high  (picture {width} x {height})":
        "carte x {x}, y {y}, {w} x {h} px  ·  écart {gap} px  ·  bande du nom y {band_y}, hauteur {band_height} px  (image {width} x {height})",
    "Reading...": "Lecture...",
    "Could not read: {error}": "Lecture impossible\u00a0: {error}",
    "(nothing)": "(rien)",
    "{problem}\n\nSave these regions anyway?":
        "{problem}\n\nEnregistrer ces zones quand même\u00a0?",
    "Saved": "Enregistré",
    "The reward regions are written to config.toml and are in effect now. Press the hotkey on a reward screen to check them.":
        "Les zones de récompense sont écrites dans config.toml et actives dès maintenant. Appuyez sur le raccourci à un écran de récompense pour les vérifier.",

    # -- the Fissures page ---------------------------------------------------
    "What is open right now, and which relic on your shelf is worth taking into it.":
        "Ce qui est ouvert en ce moment, et quelle relique de votre stock vaut la peine d'y emmener.",
    "{hours} h {minutes}": "{hours} h {minutes}",
    "{minutes} min": "{minutes} min",
    "Every era": "Toutes les ères",
    "All boards": "Tous les tableaux",
    "Open now": "Ouvertes",
    "Open now — unavailable": "Ouvertes — indisponible",
    "Open now — nothing current": "Ouvertes — rien d'actuel",
    "The fissure board could not be read: {error}\n\nIt will be asked again in a couple of minutes. Everything else on this page comes from your own database and is unaffected.":
        "Impossible de lire le tableau des fissures\u00a0: {error}\n\nIl sera redemandé dans quelques minutes. Le reste de cette page vient de votre propre base et n'est pas touché.",
    "Reading the board…": "Lecture du tableau…",
    "No fissure is open right now.": "Aucune fissure n'est ouverte en ce moment.",
    "Era": "Ère",
    "Node": "Nœud",
    "Mission": "Mission",
    "Board": "Tableau",
    "Ends in": "Fin dans",
    "Normal": "Normal",
    "Steel Path": "Route de l'Acier",
    "Void Storms": "Tempêtes du Néant",
    "Takes a relic of any era": "Accepte une relique de n'importe quelle ère",
    "Short run — ten reactant and out": "Partie courte — 10 réactifs et c'est fini",
    "Refresh the board": "Actualiser le tableau",
    "The service caches for two minutes, so asking faster than that returns the same answer.":
        "Le service met en cache 2 minutes\u00a0: demander plus souvent donne la même réponse.",
    "Chance: how likely one opening gives you a part you still need. At Radiant: the same chance if the relic were refined to Radiant. Refining raises the chance of the rare part and lowers the common ones, so it helps only when what you need is the rare part.":
        "Chance\u00a0: probabilité qu'une ouverture donne une pièce qui vous manque. En Éclatante\u00a0: la même chance si la relique était raffinée en Éclatante. Le raffinement augmente la chance de la pièce rare et baisse les communes\u00a0; il n'aide donc que si c'est la pièce rare qu'il vous faut.",
    "Held": "Possédées",
    "Refinement": "Raffinement",
    "At Radiant": "En Éclatante",
    "What you want from it": "Ce que vous y cherchez",
    "Vaulted — no more of these will drop": "Au coffre — elle ne tombe plus",
    "How likely one opening gives a part you still need.":
        "Probabilité qu'une ouverture donne une pièce qui vous manque.",
    "The chance of a part you still need if this relic were refined to Radiant.":
        "Chance d'obtenir une pièce manquante si cette relique était raffinée en Éclatante.",
    "The rare part you want goes from {now} to {after}.":
        "La pièce rare voulue passe de {now} à {after}.",
    "+{count} more": "+{count} autres",
    "Click a relic to see everything it drops":
        "Cliquez sur une relique pour voir tout ce qu'elle donne",
    "no sources.fissures_url is configured": "sources.fissures_url n'est pas configuré",
    "{host} answered {code}": "{host} a répondu {code}",
    "{host} did not answer with JSON": "{host} n'a pas répondu en JSON",
    "the fissure list came back empty": "la liste des fissures est revenue vide",
    "warframestat.us is behind - its board still lists a fissure that ended {minutes} minutes ago, so the fissures opened since are missing from it":
        "warframestat.us est en retard - son tableau liste encore une fissure terminée il y a {minutes} minutes, les fissures ouvertes depuis y manquent donc",
    "warframestat.us is serving an expired board — its newest fissure ended {minutes} minutes ago":
        "warframestat.us sert un tableau périmé — sa fissure la plus récente s'est terminée il y a {minutes} minutes",

    # -- the Plan page -------------------------------------------------------
    "Ranked by vault status, then how close a set is, then ducats.":
        "Classé par statut du coffre, puis proximité du set complet, puis ducats.",
    "Click an item to see what it needs and what drops it":
        "Cliquez sur un objet pour voir ce qu'il demande et d'où cela tombe",
    "Nothing to plan yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.":
        "Rien à planifier\u00a0: les données du jeu ne sont pas téléchargées. Ouvrez Configuration (en bas à gauche) et appuyez sur «\u00a0Télécharger les données du jeu\u00a0».",
    "Nothing to plan yet. Record your inventory on the Import page, or add items by hand under Collection → Add and correct.":
        "Rien à planifier pour l'instant. Enregistrez votre inventaire sur la page Import, ou ajoutez des objets à la main sous Collection → Ajouter et corriger.",
    "Mastered — {mastered} of {total} tracked items":
        "Maîtrise — {mastered} sur {total} objets suivis",
    "Mastery is kept when an item is sold, so this counts what has been levelled rather than what is held. The farming sections below leave mastered sets out; the missing-pieces list keeps them, dimmed.":
        "La maîtrise reste quand un objet est vendu, ceci compte donc ce qui a été monté de rang plutôt que ce qui est possédé. Les sections de farm ci-dessous omettent les sets maîtrisés\u00a0; la liste des pièces manquantes les garde, grisés.",
    "Pieces you still need — {count}": "Pièces qui vous manquent — {count}",
    "Pieces you still need — {shown} of {count}": "Pièces qui vous manquent — {shown} sur {count}",
    'Every part missing from a set you have started. Sorted by how close the set is, so the top of the list is what finishes something. Sets whose mastery is already banked are dimmed and sort last at equal distance. Filters combine — two chips means both, so "Vaulted" plus "Finishes a set" is the short list worth acting on.':
        "Chaque pièce manquante d'un set commencé. Trié par proximité de l'achèvement\u00a0: le haut de la liste est ce qui termine quelque chose. Les sets dont la maîtrise est acquise sont grisés et classés derniers à distance égale. Les filtres se combinent — 2 puces signifient les 2, donc «\u00a0Au coffre\u00a0» plus «\u00a0Termine un set\u00a0» donne la courte liste à traiter.",
    "Every set you have started is complete.": "Tous les sets commencés sont complets.",
    "Filter by item or part name": "Filtrer par nom d'objet ou de pièce",
    "Finishes a set": "Termine un set",
    "Mastery still open": "Maîtrise à faire",
    "Vaulted": "Au coffre",
    "Mastery already banked": "Maîtrise acquise",
    "Everything": "Tout",
    "Part": "Pièce",
    "Set": "Set",
    "Need": "Manque",
    "Vault": "Coffre",
    "Relics held": "Reliques possédées",
    "available": "disponible",
    "Category": "Catégorie",
    "Pieces": "Pièces",
    "Built it?": "Fabriqué\u00a0?",
    "Built it": "Fabriqué",
    "Take the pieces off the shelf and put a copy in the arsenal.":
        "Retirer les pièces du stock et mettre un exemplaire dans l'arsenal.",
    "Click a set to see its pieces, or a heading to reorder them":
        "Cliquez sur un set pour voir ses pièces, ou sur un titre pour les trier",
    "No pieces of this set are recorded, so there is nothing for the foundry to take.":
        "Aucune pièce de ce set n'est enregistrée, la fonderie n'a donc rien à prendre.",
    "The foundry takes these:\n\n{listing}\n\n{name} goes into the arsenal. Mastery comes later — a fresh build is rank 0 and the profile import notices when it reaches 30.":
        "La fonderie prend ceci\u00a0:\n\n{listing}\n\n{name} va dans l'arsenal. La maîtrise viendra plus tard — un objet neuf est de rang 0 et l'import du profil le remarque quand il atteint 30.",

    # -- kept pictures and the grid measurement ------------------------------
    "No pictures yet": "Pas encore d'images",
    "{pictures}, {day}": "{pictures}, {day}",
    "{pictures}, {first} to {last}": "{pictures}, {first} à {last}",
    "{missing} of {columns} columns carried no readable text in the sampled row":
        "{missing} colonnes sur {columns} n'avaient aucun texte lisible dans la rangée examinée",
    "column pitch varied by {spread:.0f}px across frames — the recording may be scaled inconsistently":
        "le pas des colonnes a varié de {spread:.0f}px entre les images — l'enregistrement est peut-être mis à l'échelle de façon irrégulière",

    # -- settings, overlays, updates, profile and pictures ------------------
    "All files (*)": "Tous les fichiers (*)",
    "Dark": "Sombre",
    "Light": "Clair",
    "Reward overlay": "Overlay de récompense",
    "After you press the hotkey on the reward screen, the recommendation is drawn over the game itself: a frame and TAKE THIS on the card to take, and a few lines under the player names of every card (platinum price, ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick shows on it. It goes away with the reward screen, after 15 seconds at the latest. While it is shown, the desktop notification is not sent. The Rewards page stays as it is. The preview in this card shows the overlay in the chosen colours.":
        "Après l'appui sur le raccourci à l'écran de récompense, la recommandation est dessinée sur le jeu lui-même\u00a0: un cadre et À PRENDRE sur la carte à prendre, et quelques lignes sous les noms des joueurs de chaque carte (prix en Platinum, ducats, maîtrise, ce qui manque) sur leur propre fond. Cliquez dans le jeu sur la carte que vous prenez et une coche s'y affiche. Tout disparaît avec l'écran de récompense, au plus tard après 15 secondes. Tant qu'il est affiché, la notification de bureau n'est pas envoyée. La page Récompenses reste telle quelle. L'aperçu de cette carte montre l'overlay avec les couleurs choisies.",
    "Show the recommendation over the game": "Afficher la recommandation sur le jeu",
    "Count the card I click as my pick": "Compter la carte cliquée comme mon choix",
    "Count your own card (the leftmost) when you click none":
        "Compter votre propre carte (la plus à gauche) si vous n'en cliquez aucune",
    "If the reward screen closes and you clicked no card, you get the reward of your own relic, the leftmost card, and it is recorded (undo on the Rewards page). Switch this off if you choose with the keyboard or a controller: the tool sees no click then.":
        "Si l'écran des récompenses se ferme sans que vous ayez cliqué une carte, vous recevez la récompense de votre propre relique, la carte la plus à gauche, et elle est enregistrée (annulable sur la page Récompenses). Désactivez ceci si vous choisissez au clavier ou à la manette : l'outil ne voit alors aucun clic.",
    "While the overlay is up, left clicks in the game are read to see which card you click. A tick shows on it, the last card you click counts, and it is recorded when the overlay goes away (undo on the Rewards page). Nothing is sent to the game and nothing is stored but the card.":
        "Tant que l'overlay est affiché, les clics gauches dans le jeu sont lus pour voir quelle carte vous cliquez. Une coche s'y affiche, la dernière carte cliquée compte, et elle est enregistrée quand l'overlay disparaît (annulable sur la page Récompenses). Rien n'est envoyé au jeu et rien n'est gardé sauf la carte.",
    "Colours": "Couleurs",
    "Red frame, green text": "Cadre rouge, texte vert",
    "Orange frame, blue text (colour-blind safe)":
        "Cadre orange, texte bleu (adapté au daltonisme)",
    "Theme {name}": "Thème {name}",
    "Custom colours": "Couleurs personnalisées",
    "The colours of the overlay, as the preview shows them. With Custom colours every part has a field of its own. Applies the next time the overlay is drawn. The colour for the best value of a line is also used on the Rewards page.":
        "Les couleurs de l'overlay, telles que l'aperçu les montre. Avec les couleurs personnalisées, chaque élément a son propre champ. S'applique au prochain affichage de l'overlay. La couleur de la meilleure valeur d'une ligne sert aussi sur la page Récompenses.",
    "Frame of the card to take": "Cadre de la carte à prendre",
    "Best value of a line": "Meilleure valeur d'une ligne",
    "Best value of a line (also on the Rewards page)":
        "Meilleure valeur d'une ligne (aussi page Récompenses)",
    "Also the colour of the best values on the Rewards page.":
        "Aussi la couleur des meilleures valeurs sur la page Récompenses.",
    "Other lines": "Autres lignes",
    "Background of the lines": "Fond des lignes",
    "Tick on your pick": "Coche sur votre choix",
    "Preview with made-up cards, on a bright picture (left) and a dark one (right).":
        "Aperçu avec des cartes inventées, sur une image claire (à gauche) et une sombre (à droite).",
    "Example Prime Blueprint": "Exemple Prime (Schéma)",
    "Sample Prime Barrel": "Échantillon Prime - Canon",
    "Practice Prime Systems": "Essai Prime - Systèmes",
    "Test Prime Receiver": "Test Prime - Culasse",
    "Pick the colour in a dialog": "Choisir la couleur dans une fenêtre",
    "Show over the last reward screen": "Afficher sur le dernier écran",
    "Draws the last reading over the game window for 5 seconds, without checking that the reward screen is still up":
        "Dessine la dernière lecture sur la fenêtre du jeu pendant 5 secondes, sans vérifier que l'écran de récompense est toujours là",
    "Palette grid": "Grille de palette",
    "Lays a grid with the letters A to E and the numbers 1 to 18 over the colour palette in the Arsenal, so you can name a cell (for example B7) instead of counting. Put the palette on screen, press Start, then align the grid once; it stays where you lock it.":
        "Pose une grille avec les lettres A à E et les chiffres 1 à 18 sur la palette de couleurs de l'Arsenal, pour nommer une case (par exemple B7) au lieu de compter. Affichez la palette, appuyez sur Démarrer, puis alignez la grille 1 fois\u00a0; elle reste là où vous la verrouillez.",
    "While aligning: drag the grid with the left mouse button. Drag the yellow square at the bottom right, or hold Shift while dragging, to change its size. The arrow keys move it by 1 pixel, with Shift they change the size; hold Ctrl for 10 pixels. Enter or a double click locks it where it is, Esc takes back what you changed.":
        "Pendant l'alignement\u00a0: faites glisser la grille avec le bouton gauche. Faites glisser le carré jaune en bas à droite, ou maintenez Maj en glissant, pour changer sa taille. Les flèches la déplacent de 1 pixel, avec Maj elles changent la taille\u00a0; maintenez Ctrl pour 10 pixels. Entrée ou un double clic la verrouille sur place, Échap annule vos changements.",
    "Start": "Démarrer",
    "Stop": "Arrêter",
    "Unlock": "Déverrouiller",
    "Align the grid again": "Réaligner la grille",
    "Lock": "Verrouiller",
    "Keep the grid where it is; clicks go through again":
        "Garder la grille en place\u00a0; les clics la traversent de nouveau",
    "Reset position": "Réinitialiser la position",
    "Forget the stored position and align the grid anew":
        "Oublier la position enregistrée et réaligner la grille",
    "Cell names": "Noms des cases",
    "Write each cell's name into the cell": "Écrire le nom de chaque case dans la case",
    "Font size": "Taille de police",
    " pt": " pt",
    "Line opacity": "Opacité des lignes",
    "Could not save": "Enregistrement impossible",
    "Use a colour like {example}.": "Utilisez une couleur comme {example}.",
    "Hard to read on a light picture.": "Difficile à lire sur une image claire.",
    "Hard to read on the background of the lines.":
        "Difficile à lire sur le fond des lignes.",
    "Close to the colour of the other lines: the best value will not stand out.":
        "Proche de la couleur des autres lignes\u00a0: la meilleure valeur ne ressortira pas.",
    "Hard to read on the cards of the Rewards page.":
        "Difficile à lire sur les cartes de la page Récompenses.",
    "Best values in this colour are hard to read on the cards of the Rewards page.":
        "Les meilleures valeurs de cette couleur sont difficiles à lire sur les cartes de la page Récompenses.",
    "The reward screen is gone.": "L'écran de récompense a disparu.",
    "Time is up.": "Temps écoulé.",
    "Hidden.": "Masqué.",
    "Stopped.": "Arrêté.",
    "Not shown.": "Non affiché.",
    "The overlay could not be shown.": "L'overlay n'a pas pu être affiché.",
    "No reward screen has been read yet. Press the hotkey on one first.":
        "Aucun écran de récompense lu pour l'instant. Appuyez d'abord sur le raccourci sur l'un d'eux.",
    "Not shown": "Non affiché",
    "The last reading found nothing to show.":
        "La dernière lecture n'a rien trouvé à afficher.",
    "The game window was not found.": "La fenêtre du jeu est introuvable.",
    "Showing for 5 seconds.": "Affichage pendant 5 secondes.",
    "Aligning at {where}": "Alignement à {where}",
    "The position could not be stored: {error}":
        "La position n'a pas pu être enregistrée\u00a0: {error}",
    "Shown, locked at {where}": "Affichée, verrouillée à {where}",
    "Shown over the game.": "Affiché sur le jeu.",
    "Rewards page": "Page Récompenses",
    "unavailable: {error}": "indisponible\u00a0: {error}",
    "Log files: {folder} (one per week, the last {weeks} are kept)":
        "Fichiers journaux\u00a0: {folder} (1 par semaine, les {weeks} derniers sont gardés)",
    "Create report": "Créer un rapport",
    "Open reports folder": "Ouvrir le dossier des rapports",
    "Diagnostic reports: {folder} ({count} saved, the last {keep} are kept). One text file to pass on when something is wrong; nothing is sent.":
        "Rapports de diagnostic\u00a0: {folder} ({count} enregistrés, les {keep} derniers sont gardés). 1 fichier texte à transmettre quand quelque chose ne va pas\u00a0; rien n'est envoyé.",
    "Written: {name}": "Écrit\u00a0: {name}",
    "The report could not be written:\n{message}":
        "Le rapport n'a pas pu être écrit\u00a0:\n{message}",
    "Cannot create {folder}:\n{error}": "Impossible de créer {folder}\u00a0:\n{error}",
    "Reward regions: measured values": "Zones de récompense\u00a0: valeurs mesurées",
    "Reward regions: your own calibration in config.toml ({count} values)":
        "Zones de récompense\u00a0: votre calibration dans config.toml ({count} valeurs)",
    "Detection failed": "Échec de la détection",
    "Could not query X11 windows:\n{error}":
        "Impossible d'interroger les fenêtres X11\u00a0:\n{error}",
    "No viewable windows found.": "Aucune fenêtre visible trouvée.",
    "Not a key name": "Pas un nom de touche",
    "A piece your collection still needs": "Une pièce qui manque à votre collection",
    "Missing from a set you have not mastered yet, against a duplicate or a piece of a set you already mastered. Lines above this one weigh every reward, lines below it tell the two kinds apart as before.":
        "Manque à un set pas encore maîtrisé, face à un doublon ou une pièce d'un set déjà maîtrisé. Les lignes au-dessus pèsent toutes les récompenses, celles en dessous distinguent les 2 sortes comme avant.",
    "Hard to get any other way": "Difficile à obtenir autrement",
    "Few or no relics left that drop it, and you hold few or none.":
        'Peu de reliques, voire aucune, la donnent encore, et vous en avez peu ou pas.',
    "Taking it leaves the set with nothing missing.":
        "La prendre ne laisse plus rien manquer au set.",
    "How far the set already is": "Avancement du set",
    "More pieces of its set in hand beats fewer.":
        "Plus de pièces du set en main vaut mieux que moins.",
    "Item type": "Type d'objet",
    "Warframe, weapon and so on, by the numbers below.":
        "Warframe, arme, etc., selon les chiffres ci-dessous.",
    "Smaller set": "Set plus petit",
    "Fewer pieces to collect for the same progress.":
        "Moins de pièces à réunir pour le même avancement.",
    "Fewer relics drop it": "Moins de reliques la donnent",
    "Harder to come back for later.": "Plus difficile à retrouver plus tard.",
    "Rarer drop": "Butin plus rare",
    "Rare before uncommon before common.": "Rare avant inhabituel avant commun.",
    "More ducats": "Plus de ducats",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set (duplicates, pieces of a mastered set); above it for every reward.":
        "Sous «\u00a0Une pièce qui manque à votre collection\u00a0», seulement pour les récompenses qui n'ajoutent rien à un set (doublons, pièces d'un set maîtrisé)\u00a0; au-dessus, pour toutes les récompenses.",
    "More platinum": "Plus de Platinum",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set; above it for every reward. A price counts once it is known, so the recommendation can still change a moment after the reading. Needs \"Look up platinum prices for the reward screen\".":
        "Sous «\u00a0Une pièce qui manque à votre collection\u00a0», seulement pour les récompenses qui n'ajoutent rien à un set\u00a0; au-dessus, pour toutes. Un prix compte dès qu'il est connu, la recommandation peut donc encore changer un instant après la lecture. Nécessite «\u00a0Chercher les prix en Platinum pour l'écran de récompense\u00a0».",
    "Platinum prices": "Prix en Platinum",
    "Look up platinum prices for the reward screen":
        "Chercher les prix en Platinum pour l'écran de récompense",
    "Order of the recommendation": "Ordre de la recommandation",
    "When the Rewards page compares two options, the first line of this list that tells them apart decides. Line 1 matters most. Forma is always last.":
        "Quand la page Récompenses compare 2 options, la première ligne de cette liste qui les distingue décide. La ligne 1 compte le plus. Forma vient toujours en dernier.",
    "Matters more": "Compte plus",
    "Matters less": "Compte moins",
    "Item type: 1 comes first. The same number means the same weight. A type that is not listed counts as Anything else.":
        "Type d'objet\u00a0: 1 vient en premier. Le même nombre signifie le même poids. Un type absent de la liste compte comme Tout le reste.",
    "Anything else": "Tout le reste",
    "Reset to default": "Rétablir par défaut",
    "Quick missions": "Missions rapides",
    "The Fissures page marks these mission types in green: short runs, ten reactant and out. Void Storms never count as quick.":
        "La page Fissures marque ces types de mission en vert\u00a0: parties courtes, 10 réactifs et c'est fini. Les Tempêtes du Néant ne comptent jamais comme rapides.",
    "Delete my inventory...": "Supprimer mon inventaire...",
    "Delete everything...": "Tout supprimer...",
    "Delete your inventory?": "Supprimer votre inventaire\u00a0?",
    "Delete my inventory": "Supprimer mon inventaire",
    "Nothing deleted": "Rien supprimé",
    "The inventory could not be deleted:\n{error}":
        "L'inventaire n'a pas pu être supprimé\u00a0:\n{error}",
    "There was nothing to back up.": "Il n'y avait rien à sauvegarder.",
    "The backup is in the trash as {name}. To use it, drag it out of the trash into your home folder first.":
        "La sauvegarde est dans la corbeille sous le nom {name}. Pour l'utiliser, faites-la d'abord glisser de la corbeille vers votre dossier personnel.",
    "The trash was not available; the backup is at\n{path}":
        "La corbeille n'était pas disponible\u00a0; la sauvegarde est à\n{path}",
    "Inventory deleted": "Inventaire supprimé",
    "Update running": "Mise à jour en cours",
    "The game data is being updated. Wait until it has finished, then delete.":
        "Les données du jeu sont en cours de mise à jour. Attendez la fin, puis supprimez.",
    "Delete everything?": "Tout supprimer\u00a0?",
    "Delete everything": "Tout supprimer",
    "Not everything was deleted": "Tout n'a pas été supprimé",
    "{error}\n\nThe tracker starts again now with what is left.":
        "{error}\n\nLe programme redémarre maintenant avec ce qui reste.",
    "How the tracker looks, the game data behind the recommendations, how a reward screen is captured and what counts as a quick fissure. First-time steps are on the Setup page.":
        "L'apparence du programme, les données du jeu derrière les recommandations, la façon de capturer un écran de récompense et ce qui compte comme fissure rapide. Les premières étapes sont sur la page Configuration.",
    "{source}   ·   Version {number}   ·   {build}   ·   {time}":
        "{source}   ·   Version {number}   ·   {build}   ·   {time}",
    "What's new": "Nouveautés",
    "Appearance": "Apparence",
    "Capture": "Capture",
    "Reset": "Réinitialiser",
    "Theme": "Thème",
    "Text size": "Taille du texte",
    "{size} pt": "{size} pt",
    "Dismissed readings": "Lectures écartées",
    "Forget all": "Tout oublier",
    "Ask about these readings again on the next import.":
        "Redemander ces lectures au prochain import.",
    "The database could not be read — use Update now below to rebuild it.":
        "Impossible de lire la base de données — utilisez «\u00a0Actualiser maintenant\u00a0» ci-dessous pour la reconstruire.",
    "{count} reading(s) dismissed during past imports":
        "Lectures écartées lors des imports précédents\u00a0: {count}",
    "none yet": "aucune pour l'instant",
    "Dismissals cleared": "Lectures écartées effacées",
    "Forgot {count} dismissed reading(s). The next import will ask about them again.":
        "Lectures écartées oubliées\u00a0: {count}. Le prochain import les redemandera.",
    "config: {path}": "config\u00a0: {path}",
    "Reference data": "Données de référence",
    "Checking...": "Vérification...",
    "Update the reference data by itself, once a day":
        "Actualiser les données de référence automatiquement, 1 fois par jour",
    "Update now": "Actualiser maintenant",
    "Force re-download": "Forcer le retéléchargement",
    "Manifests unchanged ({count} in index) — nothing to download.":
        "Fichiers de jeu inchangés ({count} dans l'index) — rien à télécharger.",
    "Automatic (from the game's log)": "Automatique (d'après le journal du jeu)",
    "{language} (not tried on a real game)": "{language} (non essayé sur un vrai jeu)",
    "Game language": "Langue du jeu",
    "The game is set to": "Le jeu est réglé sur",
    "This decides how the reward screen is read and how its rewards are named, not the language of the tracker's own texts. It applies to the next reading. The names of another language come with the next game data update.":
        "Ceci décide comment l'écran de récompense est lu et comment ses récompenses sont nommées, pas la langue des textes du programme. S'applique à la prochaine lecture. Les noms d'une autre langue arrivent avec la prochaine mise à jour des données du jeu.",
    "Interface language": "Langue de l'interface",
    "The tracker is in": "Le programme est en",
    "Automatic (the system's language)": "Automatique (la langue du système)",
    "{language} (translated by machine, not proofread)":
        "{language} (traduction automatique, non relue)",
    "This decides the language of the tracker's own window, overlay and messages; the names of things in the game follow the game language below. It is read when the tracker starts.":
        "Ceci décide la langue de la fenêtre, de l'overlay et des messages du programme\u00a0; les noms des choses du jeu suivent la langue du jeu ci-dessous. Lu au démarrage du programme.",
    "Restart now": "Redémarrer",
    "After a restart the tracker is in {language}.":
        "Après un redémarrage, le programme sera en {language}.",
    "The game data is being updated. Wait until it has finished, then restart.":
        "Les données du jeu sont en cours de mise à jour. Attendez la fin, puis redémarrez.",
    "Restart the tracker?": "Redémarrer le programme\u00a0?",
    "What the Import page has read and not yet written is lost.":
        "Ce que la page Import a lu et pas encore écrit est perdu.",
    "Restart": "Redémarrer",
    "the answer is larger than {limit} bytes":
        "la réponse dépasse {limit} octets",
    "set by the variable {name}, which wins over the setting":
        "définie par la variable {name}, qui l'emporte sur le réglage",
    "chosen in Settings": "choisie dans Paramètres",
    "the system's language": "la langue du système",
    "default, the system's language is none the tracker has":
        "par défaut, la langue du système n'est pas proposée par le programme",
    "Downloading {count} manifest(s)...":
        "Téléchargement de fichiers de jeu ({count})...",
    "In use: {language}.": "Utilisée\u00a0: {language}.",
    "Program updates": "Mises à jour du programme",
    "Look for a new version of the tool by itself, once a day":
        "Chercher automatiquement une nouvelle version du programme, 1 fois par jour",
    "This asks GitHub, where the tool is published, for the number of the newest release - one request, nothing is sent about you, nothing is downloaded or installed. When there is a newer one, a notice with a link appears at the top of the window.":
        "Ceci demande à GitHub, où le programme est publié, le numéro de la version la plus récente - 1 requête, rien n'est envoyé sur vous, rien n'est téléchargé ni installé. S'il y en a une plus récente, un avis avec un lien apparaît en haut de la fenêtre.",
    "Check for updates": "Rechercher des mises à jour",
    "Could not start a check.": "Impossible de lancer la recherche.",
    "Version {version} is available (you have {current}). See the notice at the top of the window.":
        "La version {version} est disponible (vous avez la {current}). Voir l'avis en haut de la fenêtre.",
    "You are up to date: {version}.": "Vous êtes à jour\u00a0: {version}.",
    "Could not check: {message}.": "Vérification impossible\u00a0: {message}.",
    "Detect...": "Détecter...",
    "{language} NAMES NOT UPDATED: {error}":
        "NOMS EN {language} NON ACTUALISÉS\u00a0: {error}",
    "Calibrate reward regions...": "Calibrer les zones de récompense...",
    "One dragged box on a screenshot of a reward screen, and the Rewards page knows where to look — with a test that reads the names back before you trust it.":
        "1 cadre tracé sur la capture d'un écran de récompense, et la page Récompenses sait où regarder — avec un test qui relit les noms avant que vous vous y fiiez.",
    "Show the recommendation as a desktop notification":
        "Afficher la recommandation en notification de bureau",
    "Save capture settings": "Enregistrer les réglages de capture",
    "Building database...": "Construction de la base de données...",
    "Reward pictures": "Images des récompenses",
    "Keep a picture of every reward screen":
        "Garder une image de chaque écran de récompense",
    "Folder": "Dossier",
    "Choose folder...": "Choisir un dossier...",
    "Open folder": "Ouvrir le dossier",
    "never": "jamais",
    " days": " jours",
    "Applying vault status from DE's drop tables...":
        "Application du statut du coffre d'après les tables de butin de DE...",
    "One picture per reading, one folder per day, about 1.3 MB each at 4K. The pictures show the whole game window, so your squad's names are on them. Use them to look back at what was on the screen, or to measure the reading regions. Old day folders are moved to the trash when the program starts, but only those that hold nothing except these pictures.":
        "1 image par lecture, 1 dossier par jour, environ 1,3 MB chacune en 4K. Les images montrent toute la fenêtre du jeu\u00a0: les noms de votre escouade y figurent. Servez-vous-en pour revoir ce qui était à l'écran, ou pour mesurer les zones de lecture. Les anciens dossiers journaliers vont à la corbeille au démarrage du programme, mais seulement ceux qui ne contiennent que ces images.",
    "No folder chosen": "Aucun dossier choisi",
    "Folder for the reward pictures": "Dossier des images de récompense",
    "Could not open": "Ouverture impossible",
    "VAULT STATUS NOT UPDATED: {error}": "STATUT DU COFFRE NON ACTUALISÉ\u00a0: {error}",
    "No reference data yet, or it could not be read. Update now will fetch and rebuild it.":
        "Pas encore de données de référence, ou elles sont illisibles. «\u00a0Actualiser maintenant\u00a0» les récupère et les reconstruit.",
    "Reference data has never been downloaded. Click \"Update now\" to fetch the game's item and relic data before using the tool.":
        "Les données de référence n'ont jamais été téléchargées. Cliquez sur «\u00a0Actualiser maintenant\u00a0» pour récupérer les objets et reliques du jeu avant d'utiliser le programme.",
    "Last updated {stamp} — {age}. That is older than the configured {days}-day reminder; consider updating.":
        "Dernière mise à jour {stamp} — {age}. C'est plus ancien que le rappel réglé à {days} jours\u00a0; pensez à actualiser.",
    "  note: {note}": "  note\u00a0: {note}",
    "The line turns into a reminder after {days} days.":
        "La ligne devient un rappel après {days} jours.",
    "The tool updates it by itself once a day.":
        "Le programme les actualise lui-même 1 fois par jour.",
    "Last updated {stamp} — {age}.": "Dernière mise à jour {stamp} — {age}.",
    "No database built yet.": "Aucune base de données construite.",
    "automatic": "automatique",
    "button": "bouton",
    "forced re-download": "retéléchargement forcé",
    "Updates itself once a day, but only after the first download: that one is the button's.":
        "S'actualise 1 fois par jour, mais seulement après le premier téléchargement\u00a0: celui-là se fait avec le bouton.",
    "Updates itself once a day; the next check is due now.":
        "S'actualise 1 fois par jour\u00a0; la prochaine vérification est due maintenant.",
    "Updates itself once a day; the next check comes after {time}.":
        "S'actualise 1 fois par jour\u00a0; la prochaine vérification a lieu après {time}.",
    "Updating by itself is off.": "L'actualisation automatique est désactivée.",
    "Last run {time} ({how}): {detail}": "Dernière exécution {time} ({how})\u00a0: {detail}",
    "The automatic update of {time} failed: {detail}.":
        "L'actualisation automatique de {time} a échoué\u00a0: {detail}.",
    "It tries again after {time}.": "Nouvel essai après {time}.",
    "new": "nouveau",
    "OK": "OK",
    "Uncheck all": "Tout décocher",
    "Check all": "Tout cocher",
    "Mark as mastered": "Marquer comme maîtrisé",
    "Mastery from your profile": "Maîtrise d'après votre profil",
    "{added} new — {total} mastered in total":
        "{added} nouveaux — {total} maîtrisés au total",
    "Warframe’s profile records the affinity earned on every item the account has levelled, whether or not it is still owned — which is why this finds what a scan of the inventory cannot. The profile lists {total} item(s) at their rank cap. {already} of those are already marked here, so {added} would be added. {short} more have not reached their cap yet and are left alone.\n\nMastery cannot be un-set by a later scan, so it is worth a look before writing.":
        "Le profil Warframe enregistre l'affinité gagnée sur chaque objet que le compte a monté de rang, qu'il soit encore possédé ou non — c'est pourquoi il trouve ce qu'une analyse de l'inventaire ne peut pas. Le profil compte {total} objet(s) à leur rang maximum. {already} sont déjà marqués ici, donc {added} seraient ajoutés. {short} autres n'ont pas encore atteint leur maximum et sont laissés tels quels.\n\nUne analyse ultérieure ne peut pas retirer la maîtrise\u00a0: cela vaut un coup d'œil avant d'écrire.",
    "Item": "Objet",
    "Affinity earned": "Affinité gagnée",
    "{held} stored, {missing} still to fetch. They come from Warframe's own content host, one every tenth of a second, and only for things you hold — about {minutes} minute(s).":
        "{held} enregistrées, {missing} à récupérer. Elles viennent de l'hébergeur de contenu de Warframe, 10 par seconde, et seulement pour ce que vous possédez — environ {minutes} minute(s).",
    "{held} stored, nothing missing. Pictures are fetched only for things you did not hold before.":
        "{held} enregistrées, rien ne manque. Les images ne sont récupérées que pour ce que vous n'aviez pas avant.",
    "No pictures yet. Import an inventory first — pictures are fetched for what you hold, not for the whole game.":
        "Pas encore d'images. Importez d'abord un inventaire — les images sont récupérées pour ce que vous possédez, pas pour tout le jeu.",
    "Automatic fetching is off.": "La récupération automatique est désactivée.",
    "Next automatic run: after {time}, and after the next import":
        "Prochaine exécution automatique\u00a0: après {time}, et après le prochain import",
    "Fetching pictures...": "Récupération des images...",
    "Last run just now: {message}.": "Dernière exécution à l'instant\u00a0: {message}.",
    "Open the Inventory to see them.": "Ouvrez l'Inventaire pour les voir.",
    "after an import": "après un import",
    "reload": "actualiser",
    "Item pictures": "Images des objets",
    "Fetch missing pictures by themselves": "Récupérer automatiquement les images manquantes",
    "Fetch missing pictures now": "Récupérer les images manquantes",
    "Review...": "Vérifier...",
    "Find your id once: log in at warframe.com, press F12, open Storage (Firefox) or Application (Chrome), then Cookies, https://www.warframe.com, select the cookie \"user-info\" and copy \"user_id\" from its parsed value into the field above. If the server ever refuses the tool, copy the address, open it in your browser, save the page as a file and load it here.":
        "Trouvez votre identifiant 1 fois\u00a0: connectez-vous sur warframe.com, appuyez sur F12, ouvrez Storage (Firefox) ou Application (Chrome), puis Cookies, https://www.warframe.com, sélectionnez le cookie «\u00a0user-info\u00a0» et copiez «\u00a0user_id\u00a0» de sa valeur analysée dans le champ ci-dessus. Si le serveur refuse le programme, copiez l'adresse, ouvrez-la dans votre navigateur, enregistrez la page dans un fichier et chargez-le ici.",
    "Not fetched yet.": "Pas encore récupéré.",
    "no answer": "pas de réponse",
    "Last fetch {time} ({how}): {code} — {detail}":
        "Dernière récupération {time} ({how})\u00a0: {code} — {detail}",
    "Kept copy: {path}": "Copie conservée\u00a0: {path}",
    "Enter your account id to fetch automatically.":
        "Saisissez votre identifiant de compte pour la récupération automatique.",
    "Next automatic fetch: after {time}": "Prochaine récupération automatique\u00a0: après {time}",
    "{count} requests in the last 24 hours. Many requests in a short time have already made Warframe's server lock an address out of the game's login. Wait before fetching again.":
        "{count} requêtes dans les dernières 24 heures. Beaucoup de requêtes en peu de temps ont déjà conduit le serveur de Warframe à bloquer la connexion au jeu pour une adresse. Attendez avant de récupérer à nouveau.",
    "Fetching your profile...": "Récupération de votre profil...",
    "Enter a valid account id first (24 hex characters).":
        "Saisissez d'abord un identifiant valide (24 caractères hexadécimaux).",
    "Enter your account id first.": "Saisissez d'abord votre identifiant de compte.",
    "Address copied. Open it in a browser, save what it shows as a file, then load that file here.":
        "Adresse copiée. Ouvrez-la dans un navigateur, enregistrez ce qu'elle affiche dans un fichier, puis chargez ce fichier ici.",
    "The profile page you saved": "La page de profil enregistrée",
    "Profile data (*.json *.txt *.html);;All files (*)":
        "Données de profil (*.json *.txt *.html);;Tous les fichiers (*)",
    "{count} item(s) in the profile, nothing new — {already} already marked, {short} not yet at their rank cap.":
        "{count} objet(s) dans le profil, rien de nouveau — {already} déjà marqués, {short} pas encore au rang maximum.",
    "{done} of {total} tracked items are marked as mastered.":
        "{done} sur {total} objets suivis sont marqués comme maîtrisés.",
    "Mastery from your Warframe profile": "Maîtrise d'après votre profil Warframe",
    "Account id — 24 hex characters": "Identifiant de compte — 24 caractères hexadécimaux",
    "Copy address": "Copier l'adresse",
    "Load saved profile...": "Charger un profil enregistré...",
    "Fetch my profile once a day": "Récupérer mon profil 1 fois par jour",
    "Fetch my profile now": "Récupérer mon profil",
    "the result could not be recorded: {error}":
        "le résultat n'a pas pu être enregistré\u00a0: {error}",
    "the answer could not be recorded: {error}":
        "la réponse n'a pas pu être enregistrée\u00a0: {error}",
    "XTranslateCoordinates failed for window 0x{window}":
        "XTranslateCoordinates a échoué pour la fenêtre 0x{window}",
    "XQueryPointer failed": "XQueryPointer a échoué",
    "cannot open X display (is DISPLAY set?)":
        "impossible d'ouvrir l'affichage X (DISPLAY est-il défini\u00a0?)",
    "XGetImage failed for window 0x{window} at {x},{y} {width}x{height} (window is {full_width}x{full_height})":
        "XGetImage a échoué pour la fenêtre 0x{window} à {x},{y} {width}x{height} (la fenêtre fait {full_width}x{full_height})",
    "That backup is damaged: entry {position} of '{key}' is incomplete or has a value of the wrong kind.":
        "Cette sauvegarde est abîmée\u00a0: l'entrée {position} de '{key}' est incomplète ou contient une valeur du mauvais type.",
    "That backup is damaged: '{key}' holds something that is not a name.":
        "Cette sauvegarde est abîmée\u00a0: '{key}' contient quelque chose qui n'est pas un nom.",
    "Could not read that file: {error}": "Impossible de lire ce fichier\u00a0: {error}",
    "That file is not a backup written by this tool.":
        "Ce fichier n'est pas une sauvegarde écrite par ce programme.",
    "That file is larger than {size} MB, which no backup of this tool is.":
        "Ce fichier dépasse {size} MB, ce qu'aucune sauvegarde de ce programme ne fait.",
    "The database did not take the backup: {error}":
        "La base de données n'a pas accepté la sauvegarde\u00a0: {error}",
    "That backup is damaged: '{key}' is not a list.":
        "Cette sauvegarde est abîmée\u00a0: '{key}' n'est pas une liste.",
    "That JSON is not an inventory backup.": "Ce JSON n'est pas une sauvegarde d'inventaire.",
    "That backup is damaged: its format is not a number.":
        "Cette sauvegarde est abîmée\u00a0: son format n'est pas un nombre.",
    "That backup is format {version} and this build reads {format}. Update the tool rather than restoring it half-read.":
        "Cette sauvegarde est au format {version} et cette version lit le format {format}. Mettez le programme à jour plutôt que de la restaurer à moitié lue.",
    "{filename} not available — its names cannot be dismissed":
        "{filename} indisponible — ses noms ne peuvent pas être écartés",
    "items": "objets",
    "parts": "pièces",
    "relics": "reliques",
    "rewards": "récompenses",
    "textures": "textures",
    "{count} component blueprints registered as aliases of their component":
        "Schémas de composant enregistrés comme alias de leur composant\u00a0: {count}",
    "{count} items built from a single blueprint got that blueprint registered as their one part":
        "Objets construits à partir d'un seul schéma, enregistré comme leur unique pièce\u00a0: {count}",
    "{count} recipes produced an item with no resolvable name (e.g. {examples})":
        "Recettes produisant un objet sans nom résolvable\u00a0: {count} (p. ex. {examples})",
    "{count} non-set relic rewards added (Forma and friends — Forma alone drops from 2180 relics)":
        "Récompenses de relique hors set ajoutées\u00a0: {count} (Forma et consorts — Forma seul tombe de 2180 reliques)",
    "{count} reward targets did not resolve to a known part; most common: {examples}":
        "Récompenses ne correspondant à aucune pièce connue\u00a0: {count}\u00a0; les plus fréquentes\u00a0: {examples}",
    "{language} names: manifests unchanged.":
        "Noms en {language}\u00a0: fichiers de jeu inchangés.",
    "{language} names: downloading {count} manifest(s)...":
        "Noms en {language}\u00a0: téléchargement de fichiers de jeu ({count})...",
    "{count} fetched": "récupérés\u00a0: {count}",
    "{count} missing on the server": "manquants sur le serveur\u00a0: {count}",
    "{count} could not be read": "illisibles\u00a0: {count}",
    "{line}; stopped: {reason}": "{line}\u00a0; arrêt\u00a0: {reason}",
    "{line}; stopped by you": "{line}\u00a0; arrêté par vous",
    "updated": "actualisé",
    "manifests unchanged": "fichiers de jeu inchangés",
    "{count} manifest downloaded": "{count} fichier de jeu téléchargé",
    "{count} manifests downloaded": "{count} fichiers de jeu téléchargés",
    "{head}, vault status refreshed": "{head}, statut du coffre actualisé",
    "the page has no section {missing} - it is not the drop-table page this reads (sections found: {found})":
        "la page n'a pas de section {missing} - ce n'est pas la page des tables de butin attendue (sections trouvées\u00a0: {found})",
    "none": "aucune",
    "the {section} section lists no relic - its table layout has changed":
        "la section {section} ne liste aucune relique - sa structure de tableau a changé",
    "no reward table names a single relic - the table layout has changed or the page is incomplete":
        "aucune table de récompense ne nomme de relique - la structure a changé ou la page est incomplète",
    "the database holds no relics yet - run a full update first":
        "la base ne contient encore aucune relique - lancez d'abord une mise à jour complète",
    "none of the {count} relics the page drops is in the database (e.g. {examples})":
        "aucune des {count} reliques de la page n'est dans la base (p. ex. {examples})",
    "every one of the {count} relic names in the database would be available - that is not a drop table, refusing to write it":
        "les {count} noms de reliques de la base seraient tous disponibles - ce n'est pas une table de butin, écriture refusée",
    "{count} relic(s) drop according to the page but are not in the database yet - a full update loads them: {names}":
        "{count} relique(s) tombent selon la page mais ne sont pas encore dans la base - une mise à jour complète les charge\u00a0: {names}",
    "{count} dropping relic(s) have no contents table on the page: {names}":
        "{count} relique(s) qui tombent n'ont pas de table de contenu sur la page\u00a0: {names}",
    "{count} relic name(s) in the database appear nowhere on the page and count as vaulted":
        "{count} nom(s) de relique de la base n'apparaissent nulle part sur la page et comptent comme au coffre",
    "the page carries no 'Last Update' line; its date is unknown":
        "la page n'a pas de ligne 'Last Update'\u00a0; sa date est inconnue",
    "vault status left as it was (last refreshed {time} UTC)":
        "statut du coffre inchangé (dernière actualisation {time} UTC)",
    "vault status left as it was (never refreshed)":
        "statut du coffre inchangé (jamais actualisé)",
    "sources.droptables_url is not set in {path}":
        "sources.droptables_url n'est pas défini dans {path}",
    "there is no database at {path} yet - run a full update":
        "il n'y a pas encore de base de données à {path} - lancez une mise à jour complète",
    "download of {url} failed: {error}":
        "échec du téléchargement de {url}\u00a0: {error}",
    "the refused page is kept as {path}": "la page refusée est conservée en tant que {path}",
    "the refused page ({size} bytes) is too large to be kept":
        "la page refusée ({size} octets) est trop grande pour être conservée",
    "drop tables kept at {path} (page dated {date})":
        "tables de butin conservées à {path} (page du {date})",
    "drop tables kept at {path}": "tables de butin conservées à {path}",
    "the system's language, {why}": "la langue du système, {why}",
    "default, {why}": "par défaut, {why}",
    "set in Settings": "réglée dans Paramètres",
    "the game log cannot be read": "le journal du jeu est illisible",
    "the game log names no language": "le journal du jeu ne nomme aucune langue",
    "default, the game log names {code}, which the tracker does not know":
        "par défaut, le journal du jeu nomme {code}, que le programme ne connaît pas",
    "from the game log": "d'après le journal du jeu",
    "ENGLISH": "ANGLAIS",
    "GERMAN": "ALLEMAND",
    "FRENCH": "FRANÇAIS",
    "SPANISH": "ESPAGNOL",
    "ITALIAN": "ITALIEN",
    "PORTUGUESE": "PORTUGAIS",
    "POLISH": "POLONAIS",
    "TURKISH": "TURC",
    "no OCR backend: 'tesseract' is missing ({hint})":
        "pas de moteur OCR\u00a0: «\u00a0tesseract\u00a0» est absent ({hint})",
    "no OCR backend: install 'tesseract' and 'tesseract-data-eng', optionally 'tesserocr' for the faster in-process API":
        "pas de moteur OCR\u00a0: installez «\u00a0tesseract\u00a0» et «\u00a0tesseract-data-eng\u00a0», et en option «\u00a0tesserocr\u00a0» pour l'API intégrée plus rapide",
    "no answer recorded": "aucune réponse enregistrée",
    "the server's copy is no newer than the one kept (from {time} UTC)":
        "la copie du serveur n'est pas plus récente que celle conservée (du {time} UTC)",
    "HTTP 200, but {reason}": "HTTP 200, mais {reason}",
    "HTTP 200, but could not save it: {error}":
        "HTTP 200, mais impossible de l'enregistrer\u00a0: {error}",
    "nothing new — {already} already marked, {short} not yet at their rank cap":
        "rien de nouveau — {already} déjà marqués, {short} pas encore au rang maximum",
    "{count} item(s) reached their rank cap — review them before they are marked":
        "{count} objet(s) au rang maximum — vérifiez-les avant qu'ils soient marqués",
    "{count} newly mastered: {names}": "Nouvellement maîtrisés\u00a0: {count} — {names}",
    "{names} (+{more} more)": "{names} (+{more} autres)",
    "{message}; server copy from {time} UTC":
        "{message}\u00a0; copie du serveur du {time} UTC",
    "That file is larger than {size} MB, which a profile is not.":
        "Ce fichier dépasse {size} MB, ce qu'un profil ne fait pas.",
    "That file is not the profile JSON.": "Ce fichier n'est pas le JSON du profil.",
    "That file": "Ce fichier",
    "The answer": "La réponse",
    "{source} is empty. The profile address answers with nothing when given a player name instead of an account id — check the id.":
        "{source} est vide. L'adresse du profil ne répond rien si on lui donne un nom de joueur au lieu d'un identifiant de compte — vérifiez l'identifiant.",
    "{source} is not the profile JSON. Open the address in a browser and save the page it shows, not a screenshot of it.":
        "{source} n'est pas le JSON du profil. Ouvrez l'adresse dans un navigateur et enregistrez la page affichée, pas une capture d'écran.",
    "{source} has no XPInfo section. It may be a different Warframe endpoint, or the profile may be private.":
        "{source} n'a pas de section XPInfo. C'est peut-être un autre point d'accès de Warframe, ou le profil est privé.",
    "The profile carries no levelling history.":
        "Le profil ne contient aucun historique de montée en rang.",
    "no release is published yet": "aucune version n'est encore publiée",
    "version {version} is available": "la version {version} est disponible",
    "up to date (latest release {version})":
        "à jour (dernière version {version})",
    "the answer is not JSON": "la réponse n'est pas du JSON",
    "the answer is not a release": "la réponse n'est pas une version",
    "the release has no version number as its tag":
        "la version n'a pas de numéro comme étiquette",
    "the release has no web address of this project":
        "la version n'a pas d'adresse web de ce projet",
    "unknown": "inconnu",
    "Your parts, items, relics, mods, arcanes and mastery, with the import history and the dismissed readings. Settings, game data, prices and the riven history stay. A backup goes to the trash first, then the tracker starts again.":
        "Vos pièces, objets, reliques, Mods, Arcanes et maîtrise, avec l'historique des imports et les lectures écartées. Les réglages, les données du jeu, les prix et l'historique des Rivens restent. Une sauvegarde va d'abord à la corbeille, puis le programme redémarre.",
    "The inventory as above, the settings, the downloaded game data, the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the tracker starts again as on its first launch.":
        "L'inventaire ci-dessus, les réglages, les données du jeu téléchargées, le profil enregistré, les fichiers journaux, les rapports de diagnostic, les prix et l'historique des Rivens. Les fichiers vont à la corbeille et le programme redémarre comme au premier lancement.",
    "This deletes your inventory and mastery, the import history, all settings (hotkey, reward regions, theme), the downloaded game data, the saved profile, the log files, the diagnostic reports, the prices and the riven history. The riven history cannot be downloaded again: the source only offers the current week.\n\nThe files go to the trash. Recordings and screenshots in your own folders stay, and so does the program itself.\n\nThe tracker then starts again as on its first launch.":
        "Ceci supprime votre inventaire et votre maîtrise, l'historique des imports, tous les réglages (raccourci, zones de récompense, thème), les données du jeu téléchargées, le profil enregistré, les fichiers journaux, les rapports de diagnostic, les prix et l'historique des Rivens. L'historique des Rivens ne peut pas être retéléchargé\u00a0: la source ne propose que la semaine en cours.\n\nLes fichiers vont à la corbeille. Les enregistrements et captures dans vos propres dossiers restent, tout comme le programme.\n\nLe programme redémarre ensuite comme au premier lancement.",
    "Warframes": "Warframes",
    "Primary": "Principale",
    "Secondary": "Secondaire",
    "Melee": "Mêlée",
    "Archwing": "Archwing",
    "Archgun": "Arch-Fusil",
    "Archmelee": "Arch-Mêlée",
    "Necramech": "Necramech",
    "Companion": "Compagnon",
    "Companion Weapon": "Arme de compagnon",
    "Beast": "Bête",
    # Import and inventory
    "accepted by the scan at {score} — Enter confirms, pick another only if the reading says otherwise":
        "accepté par l'analyse à {score} — Entrée confirme, choisissez autre chose seulement si la lecture dit le contraire",
    "{name} is already recognised on another tile — a second one is usually a skin named after it":
        "{name} est déjà reconnu sur une autre case — une deuxième est d'habitude un skin nommé d'après lui",
    "several names fit this reading equally well":
        "plusieurs noms correspondent aussi bien à cette lecture",
    "the reading is too damaged to be sure":
        "la lecture est trop abîmée pour être sûre",
    "Record":
        "Enregistrer",
    "Record one inventory tab at a time, scrolling slowly from top to bottom, or take a screenshot of each screen (on KDE Spectacle does both; the guide has the keys). The tabs to record are Warframes, Weapons, Companions (tick ONLY SELLABLE there), Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. Leave out the tab that shows everything: most of it is not tracked, and what resembles a tracked name there becomes a question in the review. Put the files of one import in a folder of their own. A tile seen several times is read several times, and the repetition corrects the reading.":
        "Enregistrez 1 onglet de l'inventaire à la fois, en faisant défiler lentement de haut en bas, ou prenez une capture de chaque écran (sous KDE, Spectacle fait les 2\u00a0; le guide donne les touches). Les onglets à enregistrer sont Warframes, Weapons, Companions (cochez-y ONLY SELLABLE), Prime Parts, Vehicles, Archwing Weapons, Necramechs et Relics. Laissez de côté l'onglet qui montre tout\u00a0: la plupart n'est pas suivie, et ce qui ressemble à un nom suivi devient une question à la vérification. Mettez les fichiers d'un import dans leur propre dossier. Une case vue plusieurs fois est lue plusieurs fois, et la répétition corrige la lecture.",
    "Scan":
        "Analyser",
    "Reading a 4K recording takes a few minutes. Progress and a time estimate are shown throughout, and it can be cancelled without losing what was already read.":
        "Lire un enregistrement 4K prend quelques minutes. La progression et une estimation du temps sont affichées, et vous pouvez annuler sans perdre ce qui a déjà été lu.",
    "Review":
        "Vérifier",
    "Uncertain readings are shown beside a picture of the tile they came from, grouped so each distinct reading is one decision rather than one per tile.":
        "Les lectures incertaines sont affichées à côté de l'image de leur case, groupées pour que chaque lecture distincte soit 1 décision et non 1 par case.",
    "Nothing reaches the database until this step. The final table lists every change against what is currently recorded, and each row can be unticked.":
        "Rien n'atteint la base avant cette étape. Le tableau final liste chaque changement par rapport à ce qui est enregistré, et chaque ligne peut être décochée.",
    "Choose recording...":
        "Choisir un enregistrement...",
    "Every recording and screenshot in the folder, read as one import. One capture per category keeps cosmetics out of the scan, and cosmetics read as the Warframe they belong to are most of what ends up in the review queue.":
        "Chaque enregistrement et capture du dossier, lus comme 1 import. Une capture par catégorie laisse les cosmétiques hors de l'analyse\u00a0; les cosmétiques lus comme la Warframe à laquelle ils appartiennent forment l'essentiel de la file de vérification.",
    "No file selected.":
        "Aucun fichier choisi.",
    "Start scan":
        "Lancer l'analyse",
    "No recording has been applied yet — the inventory is empty or hand-entered.":
        "Aucun enregistrement appliqué pour l'instant — l'inventaire est vide ou saisi à la main.",
    "Currently recorded from a recording: {parts} part(s) across {kinds} kind(s), {items} built item(s). Applying a new scan replaces these — a recording is a photo of the current state, not an addition to it.":
        "Actuellement enregistré d'après un enregistrement — pièces\u00a0: {parts}, sortes\u00a0: {kinds}, objets fabriqués\u00a0: {items}. Appliquer une nouvelle analyse les remplace — un enregistrement est une photo de l'état actuel, pas un ajout.",
    "These were read by an older version of the reader (revision {stored}, now {current}). Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Lus par une ancienne version du lecteur (révision {stored}, actuelle {current}). Les quantités empilées surtout étaient fausses à peu près aussi souvent que justes avant l'actuelle. Une nouvelle analyse les remplace.",
    "These were read by an older version of the reader. Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Lus par une ancienne version du lecteur. Les quantités empilées surtout étaient fausses à peu près aussi souvent que justes avant l'actuelle. Une nouvelle analyse les remplace.",
    "Choose inventory recording":
        "Choisir l'enregistrement d'inventaire",
    "Video files (*.mp4 *.mkv *.webm *.mov *.avi);;All files (*)":
        "Fichiers vidéo (*.mp4 *.mkv *.webm *.mov *.avi);;Tous les fichiers (*)",
    "Choose a folder of captures":
        "Choisir un dossier de captures",
    "Nothing to read":
        "Rien à lire",
    "That folder holds no recordings or screenshots.\n\nLooked for: {suffixes}":
        "Ce dossier ne contient ni enregistrements ni captures.\n\nCherché\u00a0: {suffixes}",
    "Scanning...":
        "Analyse...",
    "estimating…":
        "estimation…",
    "Cancel scan":
        "Annuler l'analyse",
    "There are no item names to match tiles against, so this scan would read every tile and recognise none of them.\n\nOpen Setup, press Download game data, then scan.":
        "Il n'y a pas de noms d'objets à comparer aux cases\u00a0: cette analyse lirait toutes les cases sans en reconnaître aucune.\n\nOuvrez Configuration, appuyez sur «\u00a0Télécharger les données du jeu\u00a0», puis analysez.",
    "This game language cannot be read yet":
        "Cette langue de jeu n'est pas encore lisible",
    "The game is set to {language}, and a recording of it cannot be read here yet:\n\n{problem}.":
        "Le jeu est réglé sur {language}, et un enregistrement ne peut pas encore y être lu ici\u00a0:\n\n{problem}.",
    "Scanning {path}":
        "Analyse de {path}",
    "{stage} — estimating…":
        "{stage} — estimation…",
    "{stage} — about {minutes} min left":
        "{stage} — encore environ {minutes} min",
    "{stage} — about {seconds} s left":
        "{stage} — encore environ {seconds} s",
    "Cancelling…":
        "Annulation…",
    "stopping — the frame being read has to finish first":
        "arrêt en cours — l'image en lecture doit d'abord finir",
    "Scan failed":
        "Échec de l'analyse",
    "Could not open the review":
        "Impossible d'ouvrir la vérification",
    "The scan finished but preparing the review failed:\n\n{error}\n\nThe scan itself is not lost — nothing has been written, and running it again after the fault is fixed will not cost anything else.":
        "L'analyse est terminée mais la préparation de la vérification a échoué\u00a0:\n\n{error}\n\nL'analyse n'est pas perdue — rien n'a été écrit, et la relancer après correction ne coûte rien d'autre.",
    "No grid found":
        "Aucune grille trouvée",
    "Needs review":
        "À vérifier",
    "Accepted":
        "Acceptés",
    "Search a reading or a name":
        "Chercher une lecture ou un nom",
    "Narrow the list to rows whose reading, answer or reason contains this text. The filter above still applies.":
        "Réduit la liste aux lignes dont la lecture, la réponse ou le motif contient ce texte. Le filtre ci-dessus reste actif.",
    "↑↓ move  ·  Shift+↑↓ next/previous question  ·  Num 1-6 pick  ·  Num 0 ignore  ·  Num +/- or Ctrl+↑↓ count  ·  Enter next  ·  Esc back  ·  M type a name  ·  Space keep/drop  ·  click a tile to see where it came from":
        "↑↓ naviguer  ·  Maj+↑↓ question suivante/précédente  ·  Num 1-6 choisir  ·  Num 0 ignorer  ·  Num +/- ou Ctrl+↑↓ quantité  ·  Entrée suivant  ·  Échap retour  ·  M saisir un nom  ·  Espace garder/retirer  ·  clic sur une case\u00a0: sa provenance",
    "Discard import":
        "Abandonner l'import",
    "Throw this scan away. Nothing has been written yet.":
        "Jeter cette analyse. Rien n'a encore été écrit.",
    "Next question  (Enter)":
        "Question suivante  (Entrée)",
    "Finish review":
        "Terminer la vérification",
    "No tile in the recording could be read. Check that the capture shows the inventory screen and that the names are legible in it.":
        "Aucune case de l'enregistrement n'a pu être lue. Vérifiez que la capture montre l'écran d'inventaire et que les noms y sont lisibles.",
    "Nothing was recognised. {reason}":
        "Rien n'a été reconnu. {reason}",
    "{sure} tile(s) read without a question, {asked} across {readings} reading(s) to answer. Every tile is in this list.":
        "Cases lues sans question\u00a0: {sure}\u00a0; questions à traiter\u00a0: {asked}, pour {readings} lecture(s). Toutes les cases sont dans cette liste.",
    "ignored":
        "ignoré",
    "{left} question(s) left  ·  {rows} row(s) shown":
        "Questions restantes\u00a0: {left}  ·  lignes affichées\u00a0: {rows}",
    "Every question answered  ·  {rows} row(s) shown":
        "Toutes les questions ont une réponse  ·  lignes affichées\u00a0: {rows}",
    "Choose again":
        "Choisir à nouveau",
    "Review anyway":
        "Vérifier quand même",
    "Discard this import?":
        "Abandonner cet import\u00a0?",
    "The scan and every decision made in the review will be thrown away. Nothing has been written to the database.":
        "L'analyse et toutes les décisions prises à la vérification seront jetées. Rien n'a été écrit dans la base.",
    "Unreviewed readings":
        "Lectures non vérifiées",
    "This capture showed the following counts. Applying replaces the recorded count for each checked row with what was seen.":
        "Cette capture a montré les quantités suivantes. Appliquer remplace la quantité enregistrée de chaque ligne cochée par ce qui a été vu.",
    "Apply":
        "Appliquer",
    "Kind":
        "Type",
    "Name":
        "Nom",
    "Currently recorded":
        "Enregistré",
    "Write this":
        "Écrire",
    "Write to database":
        "Écrire dans la base",
    "Some typed names matched nothing":
        "Des noms saisis ne correspondent à rien",
    "These were typed by hand but do not match anything in the database, so they cannot be written:\n\n  {names}\n\nGo back and correct them, or leave them — everything else on this page is unaffected.":
        "Ces noms ont été saisis à la main mais ne correspondent à rien dans la base\u00a0; ils ne peuvent donc pas être écrits\u00a0:\n\n  {names}\n\nRevenez les corriger, ou laissez-les — le reste de cette page n'est pas concerné.",
    "{kind}, gone?{source}":
        "{kind}, disparu\u00a0?{source}",
    "{kind}, built":
        "{kind}, fabriqué",
    "not mastered":
        "non maîtrisé",
    "rank 30 seen":
        "rang 30 vu",
    "Type a different number if the scan miscounted.":
        "Saisissez un autre nombre si l'analyse s'est trompée.",
    "{lowered} row(s) at the top would write 0 or less than is recorded ({gone} gone?, {built} built). Look at those first.":
        "{lowered} ligne(s) en haut écriraient 0 ou moins que l'enregistré (disparus\u00a0?\u00a0: {gone}, fabriqués\u00a0: {built}). Regardez-les d'abord.",
    "Rows marked \"gone?\" were recorded before and are absent from this capture. They are proposed as 0 and left unchecked: absence is weaker evidence than presence, since a category you did not capture looks exactly like one you sold. A part being built in the foundry is missing from every capture too: if you know it is there, leave the row unchecked. Rows from your own hand entries or relic picks are marked.":
        "Les lignes marquées «\u00a0disparu\u00a0?\u00a0» étaient enregistrées et sont absentes de cette capture. Elles sont proposées à 0 et laissées décochées\u00a0: l'absence prouve moins que la présence, car une catégorie non capturée ressemble à une catégorie vendue. Une pièce en fabrication à la fonderie manque aussi à toute capture\u00a0: si vous savez qu'elle y est, laissez la ligne décochée. Les lignes venant de vos saisies ou de vos choix de relique sont marquées.",
    " (by hand)":
        " (à la main)",
    " (picked)":
        " (choisi)",
    " (test)":
        " (test)",
    " (profile)":
        " (profil)",
    "{category} parts":
        "pièces {category}",
    "built {category} items":
        "objets fabriqués {category}",
    "Too few tiles to judge: {groups}. Nothing there is proposed as gone.":
        "Trop peu de cases pour juger\u00a0: {groups}. Rien n'y est proposé comme disparu.",
    "{missing} of {total} recorded {group} are absent from this capture. If the recording did not reach the end of the tab, leave them unticked.":
        "Absents de cette capture — {group}\u00a0: {missing} sur {total}. Si l'enregistrement n'a pas atteint la fin de l'onglet, laissez-les décochés.",
    "{missing} of {total} recorded {group} ({share}) are absent from this capture — too many to be sales, so they are left alone. Capture that tab again if they really are gone.":
        "Absents de cette capture — {group}\u00a0: {missing} sur {total} ({share}), trop pour des ventes, ils sont donc laissés tels quels. Capturez de nouveau cet onglet s'ils ont vraiment disparu.",
    "Import applied":
        "Import appliqué",
    "Wrote {written} record(s), {moved} of them a change.\n\nRecorded as import #{journal}. The Import page lists it with what it moved, and can take it back.":
        "Enregistrements écrits\u00a0: {written}, dont modifiés\u00a0: {moved}.\n\nNoté comme import #{journal}. La page Import le liste avec ce qu'il a changé et peut l'annuler.",
    "set mastered":
        "set maîtrisé",
    "Its recipe asks for {needed}, but the set is built and nothing else is built from it":
        "Sa recette en demande {needed}, mais le set est fabriqué et rien d'autre n'en est fabriqué",
    "Its recipe asks for {needed}, but the set is mastered and nothing else is built from it":
        "Sa recette en demande {needed}, mais le set est maîtrisé et rien d'autre n'en est fabriqué",
    "Its recipe asks for {needed}":
        "Sa recette en demande {needed}",
    "Inventory":
        "Inventaire",
    "Progress":
        "Progression",
    "Duplicates":
        "Doublons",
    "Add and correct":
        "Ajouter et corriger",
    "Nothing tracked has parts or a finished copy recorded yet. Use Collection → Add and correct, or import a recording on the Import page.":
        "Aucune pièce ni exemplaire fini d'un objet suivi n'est encore enregistré. Utilisez Collection → Ajouter et corriger, ou importez un enregistrement sur la page Import.",
    "Parts held":
        "Pièces possédées",
    "Built":
        "Fabriqués",
    "Double-click a row to see what the set still needs, or click a heading to reorder the list.":
        "Double-cliquez sur une ligne pour voir ce qui manque au set, ou sur un titre pour trier la liste.",
    "These numbers were read by an older version":
        "Ces chiffres ont été lus par une ancienne version",
    "Stack counts in particular: a fixed piece of tile artwork used to be read as a count on things that do not stack, so a Warframe can appear here four times over. Re-import the recording to replace them — nothing else needs doing.":
        "Surtout les quantités empilées\u00a0: un motif fixe de la case était lu comme une quantité sur des objets qui ne s'empilent pas, si bien qu'une Warframe peut apparaître ici 4 fois. Réimportez l'enregistrement pour les remplacer — rien d'autre à faire.",
    "sets complete":
        "sets complets",
    "sets partial":
        "sets partiels",
    "copies built":
        "exemplaires fabriqués",
    "items touched":
        "objets concernés",
    "Nothing recorded yet":
        "Rien d'enregistré pour l'instant",
    "The inventory only knows what you tell it. The game shows what is in your pockets and never what you have already built, so a part you spent looks the same as one you never had. There are two ways to fill it in:\n\n1. Add entries by hand under Collection → Add and correct — quick for a handful of items you already know you have or have built.\n\n2. Record a screen capture of your inventory and read it in on the Import page — the way to capture everything at once, including duplicates and quantities.\n\nAn empty list here is not a bug: it means nothing has been recorded, not that you own nothing.":
        "L'inventaire ne sait que ce que vous lui dites. Le jeu montre ce que vous avez en poche et jamais ce que vous avez déjà fabriqué\u00a0: une pièce dépensée ressemble à une pièce jamais obtenue. 2 façons de le remplir\u00a0:\n\n1. Ajouter des entrées à la main sous Collection → Ajouter et corriger — rapide pour quelques objets que vous savez posséder ou avoir fabriqués.\n\n2. Enregistrer une capture de votre inventaire et la lire sur la page Import — le moyen de tout saisir d'un coup, doublons et quantités compris.\n\nUne liste vide ici n'est pas un bug\u00a0: cela veut dire que rien n'est enregistré, pas que vous ne possédez rien.",
    "Parts free to trade — extras worth ducats":
        "Pièces libres à l'échange — surplus qui valent des ducats",
    "Duplicate built items — check before you sell":
        "Objets fabriqués en double — vérifiez avant de vendre",
    "No part is held beyond what its set needs.":
        "Aucune pièce n'est possédée au-delà du besoin de son set.",
    "You have":
        "Vous avez",
    "Kept back":
        "Gardés",
    "Spare":
        "En trop",
    "Why":
        "Pourquoi",
    "Ducats each":
        "Ducats l'unité",
    "Sellable value":
        "Valeur vendable",
    "No duplicate built items recorded yet.":
        "Aucun objet fabriqué en double enregistré.",
    "{name} (needs {needed}x)":
        "{name} (en demande {needed}x)",
    "still needed for {names} — do not sell blindly":
        "encore nécessaire pour {names} — ne vendez pas à l'aveugle",
    "not needed elsewhere — safe ducat fodder":
        "pas nécessaire ailleurs — bon à échanger en ducats sans risque",
    "Verdict":
        "Verdict",
    "Add or update an entry":
        "Ajouter ou modifier une entrée",
    "Name, e.g. {part} or {relic}": "Nom, p. ex. {part} ou {relic}",
    "How many you hold in total, not how many to add":
        "Combien vous en avez au total, pas combien ajouter",
    "How many you hold at this rank, not how many to add":
        "Combien vous en avez à ce rang, pas combien ajouter",
    "Save as:":
        "Enregistrer comme\u00a0:",
    "Choose...":
        "Choisir...",
    "Built item":
        "Objet fabriqué",
    "Type a part, a finished item or a relic; the form works out which. The number is the new total, not an addition: found a third Lith Q3 and holding two, enter 3. A count of 0 removes the entry. Built items are worth entering: the game cannot show you what you have already spent parts on. A relic without a refinement in brackets is taken as {intact} — write it as it reads on the tile, e.g. {relic}.":
        "Saisissez une pièce, un objet fini ou une relique\u00a0; le formulaire devine lequel. Le nombre est le nouveau total, pas un ajout\u00a0: si vous trouvez un 3e Lith Q3 et en aviez 2, saisissez 3. 0 supprime l'entrée. Il vaut la peine de saisir les objets fabriqués\u00a0: le jeu ne peut pas vous montrer ce pour quoi vous avez déjà dépensé des pièces. Une relique sans raffinement entre crochets est comptée comme {intact} — écrivez-la comme sur la case, p. ex. {relic}.",
    "Mastery":
        "Maîtrise",
    "Item, e.g. Rhino Prime":
        "Objet, p. ex. Rhino Prime",
    "Mastery is kept when an item is sold, so an import can set this but never take it back. Anything levelled and sold before the first scan has to be entered here.":
        "La maîtrise reste quand un objet est vendu\u00a0: un import peut la définir, jamais la retirer. Tout ce qui a été monté de rang et vendu avant la première analyse doit être saisi ici.",
    "Mastery for items you levelled and sold is imported from your Warframe profile — on the Import page.":
        "La maîtrise des objets montés puis vendus est importée de votre profil Warframe — sur la page Import.",
    "Recorded by source":
        "Enregistré par source",
    "Remove everything from this source":
        "Supprimer tout de cette source",
    "Backup":
        "Sauvegarde",
    "Save a backup...":
        "Créer une sauvegarde...",
    "Restore from a backup...":
        "Restaurer depuis une sauvegarde...",
    "Save the inventory":
        "Enregistrer l'inventaire",
    "Backup (*.json);;All files (*)":
        "Sauvegarde (*.json);;Tous les fichiers (*)",
    "Could not write it: {error}":
        "Écriture impossible\u00a0: {error}",
    "A backup written by this tool":
        "Une sauvegarde écrite par ce programme",
    "at an unknown time":
        "à une heure inconnue",
    "Nothing was restored. {reason}":
        "Rien n'a été restauré. {reason}",
    "No item called {name}.":
        "Aucun objet nommé {name}.",
    "{name} is now mastered.":
        "{name} est maintenant maîtrisé.",
    "{name} is now not mastered.":
        "{name} n'est maintenant plus maîtrisé.",
    "{done} of {total} tracked items.":
        "Maîtrisés\u00a0: {done} sur {total} objets suivis.",
    ("kind", "part"):
        "pièce",
    ("kind", "built item"):
        "objet fabriqué",
    ("kind", "relic"):
        "relique",
    "{name} is not counted: Forma, Kuva and the like are not inventory.":
        "{name} n'est pas compté\u00a0: Forma, Kuva et consorts ne sont pas de l'inventaire.",
    "Did you mean: {names}?":
        "Vouliez-vous dire\u00a0: {names}\u00a0?",
    "Enter a name first.":
        "Saisissez d'abord un nom.",
    "{name} is both a part and a built item. Choose which one under Save as.":
        "{name} est à la fois une pièce et un objet fabriqué. Choisissez lequel sous «\u00a0Enregistrer comme\u00a0».",
    "Nothing called {name}.":
        "Rien ne s'appelle {name}.",
    "{label}: built x{count}":
        "{label}\u00a0: fabriqué x{count}",
    "On record: {label} ({kind}) — {held}. Save writes the number on the right, so use the arrow to add one.":
        'En stock\xa0: {label} ({kind}) — {held}. Enregistrer écrit le nombre à droite\xa0; utilisez donc la flèche pour en ajouter 1.',
    "Removed":
        "Supprimé",
    "Nothing recorded yet.":
        "Rien d'enregistré pour l'instant.",
    "read from a recording":
        "lu d'un enregistrement",
    "from your Warframe profile":
        "d'après votre profil Warframe",
    "recorded after a relic run":
        "noté après une mission à reliques",
    "entered by hand":
        "saisi à la main",
    "restored by an undo":
        "rétabli par une annulation",
    "written by the self-test":
        "écrit par l'autotest",
    "Spare parts — {total} ducats from {copies} part(s) of {kinds} kind(s)":
        "Pièces en trop — {total} ducats, pièces\u00a0: {copies}, sortes\u00a0: {kinds}",
    "{total} part(s) across {rows} kind(s) — {where}":
        "Pièces\u00a0: {total}, sortes\u00a0: {rows} — {where}",
    "{total} built item(s) across {rows} kind(s) — {where}":
        "Objets fabriqués\u00a0: {total}, sortes\u00a0: {rows} — {where}",
    "{rows} item(s) marked as mastered, none held — {where}":
        "Objets marqués maîtrisés, aucun possédé\u00a0: {rows} — {where}",
    "Unticked readings are not written":
        "Les lectures décochées ne sont pas écrites",
    "How many of these you actually have":
        "Combien vous en avez réellement",
    "Wrong?":
        "Faux\u00a0?",
    "Show the alternatives for this reading":
        "Montrer les autres choix pour cette lecture",
    "read \"{reading}\"":
        "lu «\u00a0{reading}\u00a0»",
    "What past imports wrote":
        "Ce que les imports précédents ont écrit",
    "Take this import back":
        "Annuler cet import",
    "Read as":
        "Lu comme",
    "Was":
        "Avant",
    "Now":
        "Après",
    "Change":
        "Écart",
    "#{id}  ·  {time}  ·  {changed} change(s) of {rows}":
        "#{id}  ·  {time}  ·  modifications\u00a0: {changed} sur {rows}",
    "(taken back)":
        "(annulé)",
    "{tiles} tile(s) read, {questions} needed review. From {source}.":
        "Cases lues\u00a0: {tiles}, à vérifier\u00a0: {questions}. Source\u00a0: {source}.",
    "Take import #{id} back?":
        "Annuler l'import #{id}\u00a0?",
    "Import taken back":
        "Import annulé",
    "read as \"{reading}\"":
        "lu comme «\u00a0{reading}\u00a0»",
    "\"{reading}\"":
        "«\u00a0{reading}\u00a0»",
    "Ignore — this tile is not a second one":
        "Ignorer — cette case n'est pas un 2e exemplaire",
    "Ignore — not a tracked item":
        "Ignorer — objet non suivi",
    "Manual:":
        "Saisie\u00a0:",
    "a name — a relic may carry its refinement, e.g. {relic}":
        "un nom — une relique peut porter son raffinement, p. ex. {relic}",
    "How many:":
        "Combien\u00a0:",
    "How many of this you actually have":
        "Combien vous en avez réellement",
    "matches a known item":
        "correspond à un objet connu",
    "will be written as “{name}”":
        "sera écrit comme «\u00a0{name}\u00a0»",
    "no such name — did you mean “{name}”?":
        "aucun nom de ce genre — vouliez-vous dire «\u00a0{name}\u00a0»\u00a0?",
    "no such name — this will not be written":
        "aucun nom de ce genre — ne sera pas écrit",
    "Click to see where this came from":
        "Cliquez pour voir d'où cela vient",
    "Click to see this tile full size":
        "Cliquez pour voir cette case en grand",
    "Where this came from":
        "D'où cela vient",
    "Close  (Esc)":
        "Fermer  (Échap)",
    ("kind", "item"):
        "objet",
    ("kind", "mastery"):
        "maîtrise",
    ("category", "warframe"):
        "Warframe",
    ("category", "primary"):
        "Principale",
    ("category", "secondary"):
        "Secondaire",
    ("category", "melee"):
        "Mêlée",
    ("category", "archwing"):
        "Archwing",
    ("category", "archgun"):
        "Arch-Fusil",
    ("category", "archmelee"):
        "Arch-Mêlée",
    ("category", "necramech"):
        "Necramech",
    ("category", "companion"):
        "Compagnon",
    ("category", "companion_weapon"):
        "Arme de compagnon",
    ("category", "beast"):
        "Bête",
    ("category", "amp"):
        "Ampli",
    ("category", "weapon"):
        "Arme",
    ("category", "special"):
        "Cas spécial",
    ("category", "other"):
        "Autre",
    ("category", "component_only"):
        "composant seul",
    ("category", "reward_other"):
        "autre récompense",
    ("category", "unknown"):
        "inconnu",
    "the {language} names of the game are not downloaded yet: update the game data, then read the recording again":
        "les noms du jeu en {language} ne sont pas encore téléchargés\u00a0: actualisez les données du jeu, puis relisez l'enregistrement",
    "the {language} names of the things that are not tracked are missing: update the game data, or they may be read as tracked ones":
        "les noms en {language} des choses non suivies manquent\u00a0: actualisez les données du jeu, sinon elles risquent d'être lues comme des objets suivis",
    "{file} is {width}x{height} pixels, more than the limit of {limit} ([inventory] max_image_pixels in the config).":
        "{file} fait {width}x{height} pixels, au-delà de la limite de {limit} ([inventory] max_image_pixels dans la config).",
    "{file} is too large: {error}":
        "{file} est trop grand\u00a0: {error}",
    "column fit too weak (score {score}) — is this an inventory recording?":
        "ajustement des colonnes trop faible (score {score}) — est-ce un enregistrement d'inventaire\u00a0?",
    "too few populated rows to estimate the row pitch":
        "trop peu de rangées remplies pour estimer le pas des rangées",
    "row fit weak (score {score})":
        "ajustement des rangées faible (score {score})",
    ("scan stage", "re-reading names"):
        "relecture des noms",
    ("scan stage", "checking repeats"):
        "vérification des doublons",
    ("scan stage", "reading stack counts"):
        "lecture des quantités empilées",
    ("scan stage", "reading"):
        "lecture",
    "cancelled":
        "annulé",
    "{stage} {done}, estimating...":
        "{stage} {done}, estimation...",
    "{minutes}:{seconds} left":
        "encore {minutes}:{seconds}",
    "{seconds}s left":
        "encore {seconds}s",
    "{stage} {percent}  ({done}/{total}, {words} words, {left})":
        "{stage} {percent}  ({done}/{total}, mots\u00a0: {words}, {left})",
    "this tile's own name reads \"{own}\", which is longer than \"{page}\" — the picture says which":
        "le nom propre de cette case se lit «\u00a0{own}\u00a0», plus long que «\u00a0{page}\u00a0» — l'image dit lequel",
    "the tile reads as the blueprint of {name}, not the built item — the picture says which":
        "la case se lit comme le schéma de {name}, pas l'objet fabriqué — l'image dit lequel",
    "no rank was read under the name, so this may be the blueprint of {name} — the picture says which":
        "aucun rang lu sous le nom\u00a0: c'est peut-être le schéma de {name} — l'image dit lequel",
    "this tile's own name reads \"{own}\", the page pass read \"{page}\" — the picture says which":
        "le nom propre de cette case se lit «\u00a0{own}\u00a0», la lecture de la page donne «\u00a0{page}\u00a0» — l'image dit lequel",
    "the stack count read differently in different frames ({counts}) — {value} is what most of them said":
        "la quantité empilée diffère selon les images ({counts}) — {value} est ce que la plupart disent",
    "{name} has a Prime version, and a reading that lost the word would look exactly like this":
        "{name} a une version Prime, et une lecture qui aurait perdu ce mot ressemblerait exactement à ceci",
    "the reading does not clearly carry the word {word}":
        "la lecture ne porte pas clairement le mot {word}",
    "folder: {videos} recording(s) and {pictures} screenshot(s)":
        "dossier — enregistrements\u00a0: {videos}, captures\u00a0: {pictures}",
    ("scan stage", "sampling"):
        "échantillonnage",
    "cancelled after {frames} frames — the partial result is still usable":
        "annulé après {frames} images — le résultat partiel reste utilisable",
    "this import shows the tab {tab}, which lists the whole inventory: record one tab at a time instead":
        "cet import montre l'onglet {tab}, qui liste tout l'inventaire\u00a0: enregistrez plutôt 1 onglet à la fois",
    "tile grid remembered from an earlier scan: {rows}px rows, {columns}px columns":
        "grille des cases reprise d'une analyse précédente\u00a0: rangées {rows}px, colonnes {columns}px",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s) (spread {spread}px)":
        "grille des cases mesurée sur l'image\u00a0: rangées {rows}px, colonnes {columns}px, sur {frames} image(s) (écart {spread}px)",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s)":
        "grille des cases mesurée sur l'image\u00a0: rangées {rows}px, colonnes {columns}px, sur {frames} image(s)",
    ("scan stage", "sweeping the grid"):
        "parcours de la grille",

    # -- collection, ducats, rivens, trading, item window, market -----------
    "Everything recorded: what is held, what each set needs, and what drops it.":
        "Tout ce qui est enregistré\u00a0: ce que vous possédez, ce que demande chaque set et d'où cela tombe.",
    "Items":
        "Objets",
    "Relics":
        "Reliques",
    "Everything you can hand to the kiosk without costing a set a piece. Checked against every recipe first.":
        "Tout ce que vous pouvez donner au kiosque sans priver un set d'une pièce. Vérifié d'abord contre chaque recette.",
    "{item} (needs {count}x)":
        "{item} (en demande {count}x)",
    "{ducats} in spare parts":
        "{ducats} en pièces en trop",
    "{ducats} in mastered sets":
        "{ducats} en sets maîtrisés",
    "Nothing spare on the shelf.":
        "Rien en trop dans le stock.",
    "{ducats} of those ducats sit in pieces that also form whole mastered sets below. Trade the parts or sell the set — not both, so they count once here.":
        "{ducats} de ces ducats sont dans des pièces qui forment aussi des sets maîtrisés entiers ci-dessous. Échangez les pièces ou vendez le set — pas les 2, ils ne comptent donc ici qu'une fois.",
    "Copies a set no longer has a claim on. A recipe holds its count back while the set is still worth building; once its mastery is banked, the whole holding is surplus — unless the item is itself a piece of something not yet mastered, which keeps its own pieces on the shelf.":
        "Exemplaires dont plus aucun set n'a besoin. Une recette retient sa quantité tant que le set vaut la peine d'être fabriqué\u00a0; une fois sa maîtrise acquise, tout le stock est en trop — sauf si l'objet est lui-même une pièce d'un objet pas encore maîtrisé, qui garde alors ses pièces en stock.",
    "Spare part":
        "Pièce en trop",
    "Each":
        "Unité",
    "Total":
        "Total",
    "Click a part to see its set, a heading to reorder, or the last column once it has left the shelf":
        "Cliquez sur une pièce pour voir son set, sur un titre pour trier, ou sur la dernière colonne une fois qu'elle a quitté le stock",
    "{held} held, {kept} kept back for the recipe":
        "{held} possédées, {kept} gardées pour la recette",
    "The set is complete and mastered — it is offered whole further down as well, and it is worth more to a player than to the kiosk":
        "Le set est complet et maîtrisé — il est aussi proposé entier plus bas, et vaut plus pour un joueur que pour le kiosque",
    "Its set is built, and a built item is not traded, so nothing is kept back. Mastery comes from levelling the one you built.":
        "Son set est fabriqué et un objet fabriqué ne s'échange pas\u00a0: rien n'est retenu. La maîtrise vient de la montée de rang de celui que vous avez fabriqué.",
    "Its set is mastered, so nothing is kept back. Check you will not want to build one for its own sake.":
        "Son set est maîtrisé\u00a0: rien n'est retenu. Vérifiez que vous ne voudrez pas en fabriquer un pour lui-même.",
    "No mastered set is sitting complete on the shelf.":
        "Aucun set maîtrisé n'est complet dans le stock.",
    "Click a set to see it, a heading to reorder, or the last column once it has left the shelf":
        "Cliquez sur un set pour le voir, sur un titre pour trier, ou sur la dernière colonne une fois qu'il a quitté le stock",
    "Built more than once — {count}":
        "Fabriqués plus d'une fois — {count}",
    "Finished items you hold several of. Whether one is spare depends on what else eats it, which is the column on the right.":
        "Objets finis que vous avez en plusieurs exemplaires. Qu'il y en ait un en trop dépend de ce qui d'autre le consomme\u00a0: la colonne de droite.",
    "Click an item to see it, a heading to reorder, or the last column once one has left the shelf":
        "Cliquez sur un objet pour le voir, sur un titre pour trier, ou sur la dernière colonne une fois qu'un exemplaire a quitté le stock",
    "Nothing is kept back: its set is already built, and a built item is not traded. Building another would earn no mastery.":
        "Rien n'est retenu\u00a0: son set est déjà fabriqué et un objet fabriqué ne s'échange pas. En fabriquer un autre ne rapporterait aucune maîtrise.",
    "Nothing is kept back: its set is already mastered, so the recipe has no further claim. Building one again would mean farming the pieces afresh.":
        "Rien n'est retenu\u00a0: son set est déjà maîtrisé, la recette ne réclame plus rien. Le refabriquer demanderait de farmer les pièces à nouveau.",
    "Nothing is kept back — this is the whole holding.":
        "Rien n'est retenu — c'est tout le stock.",
    "It’s gone":
        "Plus là",
    "Gone?":
        "Parti\u00a0?",
    "Careful: {names} is built out of this. Selling one may cost you that set.":
        "Attention\u00a0: {names} se fabrique avec ceci. En vendre un peut vous coûter ce set.",
    "Mastery is kept.":
        "La maîtrise reste.",
    "No pieces of this set are recorded, so there is nothing to take off the shelf.":
        "Aucune pièce de ce set n'est enregistrée, il n'y a donc rien à retirer du stock.",
    "These come off the shelf:\n\n{listing}\n\nMastery is kept — the points were banked at rank 30.":
        "Ceci quitte le stock\u00a0:\n\n{listing}\n\nLa maîtrise reste — les points ont été acquis au rang 30.",
    "(bid {price}p)":
        "(offre {price}p)",
    "Search items...":
        "Chercher des objets...",
    "Mastered":
        "Maîtrisés",
    "Not mastered":
        "Non maîtrisés",
    "Select an item to see its set composition, ducat values and which relics drop each piece.":
        "Sélectionnez un objet pour voir la composition du set, les valeurs en ducats et les reliques qui donnent chaque pièce.",
    "{name}   built":
        "{name}   fabriqué",
    "No matches.":
        "Aucun résultat.",
    "No set pieces recorded for this item — it may be built from a blueprint and raw materials only.":
        "Aucune pièce de set enregistrée pour cet objet — il se fabrique peut-être seulement avec un schéma et des matériaux.",
    "Needed":
        "Requis",
    "{held}  (need {count} more)":
        "{held}  (manque {count})",
    "Relics dropping {name}":
        "Reliques donnant {name}",
    "No relic data.":
        "Aucune donnée de relique.",
    "{relic}   ·   you hold {held}":
        "{relic}   ·   vous en avez {held}",
    "{relic}   ·   none held":
        "{relic}   ·   aucune possédée",
    "Search relics, e.g. Axi H3...":
        "Chercher des reliques, p. ex. Axi H3...",
    "Select a relic to see what it drops and whether it is vaulted.":
        "Sélectionnez une relique pour voir ce qu'elle donne et si elle est au coffre.",
    "(vaulted)":
        "(au coffre)",
    "({count} different relics share this name)":
        "({count} reliques différentes portent ce nom)",
    "VAULTED":
        "AU COFFRE",
    "{share} of sources vaulted":
        "{share} des sources au coffre",
    "Library":
        "Bibliothèque",
    "What rivens for a weapon actually trade for — DE's weekly numbers for PC, real trades rather than listings. The roll dominates any single price; these are ballpark figures.":
        "Ce à quoi les Rivens d'une arme s'échangent réellement — les chiffres hebdomadaires de DE pour PC, des ventes réelles et non des annonces. Le tirage pèse plus que tout prix isolé\u00a0; ce sont des ordres de grandeur.",
    "This week could not be fetched: {error}":
        "Impossible de récupérer cette semaine\u00a0: {error}",
    "The week's riven prices could not be fetched: {error}\n\nThe next attempt happens on the next program start. The data changes once a week, so nothing is missed by waiting.":
        "Impossible de récupérer les prix Riven de la semaine\u00a0: {error}\n\nLe prochain essai aura lieu au prochain démarrage du programme. Les données changent 1 fois par semaine\u00a0: attendre ne fait rien perdre.",
    "Reading the week…":
        "Lecture de la semaine…",
    "No data yet — the first successful weekly fetch fills this page.":
        "Pas encore de données — la première récupération hebdomadaire réussie remplit cette page.",
    "Weapons":
        "Armes",
    "The stored weeks hold no weapon rows.":
        "Les semaines enregistrées ne contiennent aucune ligne d'arme.",
    "Filter by weapon name":
        "Filtrer par nom d'arme",
    "Every type":
        "Tous les types",
    "Weapon":
        "Arme",
    "Type":
        "Type",
    "Median unrolled":
        "Médiane sans reroll",
    "Median rolled":
        "Médiane reroll",
    "Max rolled":
        "Max reroll",
    "Trades":
        "Ventes",
    "Click a weapon for its week-by-week history, or a heading to reorder the list":
        "Cliquez sur une arme pour son historique semaine par semaine, ou sur un titre pour trier la liste",
    "Faint rows have two trades or fewer on record — a rumour, not a price. Trades reads week / all stored weeks.":
        "Les lignes pâles comptent 2 ventes ou moins — une rumeur, pas un prix. Ventes se lit\u00a0: semaine / toutes les semaines enregistrées.",
    "Weapons — {shown} of {total}":
        "Armes — {shown} sur {total}",
    "Weapons — {total}":
        "Armes — {total}",
    "Veiled":
        "Voilés",
    "What an unopened riven of each type went for this week — the baseline under every unveiled number above.":
        "Le prix d'un Riven non dévoilé de chaque type cette semaine — le plancher de tous les chiffres dévoilés ci-dessus.",
    "Avg":
        "Moy.",
    "Median":
        "Médiane",
    "Min–Max":
        "Min.–Max.",
    "{type} riven  ·  history grows locally — a week the tool never saw stays a gap":
        "Riven {type}  ·  l'historique grandit localement — une semaine jamais vue par le programme reste un trou",
    "Week":
        "Semaine",
    "Trades unrolled":
        "Ventes sans reroll",
    "Avg rolled":
        "Moy. reroll",
    "Min–Max rolled":
        "Min.–Max. reroll",
    "Stddev rolled":
        "Écart type reroll",
    "Trades rolled":
        "Ventes reroll",
    "Jan":
        "janv.",
    "Feb":
        "févr.",
    "Mar":
        "mars",
    "Apr":
        "avr.",
    ("month", "May"):
        "mai",
    "Jun":
        "juin",
    "Jul":
        "juil.",
    "Aug":
        "août",
    "Sep":
        "sept.",
    "Oct":
        "oct.",
    "Nov":
        "nov.",
    "Dec":
        "déc.",
    "{month} {day}":
        "{day} {month}",
    "Prime sets you are missing parts of, as a message for the trading chat.":
        "Les sets Prime auxquels il vous manque des pièces, en message pour le canal d'échange.",
    "Prime parts no set of yours needs, as a message for the trading chat.":
        "Les pièces Prime dont aucun de vos sets n'a besoin, en message pour le canal d'échange.",
    "Sets missing at most":
        "Sets avec au plus",
    "parts (0 = no limit)":
        "pièces manquantes (0 = sans limite)",
    "Cheapest seller asks at most":
        "Vendeur le moins cher demande au plus",
    "platinum (0 = no limit)":
        "platinum (0 = sans limite)",
    "Only sets I have not mastered":
        "Seulement les sets non maîtrisés",
    "Vaulted only":
        "Au coffre seulement",
    "Include parts without a price":
        "Inclure les pièces sans prix",
    "Trade for":
        "Échanger contre",
    "Message":
        "Message",
    "Copy message":
        "Copier le message",
    "Save as CSV...":
        "Enregistrer en CSV...",
    "Save as HTML...":
        "Enregistrer en HTML...",
    "Open in browser":
        "Ouvrir dans le navigateur",
    "Save as CSV opens in a spreadsheet; Save as HTML makes a page to look at, print or send. Open in browser writes that page to {path}, replacing it each time.":
        "«\u00a0Enregistrer en CSV\u00a0» s'ouvre dans un tableur\u00a0; «\u00a0Enregistrer en HTML\u00a0» crée une page à consulter, imprimer ou envoyer. «\u00a0Ouvrir dans le navigateur\u00a0» écrit cette page dans {path} et la remplace à chaque fois.",
    "Could not save the setting: {error}":
        "Impossible d'enregistrer le réglage\u00a0: {error}",
    "Stock last changed: {stock}. Mastery last imported: {mastery}. Import first if either is old.":
        "Stock modifié en dernier\u00a0: {stock}. Maîtrise importée en dernier\u00a0: {mastery}. Importez d'abord si l'un des 2 est ancien.",
    "never recorded":
        "jamais enregistré",
    "not recorded yet":
        "pas encore enregistrée",
    "Got one":
        "J'en ai un",
    "No part matches the filters.":
        "Aucune pièce ne correspond aux filtres.",
    "Count":
        "Nombre",
    "Needs":
        "Manque",
    "Got it?":
        "Obtenu\u00a0?",
    "Nothing to copy: no part matches the filters.":
        "Rien à copier\u00a0: aucune pièce ne correspond aux filtres.",
    "Click an item to see its set, a heading to reorder, or the last column once it is booked":
        "Cliquez sur un objet pour voir son set, sur un titre pour trier, ou sur la dernière colonne une fois l'échange noté",
    "{price}p · {age}":
        "{price}p · {age}",
    "Could not write {path}: {error}":
        "Impossible d'écrire {path}\u00a0: {error}",
    "Save the list as CSV":
        "Enregistrer la liste en CSV",
    "CSV (*.csv);;All files (*)":
        "CSV (*.csv);;Tous les fichiers (*)",
    "Save the list as a web page":
        "Enregistrer la liste en page web",
    "Web page (*.html);;All files (*)":
        "Page web (*.html);;Tous les fichiers (*)",
    "Saved the page to {path}.":
        "Page enregistrée dans {path}.",
    "Opened {path}":
        "{path} ouvert",
    "Copied ({count} characters). Paste it into the chat.":
        "Copié ({count} caractères). Collez-le dans le chat.",
    "Copied":
        "Copié",
    "{date} ({age})":
        "{date} ({age})",
    "Piece":
        "Pièce",
    "needs {pieces}":
        "il manque {pieces}",
    "{need}   (+{count} spare)":
        "{need}   (+{count} en trop)",
    "Every piece is here — this set can be built.":
        "Toutes les pièces sont là — ce set peut être fabriqué.",
    "Relics that drop the missing pieces. \"Held\" counts what is in your inventory, at the refinement it is stored at — a relic you own is a relic you can open whether or not it still drops.":
        "Les reliques qui donnent les pièces manquantes. «\u00a0Possédées\u00a0» compte ce qui est dans votre inventaire, au raffinement enregistré — une relique que vous avez peut être ouverte, qu'elle tombe encore ou non.",
    "Double-click a relic to see everything it drops":
        "Double-cliquez sur une relique pour voir tout ce qu'elle donne",
    "{held} of {total} pieces held":
        'Pièces possédées\xa0: {held} sur {total}',
    "built x{count}":
        "fabriqué x{count}",
    "{count} (1 kept)":
        "{count} (1 gardé)",
    "0 (1 to keep)":
        "0 (1 à garder)",
    ("list", "and"):
        "et",
    "Keep one {item} for myself, not for crafting {parents}":
        "Garder 1 {item} pour moi, pas pour fabriquer {parents}",
    "With the box ticked the tool counts one {item} more than {parents} needs, and holds that many sets of pieces back.":
        "Si la case est cochée, le programme compte 1 {item} de plus que ce que {parents} demande, et retient autant de jeux de pièces.",
    "Keep one {item} for myself, not for crafting the items built from it":
        "Garder 1 {item} pour moi, pas pour les objets fabriqués à partir de lui",
    "With the box ticked the tool counts one {item} more than the items built from it needs, and holds that many sets of pieces back.":
        "Si la case est cochée, le programme compte 1 {item} de plus que ce que demandent les objets fabriqués à partir de lui, et retient autant de jeux de pièces.",
    "No price here is newer than {age}.":
        "Aucun prix ici n'est plus récent que {age}.",
    "Refreshing is paused: warframe.market refused a request less than {age} ago.":
        "Actualisation en pause\u00a0: warframe.market a refusé une requête il y a moins de {age}.",
    "{count} request(s) at two a second — about {seconds} second(s).":
        "{count} requête(s) à 2 par seconde — environ {seconds} seconde(s).",
    "Look up platinum prices ({count})":
        "Chercher les prix en Platinum ({count})",
    "Platinum prices are current":
        "Les prix en Platinum sont à jour",
    "{cost} Prices fetched in the last {age} are not asked again, except {count} that an older version of the tracker stored.":
        "{cost} Les prix récupérés depuis {age} ne sont pas redemandés, sauf ceux enregistrés par une ancienne version du programme ({count}).",
    "{cost} Prices fetched in the last {age} are not asked again.":
        "{cost} Les prix récupérés depuis {age} ne sont pas redemandés.",
    "Refresh all prices ({count})":
        "Actualiser tous les prix ({count})",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone, except {count} that an older version of the tracker stored.":
        "{cost} Redemande même si un prix compte comme actuel pendant {age}\u00a0; celui vérifié il y a moins de {recent} est laissé, sauf ceux enregistrés par une ancienne version du programme ({count}).",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone.":
        "{cost} Redemande même si un prix compte comme actuel pendant {age}\u00a0; celui vérifié il y a moins de {recent} est laissé.",
    "Every price here was checked less than {age} ago.":
        "Chaque prix ici a été vérifié il y a moins de {age}.",
    "Nothing here is traded on warframe.market.":
        "Rien ici ne s'échange sur warframe.market.",
    "Stopped: warframe.market refused a request in the meantime.":
        "Arrêté\u00a0: warframe.market a refusé une requête entre-temps.",
    "Fetching the market's item list…":
        "Récupération de la liste d'objets du marché…",
    "Asking warframe.market… {done} of {total}":
        "Demande à warframe.market… {done} sur {total}",
    "No refresh for {age}.":
        "Pas d'actualisation pendant {age}.",
    "warframe.market has not been asked yet.":
        "warframe.market n'a pas encore été interrogé.",
    "Prices from warframe.market, checked {dates}.":
        "Prix de warframe.market, vérifiés {dates}.",
    "the index is larger than {count} bytes":
        "l'index dépasse {count} octets",
    "warframe.market is rate-limiting this connection ({code}).":
        "warframe.market limite cette connexion ({code}).",
    "warframe.market refused the request ({code}).":
        "warframe.market a refusé la requête ({code}).",
    "warframe.market answered {code}":
        "warframe.market a répondu {code}",
    "warframe.market sent something that is not JSON":
        "warframe.market a envoyé quelque chose qui n'est pas du JSON",
    "the item list came back empty":
        "la liste d'objets est revenue vide",
    "nothing in warframe.market's item list matches the stored game data":
        "rien dans la liste d'objets de warframe.market ne correspond aux données du jeu enregistrées",
    ("dative", "{count} days"):
        "{count} jours",
    "{count} days":
        "{count} jours",
    "the riven file did not parse: {error}":
        "le fichier Riven n'a pas pu être analysé\u00a0: {error}",
    "no sources.riven_prices_url is configured":
        "aucun sources.riven_prices_url n'est configuré",
    "the riven file parsed to {count} rows where a week has ~800 — refusing to store it":
        "le fichier Riven a donné {count} lignes alors qu'une semaine en a ~800 — enregistrement refusé",
    "the riven file is not readable text: {error}":
        "le fichier Riven n'est pas un texte lisible\u00a0: {error}",
    "{first} to {last}":
        "{first} à {last}",
    "Companions":
        "Compagnons",
    "Companion Weapons":
        "Armes de compagnon",
    "Arch-Gun":
        "Arch-Fusil",
    "Parts (same ducat value)":
        "Pièces (même valeur en ducats)",
    "Platinum":
        "Platinum",
    "Parts or platinum":
        "Pièces ou Platinum",
    "{days} d ago":
        "il y a {days} j",
    "needs {n}x {item}":
        "demande {n}x {item}",
    "{path} is not a folder of your own that only you can open":
        "{path} n'est pas un dossier à vous que vous seul pouvez ouvrir",
    # -- words for a first-time user, window sizes -----------------------------
    '{parts} parts and {items} built items read from a recording, last import {when}':
        "Pièces\xa0: {parts} et objets fabriqués\xa0: {items}, lus d'un enregistrement, dernier import\xa0: {when}",
    'Deleted {holdings}, and {imports} import(s) from the history.\n\n{where}\n\nThe tracker starts again now.':
        "Supprimés — {holdings}\xa0; imports de l'historique\xa0: {imports}.\n\n{where}\n\nLe programme redémarre maintenant.",
    'Saved {holdings} and {dismissed} dismissed reading(s) to {path}.':
        'Enregistré dans {path} — {holdings}\xa0; lectures écartées\xa0: {dismissed}.',
    'Recorded now: {holdings}.':
        'Enregistré actuellement — {holdings}.',
    'In the backup: {holdings}, written {time}.':
        'Dans la sauvegarde — {holdings}\xa0; écrite\xa0: {time}.',
    'Restored {holdings} and {dismissed} dismissed reading(s).':
        'Restauré — {holdings}\xa0; lectures écartées\xa0: {dismissed}.',
    'Remove everything listed as {where}?':
        'Supprimer tout ce qui a pour source {where}\xa0?',
    'Removed {holdings}.':
        'Supprimé — {holdings}.',
    '{total} part(s) across {rows} kind(s)':
        'Pièces\xa0: {total}, sortes\xa0: {rows}',
    '{total} built item(s) across {rows} kind(s)':
        'Objets fabriqués\xa0: {total}, sortes\xa0: {rows}',
    '{total} relic(s) across {rows} kind(s)':
        'Reliques\xa0: {total}, sortes\xa0: {rows}',
    '{rows} item(s) marked as mastered':
        'Objets marqués maîtrisés\xa0: {rows}',
    '{total} relic(s) across {rows} kind(s) — {where}':
        'Reliques\xa0: {total}, sortes\xa0: {rows} — {where}',
    'the inventory has been deleted since':
        "l'inventaire a été supprimé depuis",
    'The reading failed: {detail}':
        'La lecture a échoué\xa0: {detail}',
    '"Read the names" recognised no name in these regions.':
        "«\xa0Lire les noms\xa0» n'a reconnu aucun nom dans ces zones.",
    'Nothing was recognised':
        "Rien n'a été reconnu",
    'No weapon matches the filter.':
        'Aucune arme ne correspond au filtre.',
    'Warframe probably uses this key itself. A key the game leaves alone, such as a function key, is safer.':
        'Warframe utilise probablement cette touche lui-même. Une touche que le jeu laisse libre, comme une touche de fonction, est plus sûre.',
    'parts with ducats':
        'pièces valant des ducats',
    'set pieces':
        'pièces de set',
    'rewards not matched':
        'récompenses non associées',
    'look-alike names':
        'noms ressemblants',
    "names in the game's language":
        'noms dans la langue du jeu',
    'relics the page lists as dropping':
        'reliques qui tombent selon la page',
    'relic names known':
        'noms de reliques connus',
    'names available':
        'noms disponibles',
    'could not reach {host}; check your internet connection':
        'impossible de joindre {host}\xa0; vérifiez votre connexion Internet',
    'could not reach the server; check your internet connection':
        'impossible de joindre le serveur\xa0; vérifiez votre connexion Internet',
    'something went wrong inside the tracker; the log file says more':
        "une erreur s'est produite dans le programme\xa0; le fichier journal en dit plus",
    'create a report: Settings, tab Rewards':
        'créez un rapport\xa0: Paramètres, onglet Récompenses',
    '{key} is not a known key name':
        "{key} n'est pas un nom de touche connu",
    'does not load ({hint})':
        'ne se charge pas ({hint})',
    'Building the item list from {count} downloaded file(s)…':
        'Construction de la liste des objets à partir des fichiers téléchargés ({count})…',
    'Item list built — {total} name(s) to match against. Vault status is not in it; Setup fetches that.':
        'Liste des objets construite — {total} nom(s) à comparer. Elle ne contient pas le statut du coffre\xa0; Configuration le récupère.',
    'No game data yet — open Setup and press Download game data.':
        'Pas encore de données du jeu — ouvrez Configuration et appuyez sur «\xa0Télécharger les données du jeu\xa0».',
    'Could not build the item list: {message} — open Setup and press Download game data.':
        'Impossible de construire la liste des objets\xa0: {message} — ouvrez Configuration et appuyez sur «\xa0Télécharger les données du jeu\xa0».',
    'Remove these lines and use the measured values?':
        'Retirer ces lignes et utiliser les valeurs mesurées\xa0?',
    'Wrong picture?':
        'Mauvaise image\xa0?',
    'The kiosk pays {ducats} ducats. You have {held} now and {after} afterwards. {fate}':
        'Le kiosque paie {ducats} ducats. Vous en avez {held} maintenant et {after} ensuite. {fate}',
    'You have {held} now and {after} afterwards. Mastery is kept.':
        'Vous en avez {held} maintenant et {after} ensuite. La maîtrise reste.',
    'Every piece held and the mastery already banked. Building these earns no points, so the pieces are worth more at the kiosk than in the foundry — and the whole set is worth more to another player than to the kiosk.':
        "Toutes les pièces sont là et la maîtrise est déjà acquise. Les fabriquer ne rapporte aucun point\xa0: les pièces valent plus au kiosque qu'à la fonderie — et le set entier vaut plus pour un autre joueur que pour le kiosque.",
    'Marked as gone: {count} × {name}. You now have {after}.':
        "Retiré de l'inventaire\xa0: {count} × {name}. Vous en avez maintenant {after}.",
    'Marked as gone: 1 {name} set.':
        "Retiré de l'inventaire\xa0: 1 set {name}.",
    'Mark as gone?':
        'Retirer\xa0?',
    'Mark 1 built {name} as gone?':
        "Retirer 1 {name} fabriqué de l'inventaire\xa0?",
    'Mark set as gone?':
        'Retirer le set\xa0?',
    'Mark 1 {name} set as gone?':
        "Retirer 1 set {name} de l'inventaire\xa0?",
    'The first figure is the lowest asking price; "bid" is the highest offer of a buyer.':
        "Le premier chiffre est le prix demandé le plus bas\xa0; «\xa0offre\xa0» est l'offre la plus haute d'un acheteur.",
    'No open fissure matches the buttons above.':
        'Aucune fissure ouverte ne correspond aux boutons ci-dessus.',
    'No relic of yours is of the era you picked.':
        "Aucune de vos reliques n'est de l'ère choisie.",
    'No relics are recorded yet. Record your relics on the Import page, or add them under Collection → Add and correct.':
        "Aucune relique n'est encore enregistrée. Enregistrez vos reliques sur la page Import, ou ajoutez-les sous Collection → Ajouter et corriger.",
    'None of your relics drops a part you are missing.':
        'Aucune de vos reliques ne donne une pièce qui vous manque.',
    'The letter and the number after a part: how rare it is in this relic, and the chance to get it from one opening.':
        "La lettre et le nombre après une pièce\xa0: sa rareté dans cette relique et la chance de l'obtenir en une ouverture.",
    'No game data yet. Every tile would match nothing and the review would come back empty — open Setup and press Download game data first. It reuses what is already downloaded.':
        "Pas encore de données du jeu. Aucune case ne correspondrait et la vérification reviendrait vide — ouvrez Configuration et appuyez d'abord sur «\xa0Télécharger les données du jeu\xa0». Ce qui est déjà téléchargé est réutilisé.",
    'Whole inventory recorded':
        'Inventaire entier enregistré',
    'This import shows the tab {tab}, which lists your whole inventory. The tool does not track most of what is on it, and the review will ask you many questions. Better record one tab at a time: the first step on this page lists them.\n\nReview it anyway?':
        "Cet import montre l'onglet {tab}, qui liste tout votre inventaire. Le programme n'en suit pas la plus grande partie, et la vérification posera beaucoup de questions. Mieux vaut enregistrer 1 onglet à la fois\xa0: la première étape de cette page les liste.\n\nLe vérifier quand même\xa0?",
    'Discard the scan?':
        "Abandonner l'analyse\xa0?",
    'There is nothing to match tiles against yet — open Setup and press Download game data first.':
        "Il n'y a encore rien à comparer aux cases — ouvrez Configuration et appuyez d'abord sur «\xa0Télécharger les données du jeu\xa0».",
    'No game data yet':
        'Aucune donnée du jeu',
    'There is no game data yet, so no tile could match anything — open Setup, press Download game data, and scan again.':
        "Il n'y a pas encore de données du jeu, aucune case ne pouvait donc correspondre — ouvrez Configuration, appuyez sur «\xa0Télécharger les données du jeu\xa0» et analysez à nouveau.",
    'No inventory was found in this recording. Record one tab of the inventory per recording or screenshot, as the guide says under "Record your inventory".':
        "Aucun inventaire n'a été trouvé dans cet enregistrement. Enregistrez 1 onglet de l'inventaire par enregistrement ou capture d'écran, comme l'indique le guide sous «\xa0Record your inventory\xa0».",
    'Continue without them?':
        'Continuer quand même\xa0?',
    'Mark as not mastered':
        'Marquer comme non maîtrisé',
    'Restore this backup?':
        'Restaurer la sauvegarde\xa0?',
    'Replace what is recorded with the backup?':
        'Remplacer ce qui est enregistré par la sauvegarde\xa0?',
    '{label}: removed':
        '{label}\xa0: supprimé',
    'Remove this source?':
        'Supprimer cette source\xa0?',
    'Mastery cannot be re-scanned, so save a backup first if you are unsure.':
        "La maîtrise ne peut pas être analysée de nouveau\xa0: faites d'abord une sauvegarde en cas de doute.",
    'No relics yet. Use the Import page.':
        'Pas encore de reliques. Utilisez la page Import.',
    'No game data yet. Open Setup.':
        'Pas encore de données du jeu. Ouvrez Configuration.',
    'Drawings over the game window. Mouse clicks go through them to the game, and nothing is sent to it. While the reward overlay is up, the tool looks at the heading of the reward screen to know when to take it away, and at your left clicks if it counts your pick.':
        "Dessins sur la fenêtre du jeu. Les clics de souris les traversent jusqu'au jeu, et rien ne lui est envoyé. Tant que l'overlay de récompense est affiché, le programme regarde le titre de l'écran de récompense pour savoir quand le retirer, et vos clics gauches s'il compte votre choix.",
    "All back to the theme's colours":
        'Toutes aux couleurs du thème',
    "Back to the theme's colour":
        'Couleur du thème',
    'No piece matches the filter and the buttons above.':
        'Aucune pièce ne correspond au filtre et aux boutons ci-dessus.',
    'Every piece held and the mastery still owed. Building these is the shortest way to move the number at the top of the page.':
        'Toutes les pièces sont là et la maîtrise reste à gagner. Les fabriquer est le chemin le plus court pour faire monter le chiffre en haut de la page.',
    'Marked as built: 1 {name}. The parts it took came off your inventory.':
        'Marqué comme fabriqué\xa0: 1 {name}. Les pièces utilisées ont été retirées de votre inventaire.',
    'Mark as built?':
        'Marquer fabriqué\xa0?',
    'Mark 1 {name} as built?':
        'Marquer 1 {name} comme fabriqué\xa0?',
    'game window name {window_class}   ·   hotkey {hotkey}':
        'nom de fenêtre du jeu {window_class}   ·   raccourci {hotkey}',
    'not found — nothing matches {window_class}. "Detect..." (Settings, tab Capture) lists what is open.':
        'introuvable — rien ne correspond à {window_class}. «\xa0Détecter...\xa0» (Paramètres, onglet Capture) liste ce qui est ouvert.',
    'Press the hotkey on a reward screen and the tool switches to this page, with the four options ranked. Its window does not come to the front by itself.':
        "Appuyez sur le raccourci à un écran de récompense\xa0: le programme passe à cette page et classe les 4 options. Sa fenêtre ne passe pas d'elle-même au premier plan.",
    'Key name, e.g. F8':
        'Touche, p. ex. F8',
    'Game window name':
        'Nom de fenêtre du jeu',
    'Move pictures to the trash after':
        'Images à la corbeille après',
    'No window name':
        'Nom de fenêtre vide',
    'Written to {path}.\nThe hotkey and the window name are in use from now on; no restart is needed.':
        "Écrit dans {path}.\nLe raccourci et le nom de la fenêtre sont utilisés dès maintenant\xa0; aucun redémarrage n'est nécessaire.",
    '"{key}" is not a key name the tool knows (it wants names such as F8, PAUSE or BACKSLASH). Use "Choose a key..." and press the key instead.':
        "«\xa0{key}\xa0» n'est pas un nom de touche connu du programme (il attend des noms comme F8, PAUSE ou BACKSLASH). Utilisez «\xa0Choisir une touche...\xa0» et appuyez sur la touche.",
    'Game window name is empty, so nothing was saved. It is the name the desktop knows the game\'s window by, and without it no screen can be read. With Warframe running, "Detect..." lists the open windows: double-click the game\'s.':
        "Le nom de fenêtre du jeu est vide, rien n'a donc été enregistré. C'est le nom sous lequel le bureau connaît la fenêtre du jeu, et sans lui aucun écran ne peut être lu. Avec Warframe lancé, «\xa0Détecter...\xa0» liste les fenêtres ouvertes\xa0: double-cliquez sur celle du jeu.",
    'Delete your inventory now?':
        'Supprimer votre inventaire maintenant\xa0?',
    'Delete everything now?':
        'Tout supprimer maintenant\xa0?',
    'Restart now?':
        'Redémarrer\xa0?',
    'Something is missing: {detail}. "Create report" (Settings, tab Rewards) lists every part.':
        'Il manque quelque chose\xa0: {detail}. «\xa0Créer un rapport\xa0» (Paramètres, onglet Récompenses) liste chaque composant.',
    'Choose file...':
        'Choisir un fichier...',
    'There is no X display, so the game window cannot be looked for. Warframe runs through XWayland on a Wayland desktop; if this stays, "Create report" (Settings, tab Rewards) tells more.':
        "Il n'y a pas d'affichage X, la fenêtre du jeu ne peut donc pas être cherchée. Sur un bureau Wayland, Warframe passe par XWayland\xa0; si cela persiste, «\xa0Créer un rapport\xa0» (Paramètres, onglet Récompenses) en dit plus.",
    'No keyboard device can be read, although the "input" group is active. Is a keyboard connected? "Create report" (Settings, tab Rewards) lists what the tool sees.':
        "Aucun clavier n'est lisible, bien que le groupe «\xa0input\xa0» soit actif. Un clavier est-il branché\xa0? «\xa0Créer un rapport\xa0» (Paramètres, onglet Récompenses) liste ce que voit le programme.",
    'The message and the web page are written in English, because other players read them.':
        "Le message et la page web sont écrits en anglais, car d'autres joueurs les lisent.",
    'Booked: 1 × {name}. You now have {count}.':
        'Noté\xa0: 1 × {name}. Vous en avez maintenant {count}.',
    'Undone. You have {count} × {name} again.':
        'Annulé. Vous avez de nouveau {count} × {name}.',
    'You are not missing a part of any Prime set.':
        "Il ne vous manque aucune pièce d'aucun set Prime.",
    'No spare Prime part: every part you hold is still needed by a set of yours.':
        "Aucune pièce Prime en trop\xa0: chaque pièce que vous avez est encore demandée par l'un de vos sets.",
    'Nothing was undone: the number of {name} has changed since.':
        "Rien n'a été annulé\xa0: le nombre de {name} a changé depuis.",
    'You have {held} now and {after} afterwards.':
        'Vous en avez {held} maintenant et {after} ensuite.',
    'Mark 1 {name} as gone?':
        "Retirer 1 {name} de l'inventaire\xa0?",
    'Adds 1 of this part to your stock; Undo above takes it back.':
        'Ajoute 1 de cette pièce à votre stock\xa0; «\xa0Annuler\xa0» ci-dessus le reprend.',
    'Undo':
        'Annuler',
    'Takes this one booking back':
        'Annule cette seule saisie',
    'Nothing to show yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.':
        "Rien à afficher pour l'instant\xa0: les données du jeu ne sont pas téléchargées. Ouvrez Configuration (en bas à gauche) et appuyez sur «\xa0Télécharger les données du jeu\xa0».",
    'Nothing to show yet: no inventory is recorded. Record it on the Import page, or add items by hand under Collection → Add and correct.':
        "Rien à afficher pour l'instant\xa0: aucun inventaire n'est enregistré. Enregistrez-le sur la page Import, ou ajoutez des objets à la main sous Collection → Ajouter et corriger.",
    'Take import back?':
        "Annuler l'import\xa0?",
    'Choose a key...':
        'Choisir une touche...',
    'The lookup failed: {error}':
        'La recherche a échoué\xa0: {error}',
    'Next automatic run: within {minutes} minutes if pictures are missing, and after the next import':
        "Prochaine exécution automatique\xa0: d'ici {minutes} minutes s'il manque des images, et après le prochain import",
    'Marks everything this account has ever levelled to its rank cap, including items levelled and sold long ago. A scan cannot see those — nothing about them is on screen. With your account id in and the switch below on, the tool fetches your profile by itself, once a day.':
        "Marque tout ce que ce compte a déjà monté au rang maximum, y compris les objets montés puis vendus depuis longtemps. Une analyse ne peut pas les voir — rien à leur sujet n'est à l'écran. Avec votre identifiant de compte saisi et l'option ci-dessous activée, le programme récupère lui-même votre profil, 1 fois par jour.",
    'Next automatic fetch: within {minutes} minutes':
        "Prochaine récupération automatique\xa0: d'ici {minutes} minutes",
    'This relic is not in the game data.':
        "Cette relique n'est pas dans les données du jeu.",
    ('riven', 'Rifle'):
        'Fusil',
    ('riven', 'Shotgun'):
        'Fusil à pompe',
    ('riven', 'Pistol'):
        'Pistolet',
    ('riven', 'Melee'):
        'Mêlée',
    ('riven', 'Archgun'):
        'Arch-Fusil',
    ('riven', 'Companion Weapon'):
        'Arme de compagnon',
    ('mission', 'Capture'):
        'Capture',
    ('mission', 'Extermination'):
        'Extermination',
    # -- added by tests/tools/catalogue_sync.py -------------------------------
    'That is not an account id: it has 24 characters, only the digits 0 to 9 and the letters a to f.':
        "Ce n'est pas un identifiant de compte\xa0: il compte 24 caractères, uniquement les chiffres 0 à 9 et les lettres a à f.",
    'yesterday':
        'hier',
    'last update {stamp} ({age})':
        'dernière mise à jour {stamp} ({age})',
    'found, last written {when} ({age})':
        'trouvé, écrit pour la dernière fois {when} ({age})',
    'Vault status refreshed {age}.':
        'Statut du coffre actualisé {age}.',
    'Type the name of an item first.':
        "Saisissez d'abord le nom d'un objet.",
    'Already taken back. The table still shows what the import wrote.':
        "Déjà annulé. Le tableau montre toujours ce que l'import a écrit.",
    'mods':
        'mods',
    'arcanes':
        'arcanes',
    'This deletes every part, item, relic, mod and arcane you own, all mastery, the import history and the dismissed readings.\n\nSettings, the downloaded game data, prices and the riven history stay.\n\nA backup of what is deleted goes to the trash first; "Restore from a backup..." on the Collection page, tab "Add and correct", reads it.\n\nThe tracker then starts again.':
        "Ceci supprime chaque pièce, objet, relique, Mod et Arcane que vous possédez, toute la maîtrise, l'historique des imports et les lectures écartées.\n\nLes réglages, les données du jeu téléchargées, les prix et l'historique des Rivens restent.\n\nUne sauvegarde de ce qui est supprimé va d'abord à la corbeille\xa0; «\xa0Restaurer depuis une sauvegarde...\xa0», sur la page Collection, onglet «\xa0Ajouter et corriger\xa0», la lit.\n\nLe programme redémarre ensuite.",
    'Parts, built items, mastery, relics, mods, arcanes and the readings you have dismissed — everything you put in, and nothing that can be rebuilt from the manifests. Restoring replaces what is recorded.':
        'Pièces, objets fabriqués, maîtrise, reliques, Mods, Arcanes et lectures écartées — tout ce que vous avez saisi, et rien de ce qui peut être reconstruit à partir des fichiers de jeu. La restauration remplace ce qui est enregistré.',
    'This backup is from before mods and arcanes were kept; yours stay as they are.':
        "Cette sauvegarde date d'avant l'enregistrement des Mods et des Arcanes\xa0; les vôtres restent tels quels.",
    'From {source}.':
        'Source\xa0: {source}.',
    ('kind', 'mod'):
        'mod',
    ('kind', 'arcane'):
        'arcane',
    'read from a file':
        "lu d'un fichier",
    '{total} mod(s) and arcane(s) across {rows} kind(s) — {where}':
        'Mods et Arcanes\xa0: {total}, sortes\xa0: {rows} — {where}',
    'warframe.market sent no list of orders':
        "warframe.market n'a envoyé aucune liste d'offres",
    '{total} mod(s) and arcane(s) across {rows} kind(s)':
        'Mods et Arcanes\xa0: {total}, sortes\xa0: {rows}',
    'Rank 0':
        'Rang 0',
    'Max rank':
        'Rang max',
    'Prices of mods and arcanes':
        'Prix des Mods et des Arcanes',
    'Fetch the prices of mods and arcanes by itself':
        'Récupérer automatiquement les prix des Mods et des Arcanes',
    'While the tracker is open it asks warframe.market by itself, one request for each mod or arcane, what you hold first. Prices of Prime parts still come only when you press a button or the reward hotkey.':
        "Tant que le programme est ouvert, il interroge warframe.market de lui-même, une requête par Mod ou Arcane, d'abord pour ce que vous possédez. Les prix des pièces Prime n'arrivent toujours que si vous appuyez sur un bouton ou sur le raccourci de récompense.",
    'Requests a minute, at most':
        'Requêtes par minute, au maximum',
    'Ask for a price again after':
        'Redemander un prix après',
    '{current} of {total} prices are current.':
        '{current} prix sur {total} sont à jour.',
    "warframe.market's item list has no mods or arcanes stored yet.":
        "La liste d'objets de warframe.market enregistrée ne contient encore aucun Mod ni Arcane.",
    'Switched off.':
        'Désactivé.',
    'Asking warframe.market now.':
        'Interroge warframe.market en ce moment.',
    'Paused: warframe.market refused a request less than {age} ago.':
        'En pause\xa0: warframe.market a refusé une requête il y a moins de {age}.',
    'Waiting until {time}: the last request got no answer or failed.':
        "En attente jusqu'à {time}\xa0: la dernière requête est restée sans réponse ou a échoué.",
    'Waiting while a page looks up prices.':
        "En attente pendant qu'une page cherche des prix.",
    'Asking for them one after the other.':
        'Demande les prix un par un.',
    'Waiting: the requests for the rest failed; they are asked again after {age}.':
        'En attente\xa0: les requêtes pour le reste ont échoué\xa0; elles seront refaites après {age}.',
    'Resting: no price is old enough to ask for again.':
        "Au repos\xa0: aucun prix n'est assez ancien pour être redemandé.",
    'Last fetched: {name}, {when}.':
        'Dernier prix récupéré\xa0: {name}, {when}.',
    'Mods':
        'Mods',
    'Arcanes':
        'Arcanes',
    'Mod':
        'Mod',
    'Arcane':
        'Arcane',
    'Copies you can give away: of each mod, everything but one at its highest rank.':
        'Exemplaires que vous pouvez céder\xa0: de chaque Mod, tous sauf 1, celui au rang le plus élevé.',
    'Arcanes you can give away: what goes beyond a full stack of the highest rank.':
        'Arcanes que vous pouvez céder\xa0: ce qui dépasse une pile complète au rang max.',
    'Mods you do not have and warframe.market trades.':
        "Mods que vous n'avez pas et qui s'échangent sur warframe.market.",
    'Arcanes below a full stack of the highest rank, and how many unranked copies are still needed.':
        "Arcanes sans pile complète au rang max, et le nombre d'exemplaires sans rang encore nécessaires.",
    'warframe.market’s list of mods and arcanes is not here yet. It comes by itself while the tracker is open, or press the button above.':
        "La liste des Mods et des Arcanes de warframe.market n'est pas encore là. Elle arrive d'elle-même tant que le programme est ouvert, ou appuyez sur le bouton ci-dessus.",
    'No mod is missing.':
        'Aucun Mod ne manque.',
    'Every arcane is at a full stack.':
        'Chaque Arcane a une pile complète.',
    'Nothing is recorded yet. Enter what you hold on the {page} page under Collection, or read a file in with the command “wf upgrades import FILE”.':
        "Rien n'est encore enregistré. Saisissez ce que vous possédez sur la page {page}, sous Collection, ou lisez un fichier avec la commande «\xa0wf upgrades import FILE\xa0».",
    'Everything spare is under {price}p.':
        'Tout ce qui est en trop vaut moins de {price}p.',
    'No spare mod: of what warframe.market trades, you hold no copy you could give away.':
        "Aucun Mod en trop\xa0: parmi ce qui s'échange sur warframe.market, vous n'avez aucun exemplaire à céder.",
    'No spare arcane: nothing goes beyond a full stack.':
        'Aucun Arcane en trop\xa0: rien ne dépasse une pile complète.',
    'No price for these rows yet. Prices come by themselves while the tracker is open, or press the button below.':
        "Pas encore de prix pour ces lignes. Les prix arrivent d'eux-mêmes tant que le programme est ouvert, ou appuyez sur le bouton ci-dessous.",
    'No price for these rows yet. Press the button below to ask for them.':
        'Pas encore de prix pour ces lignes. Appuyez sur le bouton ci-dessous pour les demander.',
    'Together: {platinum}p. Rows with too few offers are not counted.':
        "Au total\xa0: {platinum}p. Les lignes avec trop peu d'offres ne sont pas comptées.",
    'Which card is gone?':
        'Quelle carte retirer\xa0?',
    'Hide them':
        'Les masquer',
    'Show them':
        'Les afficher',
    'Fetch the market’s item list':
        'Récupérer la liste du marché',
    'Prices fetched in the last {age} are not asked again.':
        'Les prix récupérés depuis {age} ne sont pas redemandés.',
    'Worth':
        'Valeur',
    'Not counted in the total: too few offers for a market price.':
        "Non compté dans le total\xa0: trop peu d'offres pour un prix de marché.",
    'The message is written in English, because other players read it.':
        "Le message est rédigé en anglais, car d'autres joueurs le lisent.",
    'Save as a text file...':
        'Enregistrer en texte...',
    'Save the message as a text file':
        'Enregistrer le message en fichier texte',
    'Markdown (*.md);;All files (*)':
        'Markdown (*.md);;Tous les fichiers (*)',
    'Saved the message to {path}.':
        'Message enregistré dans {path}.',
    'Double-click a row to correct what you hold of it.':
        'Double-cliquez sur une ligne pour corriger ce que vous en possédez.',
    'A ranked arcane counts as the unranked copies it holds.':
        "Un Arcane avec un rang compte pour les exemplaires sans rang qu'il contient.",
    ('special of a mod', 'Requiem'):
        'Requiem',
    ('special of a mod', 'Riven'):
        'Riven',
    ('special of a mod', 'Operator'):
        'Opérateur',
    ('special of a mod', 'Conclave'):
        'Conclave',
    ('special of a mod', 'flawed'):
        'défectueux',
    ('special of a mod', 'hidden'):
        'caché',
    ('special of a mod', 'variant'):
        'variante',
    '{owned} of {total} owned':
        '{owned} sur {total} possédés',
    '{owned} of {total} collected':
        '{owned} sur {total} collectés',
    'read {date}':
        'lu le {date}',
    'Nothing is recorded yet. Double-click a row to enter what you hold, or read a file in with the command “wf upgrades import FILE”.':
        "Rien n'est encore enregistré. Double-cliquez sur une ligne pour saisir ce que vous possédez, ou lisez un fichier avec la commande «\xa0wf upgrades import FILE\xa0».",
    'Owned':
        'Possédés',
    'Missing':
        'Manquants',
    'Search mods...':
        'Chercher des Mods...',
    'Search arcanes...':
        'Chercher des Arcanes...',
    'Max':
        'Max',
    'Have':
        'En stock',
    'Copies':
        'Exemplaires',
    'To max rank':
        "Jusqu'au rang max",
    'rank not known':
        'rang inconnu',
    '×{count} (charges)':
        '×{count} (charges)',
    'charges':
        'charges',
    'Rank {rank}':
        'Rang {rank}',
    '{count} more':
        'encore {count}',
    'done':
        'terminé',
    'done, {count} spare':
        'terminé, {count} en trop',
    'checked {date}':
        'vérifié le {date}',
    '{count} mod(s) and arcane(s)':
        'Mods et Arcanes\xa0: {count}',
    ('mod type', 'Warframe'):
        'Warframe',
    ('mod type', 'Primary'):
        'Principale',
    ('mod type', 'Secondary'):
        'Secondaire',
    ('mod type', 'Melee'):
        'Mêlée',
    ('mod type', 'Stance'):
        'Posture',
    ('mod type', 'Aura'):
        'Aura',
    ('mod type', 'Sentinel'):
        'Sentinelle',
    ('mod type', 'Kavat'):
        'Kavat',
    ('mod type', 'Kubrow'):
        'Kubrow',
    ('mod type', 'Helminth Charger'):
        'Chargeur Helminth',
    ('mod type', 'Archwing'):
        'Archwing',
    ('mod type', 'Arch-Gun'):
        'Arch-Fusil',
    ('mod type', 'Arch-Melee'):
        'Arch-Mêlée',
    ('mod type', 'Railjack'):
        'Railjack',
    ('mod type', 'Parazon'):
        'Parazon',
    ('mod type', 'Requiem'):
        'Requiem',
    ('mod type', 'Riven'):
        'Riven',
    ('mod type', 'Operator'):
        'Opérateur',
    ('mod type', 'Conclave'):
        'Conclave',
    ('mod type', 'Flawed'):
        'Défectueux',
    ('mod type', 'Hidden'):
        'Caché',
    ('mod type', 'Variant'):
        'Variante',
}

PLURALS: dict = {
    ("{n} day ago", "{n} days ago"): ("il y a {n} jour",
         "il y a {n} jours"),
    ("{n} relic still drops it", "{n} relics still drop it"):
        ("encore dans {n} relique",
         "encore dans {n} reliques"),
    ("Open next — {n} relic(s) can drop something you need",
     "Open next — {n} relic(s) can drop something you need"):
        ("À ouvrir ensuite — {n} relique peut donner une pièce manquante",
         "À ouvrir ensuite — {n} reliques peuvent donner une pièce manquante"),
    ("Open next — {shown} of {n} relic(s) can drop something you need",
     "Open next — {shown} of {n} relic(s) can drop something you need"):
        ("À ouvrir ensuite — {shown} sur {n} relique peut donner une pièce manquante",
         "À ouvrir ensuite — {shown} sur {n} reliques peuvent donner une pièce manquante"),
    ("Open now — {n} fissure(s)", "Open now — {n} fissure(s)"):
        ("Ouvertes — {n} fissure",
         "Ouvertes — {n} fissures"),
    ("Ready to build — {n} complete set(s)", "Ready to build — {n} complete set(s)"):
        ("Prêt à fabriquer — {n} set complet",
         "Prêts à fabriquer — {n} sets complets"),
    ("1 picture, {size} MB", "{n} pictures, {size} MB"):
        ("{n} image, {size} MB",
         "{n} images, {size} MB"),
    ("{n} recording", "{n} recordings"):
        ("{n} enregistrement",
         "{n} enregistrements"),
    ("{n} screenshot", "{n} screenshots"):
        ("{n} capture d'écran",
         "{n} captures d'écran"),
    ("{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of.", "{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of."):
        ("{n} pièce est partie à la fonderie\u00a0: cette capture montre des objets finis absents de la précédente, et une fabrication consomme sa recette. Décochez ce dont vous aviez un double.",
         "{n} pièces sont parties à la fonderie\u00a0: cette capture montre des objets finis absents de la précédente, et une fabrication consomme sa recette. Décochez ce dont vous aviez un double."),
    ("{n} tiles", "{n} tiles"):
        ("{n} case",
         "{n} cases"),
    ("{n} row(s) put back as they were.", "{n} row(s) put back as they were."):
        ("{n} ligne remise comme avant.",
         "{n} lignes remises comme avant."),
    ("\"{reading}\"  —  {n} tile(s)", "\"{reading}\"  —  {n} tile(s)"):
        ("«\u00a0{reading}\u00a0»  —  {n} case",
         "«\u00a0{reading}\u00a0»  —  {n} cases"),
    ("{n} tiles claim to be this relic and they cannot all be right — the pictures say which", "{n} tiles claim to be this relic and they cannot all be right — the pictures say which"):
        ("{n} case prétend être cette relique, et elles ne peuvent pas toutes avoir raison — les images le diront",
         "{n} cases prétendent être cette relique, et elles ne peuvent pas toutes avoir raison — les images le diront"),
    ("{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake.", "{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake."):
        ("{n} de ces sortes est libre car son set est déjà maîtrisé (marqué ci-dessous). Le kiosque ne rend rien\u00a0: regardez-y à 2 fois si vous voulez encore en fabriquer un pour lui-même.",
         "{n} de ces sortes sont libres car leur set est déjà maîtrisé (marqués ci-dessous). Le kiosque ne rend rien\u00a0: regardez-y à 2 fois si vous voulez encore en fabriquer un pour lui-même."),
    ("Mastered sets — {total} ducats from {n} set(s)", "Mastered sets — {total} ducats from {n} set(s)"):
        ("Sets maîtrisés — {total} ducats pour {n} set",
         "Sets maîtrisés — {total} ducats pour {n} sets"),
    ("Week of {first} – {last}, published {published} · {n} week collected", "Week of {first} – {last}, published {published} · {n} weeks collected"):
        ("Semaine du {first} – {last}, publiée le {published} · {n} semaine collectée",
         "Semaine du {first} – {last}, publiée le {published} · {n} semaines collectées"),
    ("{n} more set(s) miss more than {limit} parts; 0 lists them all.", "{n} more set(s) miss more than {limit} parts; 0 lists them all."):
        ("À {n} autre set il manque plus de {limit} pièces\u00a0; 0 les liste tous.",
         "À {n} autres sets il manque plus de {limit} pièces\u00a0; 0 les liste tous."),
    ("Saved {n} row(s) to {path}.", "Saved {n} row(s) to {path}."):
        ("{n} ligne enregistrée dans {path}.",
         "{n} lignes enregistrées dans {path}."),
    ("{n} price(s) here are older than {age}.", "{n} price(s) here are older than {age}."):
        ("{n} prix ici date de plus de {age}.",
         "{n} prix ici datent de plus de {age}."),
    ("{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again.", "{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again."):
        ("{n} prix ici a été enregistré par une ancienne version du programme\u00a0; une recherche le redemande.",
         "{n} prix ici ont été enregistrés par une ancienne version du programme\u00a0; une recherche les redemande."),
    ("First fetches warframe.market's item list once: {n} part(s) are not in the stored one.", "First fetches warframe.market's item list once: {n} part(s) are not in the stored one."):
        ("Récupère d'abord 1 fois la liste d'objets de warframe.market\u00a0: {n} pièce manque dans celle enregistrée.",
         "Récupère d'abord 1 fois la liste d'objets de warframe.market\u00a0: {n} pièces manquent dans celle enregistrée."),
    ("{count} of {n} parts have no price yet; Look up platinum prices asks for them.", "{count} of {n} parts have no price yet; Look up platinum prices asks for them."):
        ("Sans prix pour l'instant\u00a0: {count} pièce sur {n}\u00a0; «\u00a0Chercher les prix en Platinum\u00a0» les demande.",
         "Sans prix pour l'instant\u00a0: {count} pièces sur {n}\u00a0; «\u00a0Chercher les prix en Platinum\u00a0» les demande."),
    ("{count} of {n} parts are not traded on warframe.market.", "{count} of {n} parts are not traded on warframe.market."):
        ("Non échangées sur warframe.market\u00a0: {count} pièce sur {n}.",
         "Non échangées sur warframe.market\u00a0: {count} pièces sur {n}."),
    ("{count} of {n} parts had no seller on warframe.market at the last lookup.", "{count} of {n} parts had no seller on warframe.market at the last lookup."):
        ("Sans vendeur sur warframe.market à la dernière recherche\u00a0: {count} pièce sur {n}.",
         "Sans vendeur sur warframe.market à la dernière recherche\u00a0: {count} pièces sur {n}."),
    ("{count} hour", "{count} hours"):
        ("{count} heure",
         "{count} heures"),
    ("dative", "{count} hour", "{count} hours"):
        ("{count} heure",
         "{count} heures"),
    # -- words for a first-time user, window sizes -----------------------------
    ('{n} row(s) left alone: changed since this import.', '{n} row(s) left alone: changed since this import.'):
        ('{n} ligne laissée telle quelle\xa0: modifiée depuis cet import.',
         '{n} lignes laissées telles quelles\xa0: modifiées depuis cet import.'),
    ('{n} row(s) already stood as before this import.', '{n} row(s) already stood as before this import.'):
        ('{n} ligne était déjà comme avant cet import.',
         '{n} lignes étaient déjà comme avant cet import.'),
    ('{n} mastery mark(s) kept: another import recorded them too.', '{n} mastery mark(s) kept: another import recorded them too.'):
        ("{n} marque de maîtrise conservée\xa0: un autre import l'a aussi enregistrée.",
         '{n} marques de maîtrise conservées\xa0: un autre import les a aussi enregistrées.'),
    ('inventory import {n} day old', 'inventory import {n} days old'):
        ('inventaire importé il y a {n} jour',
         'inventaire importé il y a {n} jours'),
    ('mastery import {n} day old', 'mastery import {n} days old'):
        ('maîtrise importée il y a {n} jour',
         'maîtrise importée il y a {n} jours'),
    ('vault status {n} day old', 'vault status {n} days old'):
        ('statut du coffre vieux de {n} jour',
         'statut du coffre vieux de {n} jours'),
    ('{n} copy stays for its recipe.', '{n} copies stay for its recipe.'):
        ('{n} exemplaire reste pour sa recette.',
         '{n} exemplaires restent pour sa recette.'),
    ('Mark {n} spare {name} as gone?', 'Mark all {n} spare {name} as gone?'):
        ("Retirer {n} {name} en trop de l'inventaire\xa0?",
         "Retirer les {n} {name} en trop de l'inventaire\xa0?"),
    ('{n} reading was never opened and will be skipped rather than guessed at.', '{n} readings were never opened and will be skipped rather than guessed at.'):
        ("{n} lecture n'a jamais été ouverte et sera ignorée plutôt que devinée.",
         "{n} lectures n'ont jamais été ouvertes et seront ignorées plutôt que devinées."),
    ('It is your only spare copy. What its set still needs stays on the shelf.', '1 of your {n} spare copies goes. What its set still needs stays on the shelf.'):
        ("Vous n'avez que {n} exemplaire en trop, et il part. Ce que son set demande encore reste en stock.",
         '1 de vos {n} exemplaires en trop part. Ce que son set demande encore reste en stock.'),
    ('{n} row(s) will be put back as they were.', '{n} row(s) will be put back as they were.'):
        ('{n} ligne sera remise comme avant.',
         '{n} lignes seront remises comme avant.'),
    ('{n} row(s) will be left alone: changed since this import.', '{n} row(s) will be left alone: changed since this import.'):
        ('{n} ligne restera telle quelle\u00a0: modifiée depuis cet import.',
         '{n} lignes resteront telles quelles\u00a0: modifiées depuis cet import.'),
    ('{n} row(s) already stand as before this import.', '{n} row(s) already stand as before this import.'):
        ('{n} ligne est déjà comme avant cet import.',
         '{n} lignes sont déjà comme avant cet import.'),
    ('{n} mastery mark(s) will be kept: another import recorded them too.', '{n} mastery mark(s) will be kept: another import recorded them too.'):
        ("{n} marque de maîtrise sera conservée\u00a0: un autre import l'a aussi enregistrée.",
         '{n} marques de maîtrise seront conservées\u00a0: un autre import les a aussi enregistrées.'),
    ('{n} copy', '{n} copies'):
        ('{n} exemplaire',
         '{n} exemplaires'),
    ('{price}p (only {n} offer)', '{price}p (only {n} offers)'):
        ('{price}p (seulement {n} offre)',
         '{price}p (seulement {n} offres)'),
    ('only {n} offer', 'only {n} offers'):
        ('seulement {n} offre',
         'seulement {n} offres'),
    ('Old prices: {n} row here was checked more than {age} ago, the oldest on {date}. Do not take it for today’s price.', 'Old prices: {n} rows here were checked more than {age} ago, the oldest on {date}. Do not take them for today’s prices.'):
        ("Anciens prix\xa0: {n} ligne ici a été vérifiée il y a plus de {age}, la plus ancienne le {date}. Ne la prenez pas pour un prix d'aujourd'hui.",
         "Anciens prix\xa0: {n} lignes ici ont été vérifiées il y a plus de {age}, la plus ancienne le {date}. Ne les prenez pas pour des prix d'aujourd'hui."),
    ('{n} row here shows a price that came with the program, checked {dates}.', '{n} rows here show a price that came with the program, checked {dates}.'):
        ('{n} ligne ici affiche un prix fourni avec le programme, vérifié {dates}.',
         '{n} lignes ici affichent un prix fourni avec le programme, vérifié {dates}.'),
    ('{n} copy under {price}p is listed as well.', '{n} copies under {price}p are listed as well.'):
        ('{n} exemplaire à moins de {price}p figure aussi dans la liste.',
         '{n} exemplaires à moins de {price}p figurent aussi dans la liste.'),
    ('{n} more copy under {price}p', '{n} more copies under {price}p'):
        ('{n} exemplaire de plus à moins de {price}p',
         '{n} exemplaires de plus à moins de {price}p'),
    ('{n} full stack {price}p', '{n} full stacks {price}p each'):
        ('{n} pile complète {price}p',
         '{n} piles complètes à {price}p chacune'),
}
