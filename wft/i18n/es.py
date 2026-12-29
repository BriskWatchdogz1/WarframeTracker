"""The Spanish texts of the interface (`wft.i18n`): the English text is the key.

Neutral Spanish. The words for the game's things are the Spanish game's own
(reliquia, plano, ducados, Fisura del Vacío, mod agrietado, fundición); the
reader is addressed with "tú". Names of items, relics and missions never stand
here. A key with a second meaning is `(context, english)`; a plural is
`(one, other)`. Tab names of the game without a known Spanish form stay English.
"""

TEXTS: dict = {
    # -- the window ---------------------------------------------------------
    "Playing": "Jugando",
    "Rewards": "Recompensas",
    "Fissures": "Fisuras",
    "Plan": "Plan",
    "Overlays": "Overlays",
    "Collection": "Colección",
    "Ducats": "Ducados",
    "Rivens": "Agrietados",
    "Import": "Importar",
    "Trading": "Comercio",
    "I want": "Busco",
    "I offer": "Ofrezco",
    "Setup": "Preparación",
    "Settings": "Ajustes",
    "{page} — under construction": "{page}: en construcción",
    "relic & inventory helper": "ayuda para reliquias e inventario",
    '<b>Version {new} is available</b> (you have {current}). <a href="{page}">Release page</a> - how to install it: <b>{chapter}</b> in the guide ({guide}).':
        "<b>Ya está disponible la versión {new}</b> (tienes la {current}). <a href=\"{page}\">Página de la versión</a> - cómo instalarla: <b>{chapter}</b> en la guía ({guide}).",
    "This is the portable download: take the file with <b>portable</b> in its name.":
        "Esta es la descarga portátil: elige el archivo que tenga <b>portable</b> en el nombre.",
    "{count} part(s)": "piezas: {count}",
    "{count} built": "construidos: {count}",
    "{count} relic(s)": "reliquias: {count}",
    "{mastered} of {total} mastered": "{mastered} de {total} dominados",
    "inventory import from today": "inventario importado hoy",
    "inventory never imported": "inventario nunca importado",
    "mastery import from today": "maestría importada hoy",
    "mastery import not recorded yet": "importación de maestría sin registrar",
    "vault status from today": "estado de bóveda de hoy",
    "vault status never fetched": "estado de bóveda nunca descargado",

    # -- the reward screen --------------------------------------------------
    "TAKE {position} — {name}": "ELIGE {position} — {name}",
    "NOTHING WORTH TAKING": "NADA VALE LA PENA",
    "TAKE THIS": "ELIGE ESTA",
    "initial selection": "selección inicial",
    "new pick: platinum price": "nueva: precio en Platinum",
    "Could not read the reward screen": "No se pudo leer la pantalla de recompensas",
    "Open Warframe Tracker to see what happened.":
        "Abre Warframe Tracker para ver qué pasó.",
    "I took this   ({position})": "Elegí esto   ({position})",
    "already mastered": "ya dominado",
    "not mastered yet": "sin dominar",
    "{ducats} ducats": "{ducats} ducados",
    "{owned}/{total} pieces": "{owned}/{total} piezas",
    "needs {part}": "falta: {part}",
    "needs {count} other pieces": "faltan otras {count} piezas",
    "your relics give ~{chance:.0%}": "tus reliquias dan ~{chance:.0%}",
    "FORMA": "FORMA",
    "NOT RECOGNISED": "NO RECONOCIDO",
    "MISSING": "TE FALTA",
    "COMPLETES SET": "COMPLETA EL SET",
    "{owned}/{total} parts": "{owned}/{total} piezas",
    "NO OTHER SOURCE": "SIN OTRA FUENTE",
    "SCARCE": "ESCASO",
    "BUILT": "CONSTRUIDO",
    "OWNED": "TIENES",
    "OWNED ×{count}": "TIENES ×{count}",
    "platinum: {price}": "Platinum: {price}",
    "{line}  ·  often sold": "{line}  ·  se vende mucho",
    "{line}  ·  rarely sold": "{line}  ·  se vende poco",
    "waiting": "esperando",
    "no seller": "sin vendedor",
    "not tradable": "no comerciable",
    "market unreachable": "mercado inaccesible",
    "lookups paused": "consultas en pausa",
    "just now": "ahora mismo",
    "{minutes} min ago": "hace {minutes} min",
    "{hours} h ago": "hace {hours} h",

    # -- the reasons of a recommendation -----------------------------------
    "Forma": "Forma",
    "not recognised": "no reconocido",
    "missing": "te falta",
    "owned {count}/{wanted}": "tienes {count}/{wanted}",
    "{item} wants {count}": "{item} necesita {count}",
    "needed for {item}": "necesario para {item}",
    "completes the set ({total} parts)": "completa el conjunto ({total} piezas)",
    "no relic drops it and you hold none":
        "ninguna reliquia la suelta y no tienes ninguna",
    "scarce — your relics give ~{chance:.0%}":
        "escaso: tus reliquias dan ~{chance:.0%}",
    "scarce — {count} relic still drops it":
        "escaso: aún la suelta(n) {count} reliquia(s)",
    "vault status unknown": "estado de bóveda desconocido",
    "owned": "en propiedad",
    "owned x{count}": "en propiedad x{count}",
    "{item} already built": "{item} ya construido",
    "{reason}, {ducats} ducats": "{reason}, {ducats} ducados",
    "nothing recognised": "nada reconocido",
    "nothing worth taking": "nada vale la pena",
    "{name} — {reason}": "{name} — {reason}",
    "{headline}   (or {name} for {ducats} ducats)":
        "{headline}   (o {name} por {ducats} ducados)",

    # -- why a part is on offer (Ducats) -------------------------------------
    "spare copy": "sobrante",
    "set built": "conjunto construido",
    "whole set": "conjunto entero",
    "mastered": "dominado",

    # -- the Setup page ------------------------------------------------------
    "What the tool needs before it can read a reward screen. The first three steps are required; the others only help.":
        "Lo que el programa necesita para poder leer una pantalla de recompensas. Los 3 primeros pasos son obligatorios; los demás solo ayudan.",
    "Open the guide": "Abrir la guía",
    "{pdf} is only in the release archive; this opens its source, {source}.":
        "{pdf} solo está en el paquete de la versión; aquí se abre su fuente, {source}.",
    "There is no guide in this folder. {pdf} comes with the release archive.":
        "No hay guía en esta carpeta. {pdf} viene con el paquete de la versión.",
    "GUIDE.pdf": "GUIDE.pdf",
    "docs/GUIDE.md": "docs/GUIDE.md",
    "How to update": "How to update",
    "The desktop did not open {name}. Open the file yourself: {path}":
        "El escritorio no abrió {name}. Abre el archivo tú mismo: {path}",
    "Game data": "Datos del juego",
    "Keyboard access": "Acceso al teclado",
    "Hotkey": "Tecla rápida",
    "Game log (EE.log)": "Registro del juego (EE.log)",
    "Game window": "Ventana del juego",
    "First reward screen": "Primera pantalla de recompensas",
    "Your inventory": "Tu inventario",
    "Program parts": "Componentes",
    "Done": "Listo",
    "To do": "Pendiente",
    "Note": "Nota",
    "Check": "Revisar",
    "Done.": "Listo.",
    "Failed: {message}": "Error: {message}",
    "{done} of {total} required steps done. Next: {step}.":
        "{done} de {total} pasos obligatorios hechos. Siguiente: {step}.",
    "All required steps are done. Start a relic mission in Warframe and press {key} on the reward screen; the result appears on the Rewards page.":
        "Todos los pasos obligatorios están hechos. Empieza una misión de reliquias en Warframe y presiona {key} en la pantalla de recompensas; el resultado aparece en la página Recompensas.",
    "today": "hoy",
    "Game data is loaded (last updated {stamp}, {age}).":
        "Los datos del juego están cargados (última actualización {stamp}, {age}).",
    "That is older than {days} days; the button fetches what is new.":
        "Tienen más de {days} días; el botón descarga las novedades.",
    "Download game data": "Descargar datos del juego",
    "Update game data": "Actualizar datos del juego",
    "The tool needs the names of Warframe's items and relics to recognise what the reward screen shows. The button downloads them from Digital Extremes, the game's maker. It needs an internet connection.":
        "El programa necesita los nombres de los objetos y reliquias de Warframe para reconocer lo que muestra la pantalla de recompensas. El botón los descarga de Digital Extremes, el creador del juego. Necesita conexión a internet.",
    "The last attempt failed: {error}. Check the connection and press the button again.":
        "El último intento falló: {error}. Revisa la conexión y presiona el botón otra vez.",
    "The bundled parts load, and the system has what they borrow from it.":
        "Los componentes incluidos cargan y el sistema tiene lo que toman prestado de él.",
    "The tool can read the keyboard, so it hears your hotkey while Warframe is in front.":
        "El programa puede leer el teclado, así que oye tu tecla rápida mientras Warframe está en primer plano.",
    'You are in the "input" group, but this login session started before that. Log out of the desktop and log in again, once. Nothing else is needed.':
        "Estás en el grupo “input”, pero esta sesión empezó antes. Cierra la sesión del escritorio y vuelve a entrar, 1 vez. No hace falta nada más.",
    'Linux only lets a program read raw key presses if your user is in the "input" group. The tool needs that to hear the hotkey while Warframe has the focus. That is a wide permission: every program you run can then read all keystrokes. Run this command once in a terminal, then log out of the desktop and log in again:':
        "Linux solo permite que un programa lea directamente las pulsaciones de teclas si tu usuario está en el grupo “input”. El programa lo necesita para oír la tecla rápida mientras Warframe tiene el foco. Es un permiso amplio: cualquier programa que ejecutes podrá leer todo lo que teclees. Ejecuta este comando 1 vez en una terminal y después cierra la sesión del escritorio y vuelve a entrar:",
    "The bundled Python package evdev does not load, so the tool cannot read keys. Unpack the archive again and run ./install.sh from it.":
        "El paquete de Python evdev incluido no carga, así que el programa no puede leer teclas. Descomprime el archivo otra vez y ejecuta ./install.sh desde ahí.",
    "The Python package python-evdev is not installed, so the tool cannot read keys. ./install.sh installs it; so does the package manager (package name: python-evdev).":
        "El paquete de Python python-evdev no está instalado, así que el programa no puede leer teclas. ./install.sh lo instala; también el gestor de paquetes (nombre del paquete: python-evdev).",
    "Copy": "Copiar",
    "The hotkey is {key}. Press it on the reward screen while Warframe is in front. You can choose another key at any time.":
        "La tecla rápida es {key}. Presiónala en la pantalla de recompensas mientras Warframe está en primer plano. Puedes elegir otra cuando quieras.",
    "Choose the key you will press on Warframe's reward screen, for example F8 or Pause. Pick one the game does not use. Press the button, then the key.":
        "Elige la tecla que presionarás en la pantalla de recompensas de Warframe, por ejemplo F8 o Pause. Elige una que el juego no use. Presiona el botón y después la tecla.",
    '"{key}" is not a key name the tool knows. Press the button and then the key, instead of typing it.':
        "“{key}” no es un nombre de tecla que el programa conozca. Presiona el botón y después la tecla, en lugar de escribirlo.",
    "{key} is set, but it cannot be checked without python-evdev (see Keyboard access).":
        "{key} está configurada, pero no se puede comprobar sin python-evdev (ver Acceso al teclado).",
    "Found, last written {when}. With it the tool knows which relics your squad opened.":
        "Encontrado, escrito por última vez {when}. Con él, el programa sabe qué reliquias abrió tu escuadrón.",
    "The game log is not where the settings say, but the tool found it in your Steam libraries. Use it, and the tool knows which relics your squad opened.":
        "El registro del juego no está donde dicen los ajustes, pero el programa lo encontró en tus bibliotecas de Steam. Úsalo y el programa sabrá qué reliquias abrió tu escuadrón.",
    "Found elsewhere": "En otra ruta",
    "The tool did not find the game log at the path in the settings (below). Warframe writes it when it runs, so start the game once. If the game is not installed through Steam, or sits in an unusual place, choose the file yourself. Without it the tool still works, but it is less sure about the names.":
        "El programa no encontró el registro del juego en la ruta de los ajustes (abajo). Warframe lo escribe mientras se ejecuta, así que abre el juego 1 vez. Si el juego no está instalado con Steam, o está en un lugar poco habitual, elige el archivo tú mismo. Sin él, el programa funciona igual, pero está menos seguro de los nombres.",
    "Not found": "No encontrado",
    "Use this file": "Usar este archivo",
    "Could not save: {error}": "No se pudo guardar: {error}",
    "Choose Warframe's EE.log": "Elige el EE.log de Warframe",
    "Log files (*.log);;All files (*)": "Archivos de registro (*.log);;Todos los archivos (*)",
    "Warframe is running and the tool finds its window ({width}x{height}).":
        "Warframe está en ejecución y el programa encuentra su ventana ({width}x{height}).",
    "Start Warframe to check that the tool finds its window. This is only a check, nothing is needed here.":
        "Abre Warframe para comprobar que el programa encuentra su ventana. Es solo una comprobación, aquí no hay que hacer nada.",
    "Not running": "No se ejecuta",
    "No display": "Sin pantalla X",
    "The game window could not be looked for: {detail}":
        "No se pudo buscar la ventana del juego: {detail}",
    "press {key}": "presiona {key}",
    "press your hotkey": "presiona tu tecla rápida",
    "Do a relic run and {press} on the reward screen. The tool reads it and shows here how many names it recognised. Nothing needs setting up for this: calibrate only if the names come out wrong, the default regions fit a 16:9 window.":
        "Juega una misión de reliquias y {press} en la pantalla de recompensas. El programa la lee y muestra aquí cuántos nombres reconoció. No hay que configurar nada: calibra solo si los nombres salen mal; las zonas predeterminadas sirven para una ventana 16:9.",
    "Waiting": "Esperando",
    "{recognised} of {total} names recognised ({age}). There is nothing to calibrate unless names you can read on the reward screen come out wrong.":
        "{recognised} de {total} nombres reconocidos ({age}). No hay nada que calibrar salvo que salgan mal nombres que tú sí puedes leer en la pantalla de recompensas.",
    "The last reward screen could not be read":
        "No se pudo leer la última pantalla de recompensas",
    "0 of {total} names recognised on the last reward screen":
        "0 de {total} nombres reconocidos en la última pantalla de recompensas",
    "{what} ({age}). If it was a reward screen and you can read the names on it, the tool is probably looking in the wrong place; calibrating on this very screen takes one dragged box. If it was not a reward screen, press the hotkey on one instead.":
        "{what} ({age}). Si era una pantalla de recompensas y puedes leer sus nombres, el programa probablemente está mirando en el lugar equivocado; calibrar con esta misma pantalla solo exige arrastrar 1 recuadro. Si no era una pantalla de recompensas, presiona la tecla rápida en una.",
    "Calibrate with this screen": "Calibrar con esta pantalla",
    "Import your inventory. Without it the tool does not know what you already have, so it cannot say which reward you still need. The Import page reads a recording or screenshots of your inventory: Choose recording... or Choose folder...":
        "Importa tu inventario. Sin él, el programa no sabe lo que ya tienes, así que no puede decir qué recompensa te falta. La página Importar lee una grabación o capturas de pantalla de tu inventario: “Elegir grabación...” o “Elegir carpeta...”",
    "Not yet": "Todavía no",
    "Import your inventory": "Importar tu inventario",
    "{detail}. A new import replaces these numbers.":
        "{detail}. Una nueva importación reemplaza estas cifras.",
    "Import again": "Importar otra vez",

    # -- what readiness and its helpers find (Setup, `wf doctor` in English) --
    "not found ({hint})": "no encontrado ({hint})",
    "could not run tesseract --list-langs": "no se pudo ejecutar tesseract --list-langs",
    "language data present": "datos de idioma presentes",
    "missing ({hint})": "falta ({hint})",
    "not found ({hint}): no desktop notification":
        "no encontrado ({hint}): sin notificación de escritorio",
    "not found: the game window cannot be captured":
        "no encontrado: no se puede capturar la ventana del juego",
    "does not load: {error}": "no carga: {error}",
    "the window may not open on a Wayland desktop":
        "puede que la ventana no se abra en un escritorio Wayland",
    "the overlays will not work": "los overlays no funcionarán",
    "{file} is not there: {effect}": "falta {file}: {effect}",
    "its system libraries cannot be checked (no ldd)":
        "no se pueden comprobar sus bibliotecas del sistema (sin ldd)",
    "system libraries missing: {libraries} - {effect}":
        "faltan bibliotecas del sistema: {libraries} - {effect}",
    "system libraries present": "bibliotecas del sistema presentes",
    "all parts present": "todos los componentes presentes",
    "{name}: {text}": "{name}: {text}",
    "part of this download: unpack the archive again":
        "parte de esta descarga: descomprime el archivo otra vez",
    "package {package}": "paquete {package}",
    "'{package}' of your system, not part of this download":
        "“{package}” de tu sistema, no forma parte de esta descarga",
    "download the game data": "descarga los datos del juego",
    "not built yet - Setup -> Download game data":
        "aún sin crear - Preparación -> Descargar datos del juego",
    "built, but no update time recorded": "creado, pero sin hora de actualización registrada",
    "{detail}, older than the {days}-day reminder":
        "{detail}, más antiguo que el aviso de {days} días",
    "python-evdev missing": "falta python-evdev",
    "install python-evdev": "instala python-evdev",
    "{count} readable input device(s)": "{count} dispositivo(s) de entrada legible(s)",
    "member of 'input', but not active yet - log out and back in":
        "miembro de 'input', pero aún sin activar: cierra sesión y vuelve a entrar",
    "log out and back in so keyboard access starts":
        "cierra sesión y vuelve a entrar para activar el acceso al teclado",
    "not a member of 'input'; the hotkey cannot read input devices":
        "no es miembro de 'input'; la tecla rápida no puede leer los dispositivos de entrada",
    "give yourself keyboard access": "date acceso al teclado",
    "no readable key device": "ningún dispositivo de teclas legible",
    "no keyboard device could be read": "no se pudo leer ningún teclado",
    "none configured": "ninguna configurada",
    "choose a hotkey": "elige una tecla rápida",
    "{key} (not validated, python-evdev missing)":
        "{key} (sin validar, falta python-evdev)",
    "choose the hotkey again": "elige la tecla rápida otra vez",
    "not found at {path}": "no se encontró en {path}",
    "no DISPLAY, cannot look": "sin DISPLAY, no se puede buscar",
    "not found - game not running?": "no encontrado: ¿el juego no se está ejecutando?",
    "nothing imported yet": "aún no se ha importado nada",
    "import your inventory": "importa tu inventario",
    "date unknown": "fecha desconocida",
    'KDE holds notifications back while a fullscreen window has focus, so the recommendation does not appear while the game is in front. To change that: System Settings > Notifications, Do Not Disturb mode, Enable automatically: untick "While a fullscreen application is focused".':
        "KDE retiene las notificaciones mientras una ventana a pantalla completa tiene el foco, así que la recomendación no aparece con el juego en primer plano. Para cambiarlo: System Settings > Notifications, Do Not Disturb mode, Enable automatically: desmarca “While a fullscreen application is focused”.",
    "English": "Inglés",
    "German": "Alemán",
    "French": "Francés",
    "Spanish": "Español",
    "Italian": "Italiano",
    "Portuguese": "Portugués",
    "Polish": "Polaco",
    "Turkish": "Turco",
    "The {language} names of the game are not downloaded yet; update the game data":
        "Los nombres del juego en {language} aún no están descargados; actualiza los datos del juego",
    "Tesseract's {language} data is missing ({hint})":
        "Faltan los datos de {language} de Tesseract ({hint})",

    # -- shared building blocks ----------------------------------------------
    "All": "Todo",
    "click to show": "clic para ver",

    # -- the Rewards page ----------------------------------------------------
    "Open Setup": "Abrir Preparación",
    "Best on your shelf": "Lo mejor que tienes",
    "Closest to finishing": "Lo más cerca de completar",
    'Which did you take?  ·  press "I took this" on its card':
        "¿Cuál elegiste?  ·  presiona “Elegí esto” en su tarjeta",
    "or type what you took": "o escribe lo que elegiste",
    "Which relic was yours?": "¿Cuál era tu reliquia?",
    "Which {relic} did you refine?": "¿Qué {relic} refinaste?",
    "Which {relic} was yours?": "¿Qué {relic} era la tuya?",
    '<a href="folder">Picture kept: {name}</a>':
        "<a href=\"folder\">Imagen guardada: {name}</a>",
    "Not ready  ·  {todo}": "Falta preparar  ·  {todo}",
    "Ready  ·  press {key} on the reward screen":
        "Listo  ·  presiona {key} en la pantalla de recompensas",
    "No relic recorded here can drop a piece you still need. Import your relics, or this page will only ever be useful after the run rather than before it.":
        "Ninguna reliquia registrada aquí puede soltar una pieza que aún necesites. Importa tus reliquias o esta página solo servirá después de la misión en lugar de antes.",
    "vaulted": "en la bóveda",
    "<span style='color:{good}'>{percent}</span> chance of a part you need · <span style='color:{dim}'>{wants}</span>":
        "<span style='color:{good}'>{percent}</span> de probabilidad de una pieza que necesitas · <span style='color:{dim}'>{wants}</span>",
    "Nothing is close to finished. Import your inventory and this fills itself in.":
        "Nada está cerca de completarse. Importa tu inventario y esto se rellena solo.",
    "no {name} is recorded as held": "no consta que tengas {name}",
    "none of the relics in play is recorded as held":
        "no consta que tengas ninguna de las reliquias en juego",
    "{feedback}  ·  no relic taken off the shelf — {reason}":
        "{feedback}  ·  no se restó ninguna reliquia: {reason}",
    "{feedback}  ·  run as {relic}": "{feedback}  ·  usada como {relic}",
    "{feedback}  ·  no click seen, taken as your own card": "{feedback}  ·  ningún clic visto, tomada como tu propia tarjeta",
    "RESCAN — {hotkey}": "REESCANEAR — {hotkey}",
    "RESCAN": "REESCANEAR",
    "The last one was never recorded — nothing was added for it. ({name} was the pick.)":
        "La anterior nunca se registró: no se añadió nada. (La elegida era {name}.)",
    "None of them read. If this keeps happening the capture is looking in the wrong place — Settings → Capture → Calibrate reward regions.":
        "No se pudo leer ninguna. Si sigue pasando, la captura está mirando en el lugar equivocado: Ajustes → Captura → Calibrar zonas de recompensas.",
    "{advice}  Saw: {seen}": "{advice}  Se vio: {seen}",
    "Nothing on this screen was recognised. If you can read the names on it yourself, the regions are probably not where your screen has them: calibrating on this very screen takes one dragged box. If it was not a reward screen, ignore this.":
        "No se reconoció nada en esta pantalla. Si tú puedes leer los nombres, probablemente las zonas no están donde los muestra tu pantalla: calibrar con esta misma pantalla solo exige arrastrar 1 recuadro. Si no era una pantalla de recompensas, ignóralo.",
    "This screen could not be read. If it was a reward screen, calibrating on this very screen takes one dragged box; if not, ignore this.":
        "No se pudo leer esta pantalla. Si era una pantalla de recompensas, calibrar con esta misma pantalla solo exige arrastrar 1 recuadro; si no, ignóralo.",
    "Not recognised — type the name instead.":
        "No reconocido: escribe el nombre.",
    "Recorded: {name} (+1)": "Registrado: {name} (+1)",
    "Recorded: {name}": "Registrado: {name}",
    "Clicking another card moves this rather than adding to it.":
        "Si haces clic en otra tarjeta, esto se mueve a ella en lugar de sumarse.",
    "No part called {typed} — closest is {closest}":
        "No hay ninguna pieza llamada {typed}; la más parecida es {closest}",
    "No part called {typed}": "No hay ninguna pieza llamada {typed}",

    # -- the capture and hotkey checks (Settings) ----------------------------
    "Relic": "Reliquia",
    "Relics in play": "Reliquias en juego",
    "The Rewards page fills when the hotkey reads a reward screen. This shows what it is doing and lets you test it without waiting for a reward screen.":
        "La página Recompensas se llena cuando la tecla rápida lee una pantalla de recompensas. Esto muestra lo que está haciendo y te deja probarlo sin esperar una pantalla de recompensas.",
    "The panel could not be created — check the log printed at startup. Nothing on this page will work until that is fixed.":
        "No se pudo crear el panel; revisa el registro que se imprimió al inicio. Nada de esta página funcionará hasta que se arregle.",
    "(not configured)": "(sin configurar)",
    "(not set)": "(sin definir)",
    "checking…": "comprobando…",
    "Trigger test capture": "Hacer captura de prueba",
    "Log": "Registro",
    "found, {width}x{height}": "encontrada, {width}x{height}",
    "the log names relics this database does not know — run an update":
        "el registro nombra reliquias que esta base de datos no conoce: ejecuta una actualización",
    "none in the log yet — matching falls back to every prime part, which still works but is less certain":
        "todavía ninguna en el registro: se compara con todas las piezas Prime, lo que funciona igual pero es menos seguro",
    "log unreadable: {error}": "registro ilegible: {error}",
    "{detail} — Setup tests that the key arrives. If it does nothing in the game, the button below bypasses it.":
        "{detail}. Preparación comprueba que llega la tecla. Si no hace nada en el juego, el botón de abajo la evita.",
    "{detail} — choose it on the Setup page":
        "{detail}: elígela en la página Preparación",

    # -- one relic -----------------------------------------------------------
    "Common": "Común",
    "Uncommon": "Poco común",
    "Rare": "Rara",
    "not tracked": "sin seguimiento",
    "NEED  {held} of {need}": "NECESITAS  {held} de {need}",
    "built": "construido",
    "have {held} of {need}": "tienes {held} de {need}",
    "have {held}": "tienes {held}",
    "vaulted — no more of these will drop": "en la bóveda: ya no saldrán más",
    "available — still drops": "disponible: aún sale",
    "{count} held": "tienes {count}",
    "none held": "no tienes ninguna",
    "odds shown for {refinement}": "probabilidades mostradas para {refinement}",
    "On the shelf: {spread}": "En tu inventario: {spread}",
    "Reward": "Recompensa",
    "Belongs to": "Pertenece a",
    "Rarity": "Rareza",
    "Chance": "Probabilidad",
    "You": "Tú",
    "(unresolved)": "(sin resolver)",

    # -- choosing the key ----------------------------------------------------
    "Test the key": "Probar la tecla",
    "Cancelled.": "Cancelado.",
    "Cancel": "Cancelar",
    "Stop testing": "Detener prueba",
    "Press the key you want to use, now. {key} cancels.":
        "Presiona ahora la tecla que quieres usar. {key} cancela.",
    "Choose a key first.": "Primero elige una tecla.",
    "Press {key} now to check that it arrives.":
        "Presiona {key} ahora para comprobar que llega.",
    "Received {name}. This key arrives.": "Se recibió {name}. Esta tecla llega.",
    "That was {name}; the hotkey is {key}. Press {key}.":
        "Eso fue {name}; la tecla rápida es {key}. Presiona {key}.",
    "Could not save the key: {error}": "No se pudo guardar la tecla: {error}",
    "{name} is saved. Press it now to check that it arrives.":
        "{name} se guardó. Presiónala ahora para comprobar que llega.",
    '{problem} Setup, "Keyboard access", says what to do.':
        "{problem} Preparación, “Acceso al teclado”, dice qué hacer.",
    "No key was pressed. Try again.":
        "No se presionó ninguna tecla. Inténtalo de nuevo.",
    'No key was pressed. Press "Test the key" to try again.':
        "No se presionó ninguna tecla. Presiona “Probar la tecla” para intentarlo de nuevo.",
    "python-evdev is not installed, so keys cannot be read":
        "python-evdev no está instalado, así que no se pueden leer teclas",
    "cannot list input devices ({error})":
        "no se pueden listar los dispositivos de entrada ({error})",
    "no readable input device — is this account in the 'input' group?":
        "ningún dispositivo de entrada legible: ¿esta cuenta está en el grupo 'input'?",
    "Game window not found (class {name}).":
        "No se encontró la ventana del juego (clase {name}).",

    # -- the overlay ---------------------------------------------------------
    "The overlay could not open its socket: {error}":
        "El overlay no pudo abrir su socket: {error}",
    "The overlay reported: {message}": "El overlay informó: {message}",
    "The overlay helper could not be started ({program}): {error}":
        "No se pudo iniciar el asistente del overlay ({program}): {error}",
    "The overlay helper did not answer within {seconds} seconds.":
        "El asistente del overlay no respondió en {seconds} segundos.",
    "The overlay helper stopped: {reason}": "El asistente del overlay se detuvo: {reason}",
    "The overlay helper stopped (exit code {code}).":
        "El asistente del overlay se detuvo (código de salida {code}).",
    "The overlay helper ended before it connected.":
        "El asistente del overlay terminó antes de conectarse.",
    "The overlay helper did not confirm in time.":
        "El asistente del overlay no confirmó a tiempo.",

    # -- calibrating ---------------------------------------------------------
    "Click the picture, then fit with the keyboard: arrow keys move by 1 pixel (with Ctrl by 10), Shift + arrows change the size, Alt + Left/Right change the gap between the cards, Tab switches between the red card and the green name band (Ctrl + Tab leaves the picture). The three small windows below the picture show the card's corner, the gap and the band's corner at 4x.":
        "Haz clic en la imagen y ajusta con el teclado: las flechas mueven 1 píxel (con Ctrl, 10), Shift + flechas cambian el tamaño, Alt + Left/Right cambian la separación entre tarjetas y Tab alterna entre la tarjeta roja y la franja verde del nombre (Ctrl + Tab sale de la imagen). Las 3 ventanas pequeñas bajo la imagen muestran la esquina de la tarjeta, la separación y la esquina de la franja a 4x.",
    "Calibrate the reward regions": "Calibrar las zonas de recompensas",
    "Use the measured values": "Usar los valores medidos",
    "Remove your own reward-row values from config.toml, so the values measured for the program apply again.":
        "Quita de config.toml tus propios valores de la fila de recompensas para que vuelvan a aplicarse los medidos para el programa.",
    "Adjusting:": "Ajustando:",
    "the red card": "la tarjeta roja",
    "the green name band": "la franja verde del nombre",
    "Gap between cards:": "Espacio entre tarjetas:",
    "Cards on this screen:": "Tarjetas en esta pantalla:",
    "Capture the game window": "Capturar la ventana del juego",
    "Load a screenshot...": "Cargar captura de pantalla...",
    "Start from the current regions": "Partir de las zonas actuales",
    "Put the red card, the gap and the green band where the regions in effect now lie, to fit them from there.":
        "Coloca la tarjeta roja, la separación y la franja verde donde están ahora las zonas en uso, para ajustarlas desde ahí.",
    "Read the names": "Leer los nombres",
    "Crop the name regions out of this picture and read them, so the regions can be checked here rather than mid-mission.":
        "Recorta de esta imagen las zonas de los nombres y las lee, para comprobarlas aquí y no en plena misión.",
    "Mark again": "Marcar de nuevo",
    "Save": "Guardar",
    "Close": "Cerrar",
    "No picture yet.": "Aún no hay imagen.",
    'A picture comes from a relic run: do one, press {key} on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "La imagen sale de una misión de reliquias: juega una, presiona {key} en la pantalla de recompensas y vuelve aquí. Este cuadro ofrecerá entonces esa pantalla como “Usar la última pantalla de recompensas”.",
    'A picture comes from a relic run: do one, press your hotkey (see Setup) on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "La imagen sale de una misión de reliquias: juega una, presiona tu tecla rápida (ver Preparación) en la pantalla de recompensas y vuelve aquí. Este cuadro ofrecerá entonces esa pantalla como “Usar la última pantalla de recompensas”.",
    'Or, with Warframe open on a reward screen, "Capture the game window"; or "Load a screenshot..." of the game window alone.':
        "O, con Warframe abierto en una pantalla de recompensas, “Capturar la ventana del juego”; o “Cargar captura de pantalla...” solo de la ventana del juego.",
    "Calibrating is only needed when the names come out wrong. The default regions are measured for a 16:9 window.":
        "Solo hace falta calibrar cuando los nombres salen mal. Las zonas predeterminadas están medidas para una ventana 16:9.",
    "Use the last reward screen ({age})": "Usar la última pantalla de recompensas ({age})",
    "it could not be read at all": "no se pudo leer en absoluto",
    "{recognised} of {total} names were recognised":
        "se reconocieron {recognised} de {total} nombres",
    "The last reward screen the hotkey read ({age}; {how}). It is the whole game window, kept in memory only.":
        "La última pantalla de recompensas que leyó la tecla rápida ({age}; {how}). Es la ventana completa del juego, guardada solo en memoria.",
    "Game not found": "Juego no encontrado",
    "No window of class {name} is open.\n\nOpen Warframe on a reward screen, or load a screenshot instead.":
        "No hay ninguna ventana de clase {name} abierta.\n\nAbre Warframe en una pantalla de recompensas o carga una captura de pantalla.",
    "Capture failed": "Falló la captura",
    "The game window, captured just now.": "La ventana del juego, capturada ahora mismo.",
    "A screenshot of a reward screen": "Una captura de pantalla de una pantalla de recompensas",
    "Images (*.png *.jpg *.jpeg *.bmp);;All files (*)":
        "Imágenes (*.png *.jpg *.jpeg *.bmp);;Todos los archivos (*)",
    "Image too large": "Imagen demasiado grande",
    "Not an image": "No es una imagen",
    "Could not read {path}.": "No se pudo leer {path}.",
    "Loaded from {path}.": "Cargada desde {path}.",
    "The game window is {window} and this picture is {picture}.":
        "La ventana del juego es de {window} y esta imagen es de {picture}.",
    "This picture is {picture}, which is not the shape of a game window (the game is not running, so it cannot be compared with it).":
        "Esta imagen es de {picture}, una forma que no tiene la ventana de un juego (el juego no está en ejecución, así que no se puede comparar).",
    "{problem} The regions are measured as fractions of the game window, so the picture must show the game and nothing else — not the whole desktop, not a second monitor, not a window frame. Take the screenshot of the game window alone, or use the last reward screen instead.":
        "{problem} Las zonas se miden como fracciones de la ventana del juego, así que la imagen debe mostrar el juego y nada más: ni el escritorio entero, ni un segundo monitor, ni el marco de una ventana. Haz la captura solo de la ventana del juego o usa la última pantalla de recompensas.",
    "Mark the leftmost reward card": "Marca la primera tarjeta por la izquierda",
    "Drag a box around the whole first reward on the left - artwork and name, without the coloured bar below it. The name band (green) and the other cards (orange) appear at once; then fit them with the keys.":
        "Arrastra un recuadro alrededor de toda la primera recompensa de la izquierda: imagen y nombre, sin la barra de color de abajo. La franja del nombre (verde) y las otras tarjetas (naranja) aparecen enseguida; después ajústalas con las teclas.",
    "Fit it, then save": "Ajusta y guarda",
    "{key}: yours {value}, measured {builtin}":
        "{key}: el tuyo {value}, el medido {builtin}",
    "The tool is using your own calibration from config.toml, not the measured values:\n{lines}":
        "El programa usa tu propia calibración de config.toml, no los valores medidos:\n{lines}",
    "Use the measured values?": "¿Usar los valores medidos?",
    "These lines are removed from [regions.reward] in\n{path}:\n\n{lines}":
        "Estas líneas se quitan de [regions.reward] en\n{path}:\n\n{lines}",
    "A tile width of {value} of the window is unusual. Four tiles should span roughly half the screen.":
        "Un ancho de casilla de {value} de la ventana es poco habitual. 4 casillas deberían ocupar más o menos la mitad de la pantalla.",
    "The row would be centred at {value}, which is a long way off centre. Did the first box land on the leftmost tile?":
        "La fila quedaría centrada en {value}, muy lejos del centro. ¿El primer recuadro cayó sobre la casilla de más a la izquierda?",
    'The red frame is the first card, the orange ones the rest of the row, the green band is where the names are read (both lines of a wrapped name). Check the numbers below, then "Read the names" and save.':
        "El marco rojo es la primera tarjeta, los naranjas el resto de la fila y la franja verde es donde se leen los nombres (las 2 líneas de un nombre partido). Revisa los números de abajo, luego “Leer los nombres” y guarda.",
    "card x {x}, y {y}, {w} x {h} px  ·  gap {gap} px  ·  name band y {band_y}, {band_height} px high  (picture {width} x {height})":
        "tarjeta x {x}, y {y}, {w} x {h} px  ·  separación {gap} px  ·  franja del nombre y {band_y}, alto {band_height} px  (imagen {width} x {height})",
    "Reading...": "Leyendo...",
    "Could not read: {error}": "No se pudo leer: {error}",
    "(nothing)": "(nada)",
    "{problem}\n\nSave these regions anyway?":
        "{problem}\n\n¿Guardar estas zonas de todos modos?",
    "Saved": "Guardado",
    "The reward regions are written to config.toml and are in effect now. Press the hotkey on a reward screen to check them.":
        "Las zonas de recompensas se escribieron en config.toml y ya están en uso. Presiona la tecla rápida en una pantalla de recompensas para comprobarlas.",

    # -- the Fissures page ---------------------------------------------------
    "What is open right now, and which relic on your shelf is worth taking into it.":
        "Lo que está abierto ahora mismo y qué reliquia de tu inventario vale la pena llevar.",
    "{hours} h {minutes}": "{hours} h {minutes}",
    "{minutes} min": "{minutes} min",
    "Every era": "Todas las eras",
    "All boards": "Todas las listas",
    "Open now": "Abiertas ahora",
    "Open now — unavailable": "Abiertas ahora: no disponible",
    "Open now — nothing current": "Abiertas ahora: nada actual",
    "The fissure board could not be read: {error}\n\nIt will be asked again in a couple of minutes. Everything else on this page comes from your own database and is unaffected.":
        "No se pudo leer la lista de fisuras: {error}\n\nSe volverá a consultar en un par de minutos. El resto de esta página sale de tu propia base de datos y no se ve afectado.",
    "Reading the board…": "Leyendo la lista…",
    "No fissure is open right now.": "No hay ninguna fisura abierta ahora mismo.",
    "Era": "Era",
    "Node": "Nodo",
    "Mission": "Misión",
    "Board": "Lista",
    "Ends in": "Termina en",
    "Normal": "Normal",
    "Steel Path": "Camino de Acero",
    "Void Storms": "Tormentas del Vacío",
    "Takes a relic of any era": "Admite reliquias de cualquier era",
    "Short run — ten reactant and out": "Misión corta: 10 reactivos y fuera",
    "Refresh the board": "Actualizar la lista",
    "The service caches for two minutes, so asking faster than that returns the same answer.":
        "El servicio guarda en caché 2 minutos, así que consultar más seguido devuelve la misma respuesta.",
    "Chance: how likely one opening gives you a part you still need. At Radiant: the same chance if the relic were refined to Radiant. Refining raises the chance of the rare part and lowers the common ones, so it helps only when what you need is the rare part.":
        "Probabilidad: lo probable que es que 1 apertura te dé una pieza que aún necesitas. En Radiante: la misma probabilidad si la reliquia se refinara a Radiante. Refinar sube la probabilidad de la pieza rara y baja la de las comunes, así que solo ayuda cuando lo que necesitas es la pieza rara.",
    "Held": "Tienes",
    "Refinement": "Refinamiento",
    "At Radiant": "En Radiante",
    "What you want from it": "Lo que quieres de ella",
    "Vaulted — no more of these will drop": "En la bóveda: ya no saldrán más",
    "How likely one opening gives a part you still need.":
        "Lo probable que es que 1 apertura dé una pieza que aún necesitas.",
    "The chance of a part you still need if this relic were refined to Radiant.":
        "La probabilidad de una pieza que aún necesitas si esta reliquia se refinara a Radiante.",
    "The rare part you want goes from {now} to {after}.":
        "La pieza rara que quieres pasa de {now} a {after}.",
    "+{count} more": "+{count} más",
    "Click a relic to see everything it drops":
        "Haz clic en una reliquia para ver todo lo que suelta",
    "no sources.fissures_url is configured": "no hay ningún sources.fissures_url configurado",
    "{host} answered {code}": "{host} respondió {code}",
    "{host} did not answer with JSON": "{host} no respondió con JSON",
    "the fissure list came back empty": "la lista de fisuras llegó vacía",
    "warframestat.us is behind - its board still lists a fissure that ended {minutes} minutes ago, so the fissures opened since are missing from it":
        "warframestat.us va atrasado: su lista aún muestra una fisura que terminó hace {minutes} minutos, así que faltan las que se abrieron desde entonces",
    "warframestat.us is serving an expired board — its newest fissure ended {minutes} minutes ago":
        "warframestat.us está sirviendo una lista vencida: su fisura más reciente terminó hace {minutes} minutos",

    # -- the Plan page -------------------------------------------------------
    "Ranked by vault status, then how close a set is, then ducats.":
        "Ordenado por estado de bóveda, luego por lo cerca que está el conjunto y luego por ducados.",
    "Click an item to see what it needs and what drops it":
        "Haz clic en un objeto para ver qué necesita y qué lo suelta",
    "Nothing to plan yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.":
        "Aún no hay nada que planear: los datos del juego no están descargados. Abre Preparación (abajo a la izquierda) y presiona “Descargar datos del juego”.",
    "Nothing to plan yet. Record your inventory on the Import page, or add items by hand under Collection → Add and correct.":
        "Aún no hay nada que planear. Registra tu inventario en la página Importar o añade objetos a mano en Colección → Añadir y corregir.",
    "Mastered — {mastered} of {total} tracked items":
        "Dominado: {mastered} de {total} objetos con seguimiento",
    "Mastery is kept when an item is sold, so this counts what has been levelled rather than what is held. The farming sections below leave mastered sets out; the missing-pieces list keeps them, dimmed.":
        "La maestría se conserva al vender un objeto, así que esto cuenta lo que se ha subido y no lo que se tiene. Las secciones de farmeo de abajo omiten los conjuntos dominados; la lista de piezas faltantes los mantiene, atenuados.",
    "Pieces you still need — {count}": "Piezas que aún necesitas: {count}",
    "Pieces you still need — {shown} of {count}": "Piezas que aún necesitas: {shown} de {count}",
    'Every part missing from a set you have started. Sorted by how close the set is, so the top of the list is what finishes something. Sets whose mastery is already banked are dimmed and sort last at equal distance. Filters combine — two chips means both, so "Vaulted" plus "Finishes a set" is the short list worth acting on.':
        "Todas las piezas que faltan en conjuntos que ya empezaste. Ordenadas por lo cerca que está el conjunto, así que arriba está lo que termina algo. Los conjuntos con maestría ya asegurada salen atenuados y al final en caso de empate. Los filtros se combinan (2 etiquetas significa ambas), así que “En la bóveda” más “Termina un conjunto” es la lista corta que vale la pena.",
    "Every set you have started is complete.": "Todos los conjuntos que empezaste están completos.",
    "Filter by item or part name": "Filtrar por nombre de objeto o pieza",
    "Finishes a set": "Termina un conjunto",
    "Mastery still open": "Maestría pendiente",
    "Vaulted": "En la bóveda",
    "Mastery already banked": "Maestría ya asegurada",
    "Everything": "Todo",
    "Part": "Pieza",
    "Set": "Conjunto",
    "Need": "Faltan",
    "Vault": "Bóveda",
    "Relics held": "Reliquias que tienes",
    "available": "disponible",
    "Category": "Categoría",
    "Pieces": "Piezas",
    "Built it?": "¿Lo construiste?",
    "Built it": "Construido",
    "Take the pieces off the shelf and put a copy in the arsenal.":
        "Saca las piezas de tu inventario y pone una copia en el arsenal.",
    "Click a set to see its pieces, or a heading to reorder them":
        "Haz clic en un conjunto para ver sus piezas o en un encabezado para reordenarlos",
    "No pieces of this set are recorded, so there is nothing for the foundry to take.":
        "No hay piezas de este conjunto registradas, así que la fundición no tiene nada que tomar.",
    "The foundry takes these:\n\n{listing}\n\n{name} goes into the arsenal. Mastery comes later — a fresh build is rank 0 and the profile import notices when it reaches 30.":
        "La fundición toma estas:\n\n{listing}\n\n{name} pasa al arsenal. La maestría llega después: recién construido es rango 0 y la importación del perfil detecta cuando llega a 30.",

    # -- kept pictures and the grid measurement ------------------------------
    "No pictures yet": "Aún no hay imágenes",
    "{pictures}, {day}": "{pictures}, {day}",
    "{pictures}, {first} to {last}": "{pictures}, de {first} a {last}",
    "{missing} of {columns} columns carried no readable text in the sampled row":
        "{missing} de {columns} columnas no tenían texto legible en la fila de muestra",
    "column pitch varied by {spread:.0f}px across frames — the recording may be scaled inconsistently":
        "la separación de columnas varió {spread:.0f}px entre fotogramas: puede que la grabación esté escalada de forma irregular",

    # -- settings, overlays, updates, profile and pictures ------------------
    "All files (*)": "Todos los archivos (*)",
    "Dark": "Oscuro",
    "Light": "Claro",
    "Reward overlay": "Overlay de recompensas",
    "After you press the hotkey on the reward screen, the recommendation is drawn over the game itself: a frame and TAKE THIS on the card to take, and a few lines under the player names of every card (platinum price, ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick shows on it. It goes away with the reward screen, after 15 seconds at the latest. While it is shown, the desktop notification is not sent. The Rewards page stays as it is. The preview in this card shows the overlay in the chosen colours.":
        "Después de presionar la tecla rápida en la pantalla de recompensas, la recomendación se dibuja sobre el propio juego: un marco y ELIGE ESTA en la tarjeta que conviene, y unas líneas bajo los nombres de jugador de cada tarjeta (precio en Platinum, ducados, maestría, lo que falta) sobre un fondo propio. Haz clic en el juego en la tarjeta que eliges y aparece una marca en ella. Desaparece con la pantalla de recompensas, como mucho a los 15 segundos. Mientras se muestra, no se envía la notificación de escritorio. La página Recompensas sigue igual. La vista previa de esta tarjeta muestra el overlay con los colores elegidos.",
    "Show the recommendation over the game": "Mostrar la recomendación sobre el juego",
    "Count the card I click as my pick": "Contar la tarjeta en la que hago clic como mi elección",
    "Count your own card (the leftmost) when you click none":
        "Contar tu propia tarjeta (la de la izquierda) si no haces clic en ninguna",
    "If the reward screen closes and you clicked no card, you get the reward of your own relic, the leftmost card, and it is recorded (undo on the Rewards page). Switch this off if you choose with the keyboard or a controller: the tool sees no click then.":
        "Si la pantalla de recompensas se cierra sin que hayas hecho clic en una tarjeta, recibes la recompensa de tu propia reliquia, la tarjeta de la izquierda, y se registra (se deshace en la página Recompensas). Desactívalo si eliges con el teclado o un mando: entonces la herramienta no ve ningún clic.",
    "While the overlay is up, left clicks in the game are read to see which card you click. A tick shows on it, the last card you click counts, and it is recorded when the overlay goes away (undo on the Rewards page). Nothing is sent to the game and nothing is stored but the card.":
        "Mientras el overlay está visible, se leen los clics izquierdos en el juego para saber en qué tarjeta haces clic. Aparece una marca en ella, cuenta la última tarjeta en la que hagas clic y se registra cuando el overlay desaparece (se deshace en la página Recompensas). No se envía nada al juego ni se guarda nada salvo la tarjeta.",
    "Colours": "Colores",
    "Red frame, green text": "Marco rojo, texto verde",
    "Orange frame, blue text (colour-blind safe)":
        "Marco naranja, texto azul (apto para daltonismo)",
    "Theme {name}": "Tema {name}",
    "Custom colours": "Colores propios",
    "The colours of the overlay, as the preview shows them. With Custom colours every part has a field of its own. Applies the next time the overlay is drawn. The colour for the best value of a line is also used on the Rewards page.":
        "Los colores del overlay, como los muestra la vista previa. Con Colores propios cada parte tiene su propio campo. Se aplica la próxima vez que se dibuje el overlay. El color del mejor valor de una línea también se usa en la página Recompensas.",
    "Frame of the card to take": "Marco de la tarjeta a elegir",
    "Best value of a line": "Mejor valor de una línea",
    "Best value of a line (also on the Rewards page)":
        "Mejor valor de una línea (también en Recompensas)",
    "Also the colour of the best values on the Rewards page.":
        "También es el color de los mejores valores en la página Recompensas.",
    "Other lines": "Otras líneas",
    "Background of the lines": "Fondo de las líneas",
    "Tick on your pick": "Marca en tu elección",
    "Preview with made-up cards, on a bright picture (left) and a dark one (right).":
        "Vista previa con tarjetas inventadas, sobre una imagen clara (izquierda) y una oscura (derecha).",
    "Example Prime Blueprint": "Plano de Ejemplo Prime",
    "Sample Prime Barrel": "Cañón de Muestra Prime",
    "Practice Prime Systems": "Sistemas de Práctica Prime",
    "Test Prime Receiver": "Receptor de Prueba Prime",
    "Pick the colour in a dialog": "Elegir el color en un cuadro",
    "Show over the last reward screen": "Mostrar sobre la última pantalla de recompensas",
    "Draws the last reading over the game window for 5 seconds, without checking that the reward screen is still up":
        "Dibuja la última lectura sobre la ventana del juego durante 5 segundos, sin comprobar que la pantalla de recompensas siga abierta",
    "Palette grid": "Cuadrícula de paleta",
    "Lays a grid with the letters A to E and the numbers 1 to 18 over the colour palette in the Arsenal, so you can name a cell (for example B7) instead of counting. Put the palette on screen, press Start, then align the grid once; it stays where you lock it.":
        "Coloca una cuadrícula con las letras A a E y los números 1 a 18 sobre la paleta de colores del Arsenal, para que puedas nombrar una casilla (por ejemplo B7) en lugar de contar. Pon la paleta en pantalla, presiona Iniciar y alinea la cuadrícula 1 vez; se queda donde la fijes.",
    "While aligning: drag the grid with the left mouse button. Drag the yellow square at the bottom right, or hold Shift while dragging, to change its size. The arrow keys move it by 1 pixel, with Shift they change the size; hold Ctrl for 10 pixels. Enter or a double click locks it where it is, Esc takes back what you changed.":
        "Al alinear: arrastra la cuadrícula con el botón izquierdo. Arrastra el cuadro amarillo de abajo a la derecha, o mantén Shift al arrastrar, para cambiar su tamaño. Las flechas la mueven 1 píxel, con Shift cambian el tamaño; mantén Ctrl para 10 píxeles. Enter o un doble clic la fija donde está, Esc deshace los cambios.",
    "Start": "Iniciar",
    "Stop": "Detener",
    "Unlock": "Liberar",
    "Align the grid again": "Realinear la cuadrícula",
    "Lock": "Fijar",
    "Keep the grid where it is; clicks go through again":
        "Deja la cuadrícula donde está; los clics vuelven a atravesarla",
    "Reset position": "Restablecer posición",
    "Forget the stored position and align the grid anew":
        "Olvida la posición guardada y alinea la cuadrícula de nuevo",
    "Cell names": "Nombres de casillas",
    "Write each cell's name into the cell": "Escribir el nombre de cada casilla en ella",
    "Font size": "Tamaño de letra",
    " pt": " pt",
    "Line opacity": "Opacidad de líneas",
    "Could not save": "No se pudo guardar",
    "Use a colour like {example}.": "Usa un color como {example}.",
    "Hard to read on a light picture.": "Difícil de leer sobre una imagen clara.",
    "Hard to read on the background of the lines.":
        "Difícil de leer sobre el fondo de las líneas.",
    "Close to the colour of the other lines: the best value will not stand out.":
        "Parecido al color de las otras líneas: el mejor valor no destacará.",
    "Hard to read on the cards of the Rewards page.":
        "Difícil de leer en las tarjetas de la página Recompensas.",
    "Best values in this colour are hard to read on the cards of the Rewards page.":
        "Los mejores valores en este color se leen mal en las tarjetas de la página Recompensas.",
    "The reward screen is gone.": "La pantalla de recompensas ya no está.",
    "Time is up.": "Se acabó el tiempo.",
    "Hidden.": "Oculto.",
    "Stopped.": "Detenido.",
    "Not shown.": "No se muestra.",
    "The overlay could not be shown.": "No se pudo mostrar el overlay.",
    "No reward screen has been read yet. Press the hotkey on one first.":
        "Aún no se ha leído ninguna pantalla de recompensas. Primero presiona la tecla rápida en una.",
    "Not shown": "No se muestra",
    "The last reading found nothing to show.":
        "La última lectura no encontró nada que mostrar.",
    "The game window was not found.": "No se encontró la ventana del juego.",
    "Showing for 5 seconds.": "Se muestra durante 5 segundos.",
    "Aligning at {where}": "Alineando en {where}",
    "The position could not be stored: {error}":
        "No se pudo guardar la posición: {error}",
    "Shown, locked at {where}": "Visible, fijada en {where}",
    "Shown over the game.": "Se muestra sobre el juego.",
    "Rewards page": "Página Recompensas",
    "unavailable: {error}": "no disponible: {error}",
    "Log files: {folder} (one per week, the last {weeks} are kept)":
        "Archivos de registro: {folder} (1 por semana, se conservan las últimas {weeks})",
    "Create report": "Crear informe",
    "Open reports folder": "Abrir carpeta de informes",
    "Diagnostic reports: {folder} ({count} saved, the last {keep} are kept). One text file to pass on when something is wrong; nothing is sent.":
        "Informes de diagnóstico: {folder} ({count} guardados, se conservan los últimos {keep}). Un archivo de texto para pasar cuando algo falla; no se envía nada.",
    "Written: {name}": "Escrito: {name}",
    "The report could not be written:\n{message}":
        "No se pudo escribir el informe:\n{message}",
    "Cannot create {folder}:\n{error}": "No se puede crear {folder}:\n{error}",
    "Reward regions: measured values": "Zonas de recompensas: valores medidos",
    "Reward regions: your own calibration in config.toml ({count} values)":
        "Zonas de recompensas: tu calibración en config.toml ({count} valores)",
    "Detection failed": "Falló la detección",
    "Could not query X11 windows:\n{error}":
        "No se pudieron consultar las ventanas X11:\n{error}",
    "No viewable windows found.": "No hay ventanas visibles.",
    "Not a key name": "No es un nombre de tecla",
    "A piece your collection still needs": "Una pieza que tu colección aún necesita",
    "Missing from a set you have not mastered yet, against a duplicate or a piece of a set you already mastered. Lines above this one weigh every reward, lines below it tell the two kinds apart as before.":
        "Te falta en un conjunto que aún no dominas, frente a un duplicado o una pieza de un conjunto que ya dominaste. Las líneas de arriba pesan en todas las recompensas; las de abajo distinguen los 2 tipos como antes.",
    "Hard to get any other way": "Difícil de conseguir de otra forma",
    "Few or no relics left that drop it, and you hold few or none.":
        'Quedan pocas reliquias, o ninguna, que la suelten, y tienes pocas o ninguna.',
    "Taking it leaves the set with nothing missing.":
        "Al tomarla, al conjunto no le falta nada.",
    "How far the set already is": "Cuánto lleva ya el conjunto",
    "More pieces of its set in hand beats fewer.":
        "Tener más piezas del conjunto es mejor que tener menos.",
    "Item type": "Tipo de objeto",
    "Warframe, weapon and so on, by the numbers below.":
        "Warframe, arma, etc., según los números de abajo.",
    "Smaller set": "Conjunto más pequeño",
    "Fewer pieces to collect for the same progress.":
        "Menos piezas que reunir para el mismo avance.",
    "Fewer relics drop it": "Menos reliquias la sueltan",
    "Harder to come back for later.": "Más difícil de conseguir después.",
    "Rarer drop": "Botín más raro",
    "Rare before uncommon before common.": "Rara antes que poco común antes que común.",
    "More ducats": "Más ducados",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set (duplicates, pieces of a mastered set); above it for every reward.":
        "Por debajo de “Una pieza que tu colección aún necesita” solo para recompensas que no suman a un conjunto (duplicados, piezas de conjuntos dominados); por encima, para todas.",
    "More platinum": "Más Platinum",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set; above it for every reward. A price counts once it is known, so the recommendation can still change a moment after the reading. Needs \"Look up platinum prices for the reward screen\".":
        "Por debajo de “Una pieza que tu colección aún necesita” solo para recompensas que no suman a un conjunto; por encima, para todas. Un precio cuenta cuando se conoce, así que la recomendación aún puede cambiar un momento después de la lectura. Requiere “Consultar precios en Platinum en las recompensas”.",
    "Platinum prices": "Precios en Platinum",
    "Look up platinum prices for the reward screen":
        "Consultar precios en Platinum en las recompensas",
    "Order of the recommendation": "Orden de la recomendación",
    "When the Rewards page compares two options, the first line of this list that tells them apart decides. Line 1 matters most. Forma is always last.":
        "Cuando la página Recompensas compara 2 opciones, decide la primera línea de esta lista que las distinga. La línea 1 pesa más. Forma siempre va al final.",
    "Matters more": "Pesa más",
    "Matters less": "Pesa menos",
    "Item type: 1 comes first. The same number means the same weight. A type that is not listed counts as Anything else.":
        "Tipo de objeto: el 1 va primero. El mismo número pesa igual. Un tipo que no está en la lista cuenta como Cualquier otro.",
    "Anything else": "Cualquier otro",
    "Reset to default": "Restablecer valores",
    "Quick missions": "Misiones rápidas",
    "The Fissures page marks these mission types in green: short runs, ten reactant and out. Void Storms never count as quick.":
        "La página Fisuras marca en verde estos tipos de misión: recorridos cortos, 10 reactivos y fuera. Las Tormentas del Vacío nunca cuentan como rápidas.",
    "Delete my inventory...": "Borrar mi inventario...",
    "Delete everything...": "Borrar todo...",
    "Delete your inventory?": "¿Borrar tu inventario?",
    "Delete my inventory": "Borrar mi inventario",
    "Nothing deleted": "No se borró nada",
    "The inventory could not be deleted:\n{error}":
        "No se pudo borrar el inventario:\n{error}",
    "There was nothing to back up.": "No había nada que respaldar.",
    "The backup is in the trash as {name}. To use it, drag it out of the trash into your home folder first.":
        "La copia de seguridad está en la papelera como {name}. Para usarla, primero arrástrala de la papelera a tu carpeta personal.",
    "The trash was not available; the backup is at\n{path}":
        "La papelera no estaba disponible; la copia está en\n{path}",
    "Inventory deleted": "Inventario borrado",
    "Update running": "Actualización en curso",
    "The game data is being updated. Wait until it has finished, then delete.":
        "Los datos del juego se están actualizando. Espera a que termine y borra.",
    "Delete everything?": "¿Borrar todo?",
    "Delete everything": "Borrar todo",
    "Not everything was deleted": "No se borró todo",
    "{error}\n\nThe tracker starts again now with what is left.":
        "{error}\n\nEl programa se reinicia ahora con lo que queda.",
    "How the tracker looks, the game data behind the recommendations, how a reward screen is captured and what counts as a quick fissure. First-time steps are on the Setup page.":
        "Cómo se ve el programa, los datos del juego detrás de las recomendaciones, cómo se captura una pantalla de recompensas y qué cuenta como fisura rápida. Los primeros pasos están en la página Preparación.",
    "{source}   ·   Version {number}   ·   {build}   ·   {time}":
        "{source}   ·   Versión {number}   ·   {build}   ·   {time}",
    "What's new": "Novedades",
    "Appearance": "Apariencia",
    "Capture": "Captura",
    "Reset": "Restablecer",
    "Theme": "Tema",
    "Text size": "Tamaño de texto",
    "{size} pt": "{size} pt",
    "Dismissed readings": "Lecturas descartadas",
    "Forget all": "Olvidar todas",
    "Ask about these readings again on the next import.":
        "Vuelve a preguntar por estas lecturas en la próxima importación.",
    "The database could not be read — use Update now below to rebuild it.":
        "No se pudo leer la base de datos: usa “Actualizar ahora” abajo para reconstruirla.",
    "{count} reading(s) dismissed during past imports":
        "{count} lectura(s) descartada(s) en importaciones anteriores",
    "none yet": "ninguna aún",
    "Dismissals cleared": "Descartes borrados",
    "Forgot {count} dismissed reading(s). The next import will ask about them again.":
        "Se olvidaron {count} lectura(s) descartada(s). La próxima importación volverá a preguntar por ellas.",
    "config: {path}": "configuración: {path}",
    "Reference data": "Datos de referencia",
    "Checking...": "Comprobando...",
    "Update the reference data by itself, once a day":
        "Actualizar los datos de referencia solos, 1 vez al día",
    "Update now": "Actualizar ahora",
    "Force re-download": "Forzar nueva descarga",
    "Manifests unchanged ({count} in index) — nothing to download.":
        "Los manifiestos no cambiaron ({count} en el índice): no hay nada que descargar.",
    "Automatic (from the game's log)": "Automático (según el registro del juego)",
    "{language} (not tried on a real game)": "{language} (no probado en un juego real)",
    "Game language": "Idioma del juego",
    "The game is set to": "El juego está en",
    "This decides how the reward screen is read and how its rewards are named, not the language of the tracker's own texts. It applies to the next reading. The names of another language come with the next game data update.":
        "Esto decide cómo se lee la pantalla de recompensas y cómo se nombran sus recompensas, no el idioma de los textos del programa. Se aplica a la próxima lectura. Los nombres de otro idioma llegan con la siguiente actualización de datos del juego.",
    "Interface language": "Idioma de la interfaz",
    "The tracker is in": "El programa está en",
    "Automatic (the system's language)": "Automático (idioma del sistema)",
    "{language} (translated by machine, not proofread)":
        "{language} (traducido por máquina, sin revisar)",
    "This decides the language of the tracker's own window, overlay and messages; the names of things in the game follow the game language below. It is read when the tracker starts.":
        "Esto decide el idioma de la ventana, el overlay y los mensajes del programa; los nombres del juego siguen el idioma del juego de abajo. Se lee al iniciar el programa.",
    "Restart now": "Reiniciar ahora",
    "After a restart the tracker is in {language}.":
        "Tras reiniciar, el programa estará en {language}.",
    "The game data is being updated. Wait until it has finished, then restart.":
        "Los datos del juego se están actualizando. Espera a que termine y reinicia.",
    "Restart the tracker?": "¿Reiniciar el programa?",
    "What the Import page has read and not yet written is lost.":
        "Se pierde lo que la página Importar leyó y aún no ha guardado.",
    "Restart": "Reiniciar",
    "the answer is larger than {limit} bytes":
        "la respuesta supera los {limit} bytes",
    "set by the variable {name}, which wins over the setting":
        "definido por la variable {name}, que prevalece sobre el ajuste",
    "chosen in Settings": "elegido en Ajustes",
    "the system's language": "el idioma del sistema",
    "default, the system's language is none the tracker has":
        "predeterminado, el programa no tiene el idioma del sistema",
    "Downloading {count} manifest(s)...":
        "Descargando {count} manifiesto(s)...",
    "In use: {language}.": "En uso: {language}.",
    "Program updates": "Actualizaciones del programa",
    "Look for a new version of the tool by itself, once a day":
        "Buscar solo una versión nueva del programa, 1 vez al día",
    "This asks GitHub, where the tool is published, for the number of the newest release - one request, nothing is sent about you, nothing is downloaded or installed. When there is a newer one, a notice with a link appears at the top of the window.":
        "Pregunta a GitHub, donde se publica el programa, el número de la versión más reciente: 1 solicitud, no se envía nada sobre ti, no se descarga ni instala nada. Cuando hay una más nueva, aparece un aviso con un enlace arriba de la ventana.",
    "Check for updates": "Buscar actualizaciones",
    "Could not start a check.": "No se pudo iniciar la comprobación.",
    "Version {version} is available (you have {current}). See the notice at the top of the window.":
        "La versión {version} está disponible (tienes la {current}). Mira el aviso arriba de la ventana.",
    "You are up to date: {version}.": "Estás al día: {version}.",
    "Could not check: {message}.": "No se pudo comprobar: {message}.",
    "Detect...": "Detectar...",
    "{language} NAMES NOT UPDATED: {error}":
        "NOMBRES EN {language} SIN ACTUALIZAR: {error}",
    "Calibrate reward regions...": "Calibrar zonas de recompensas...",
    "One dragged box on a screenshot of a reward screen, and the Rewards page knows where to look — with a test that reads the names back before you trust it.":
        "1 recuadro arrastrado sobre una captura de una pantalla de recompensas y la página Recompensas sabe dónde mirar, con una prueba que lee los nombres antes de confiar.",
    "Show the recommendation as a desktop notification":
        "Mostrar la recomendación como notificación de escritorio",
    "Save capture settings": "Guardar ajustes de captura",
    "Building database...": "Creando base de datos...",
    "Reward pictures": "Imágenes de recompensas",
    "Keep a picture of every reward screen":
        "Guardar una imagen de cada pantalla de recompensas",
    "Folder": "Carpeta",
    "Choose folder...": "Elegir carpeta...",
    "Open folder": "Abrir carpeta",
    "never": "nunca",
    " days": " días",
    "Applying vault status from DE's drop tables...":
        "Aplicando el estado de bóveda de las tablas de botín de DE...",
    "One picture per reading, one folder per day, about 1.3 MB each at 4K. The pictures show the whole game window, so your squad's names are on them. Use them to look back at what was on the screen, or to measure the reading regions. Old day folders are moved to the trash when the program starts, but only those that hold nothing except these pictures.":
        "1 imagen por lectura, 1 carpeta por día, unos 1,3 MB cada una en 4K. Las imágenes muestran toda la ventana del juego, así que salen los nombres de tu escuadrón. Úsalas para revisar lo que había en pantalla o para medir las zonas de lectura. Las carpetas de días antiguos se mueven a la papelera al iniciar el programa, pero solo las que no contienen nada más que estas imágenes.",
    "No folder chosen": "No hay carpeta elegida",
    "Folder for the reward pictures": "Carpeta para las imágenes de recompensas",
    "Could not open": "No se pudo abrir",
    "VAULT STATUS NOT UPDATED: {error}": "ESTADO DE BÓVEDA SIN ACTUALIZAR: {error}",
    "No reference data yet, or it could not be read. Update now will fetch and rebuild it.":
        "Aún no hay datos de referencia o no se pudieron leer. “Actualizar ahora” los descarga y reconstruye.",
    "Reference data has never been downloaded. Click \"Update now\" to fetch the game's item and relic data before using the tool.":
        "Los datos de referencia nunca se han descargado. Haz clic en “Actualizar ahora” para descargar los datos de objetos y reliquias del juego antes de usar el programa.",
    "Last updated {stamp} — {age}. That is older than the configured {days}-day reminder; consider updating.":
        "Última actualización {stamp}: {age}. Supera el aviso configurado de {days} días; conviene actualizar.",
    "  note: {note}": "  nota: {note}",
    "The line turns into a reminder after {days} days.":
        "La línea se convierte en aviso después de {days} días.",
    "The tool updates it by itself once a day.":
        "El programa los actualiza solo 1 vez al día.",
    "Last updated {stamp} — {age}.": "Última actualización {stamp}: {age}.",
    "No database built yet.": "Aún no hay base de datos.",
    "automatic": "automático",
    "button": "botón",
    "forced re-download": "descarga nueva forzada",
    "Updates itself once a day, but only after the first download: that one is the button's.":
        "Se actualiza solo 1 vez al día, pero solo tras la primera descarga: esa la hace el botón.",
    "Updates itself once a day; the next check is due now.":
        "Se actualiza solo 1 vez al día; la próxima comprobación toca ahora.",
    "Updates itself once a day; the next check comes after {time}.":
        "Se actualiza solo 1 vez al día; la próxima comprobación será después de {time}.",
    "Updating by itself is off.": "La actualización automática está desactivada.",
    "Last run {time} ({how}): {detail}": "Última ejecución {time} ({how}): {detail}",
    "The automatic update of {time} failed: {detail}.":
        "Falló la actualización automática de {time}: {detail}.",
    "It tries again after {time}.": "Vuelve a intentarlo después de {time}.",
    "new": "nuevo",
    "OK": "OK",
    "Uncheck all": "Desmarcar todo",
    "Check all": "Marcar todo",
    "Mark as mastered": "Marcar como dominado",
    "Mastery from your profile": "Maestría de tu perfil",
    "{added} new — {total} mastered in total":
        "{added} nuevos: {total} dominados en total",
    "Warframe’s profile records the affinity earned on every item the account has levelled, whether or not it is still owned — which is why this finds what a scan of the inventory cannot. The profile lists {total} item(s) at their rank cap. {already} of those are already marked here, so {added} would be added. {short} more have not reached their cap yet and are left alone.\n\nMastery cannot be un-set by a later scan, so it is worth a look before writing.":
        "El perfil de Warframe registra la afinidad ganada en cada objeto que la cuenta ha subido, lo siga teniendo o no; por eso encuentra lo que un escaneo del inventario no puede. El perfil muestra {total} objeto(s) en su rango máximo. {already} ya están marcados aquí, así que se añadirían {added}. Otros {short} aún no alcanzaron su máximo y se dejan como están.\n\nUn escaneo posterior no puede quitar la maestría, así que conviene revisarlo antes de guardar.",
    "Item": "Objeto",
    "Affinity earned": "Afinidad ganada",
    "{held} stored, {missing} still to fetch. They come from Warframe's own content host, one every tenth of a second, and only for things you hold — about {minutes} minute(s).":
        "{held} guardadas, faltan {missing} por descargar. Vienen del servidor de contenido de Warframe, 1 cada décima de segundo y solo de lo que tienes: unos {minutes} minuto(s).",
    "{held} stored, nothing missing. Pictures are fetched only for things you did not hold before.":
        "{held} guardadas, no falta ninguna. Las imágenes solo se descargan de lo que antes no tenías.",
    "No pictures yet. Import an inventory first — pictures are fetched for what you hold, not for the whole game.":
        "Aún no hay imágenes. Primero importa un inventario: las imágenes se descargan de lo que tienes, no de todo el juego.",
    "Automatic fetching is off.": "La descarga automática está desactivada.",
    "Next automatic run: after {time}, and after the next import":
        "Próxima ejecución automática: después de {time} y tras la próxima importación",
    "Fetching pictures...": "Descargando imágenes...",
    "Last run just now: {message}.": "Última ejecución hace un momento: {message}.",
    "Open the Inventory to see them.": "Abre el Inventario para verlas.",
    "after an import": "tras una importación",
    "reload": "recargar",
    "Item pictures": "Imágenes de objetos",
    "Fetch missing pictures by themselves": "Descargar solas las imágenes que faltan",
    "Fetch missing pictures now": "Descargar imágenes que faltan",
    "Review...": "Revisar...",
    "Find your id once: log in at warframe.com, press F12, open Storage (Firefox) or Application (Chrome), then Cookies, https://www.warframe.com, select the cookie \"user-info\" and copy \"user_id\" from its parsed value into the field above. If the server ever refuses the tool, copy the address, open it in your browser, save the page as a file and load it here.":
        "Encuentra tu id 1 vez: inicia sesión en warframe.com, presiona F12, abre Storage (Firefox) o Application (Chrome), después Cookies, https://www.warframe.com, selecciona la cookie “user-info” y copia “user_id” de su valor analizado en el campo de arriba. Si el servidor alguna vez rechaza el programa, copia la dirección, ábrela en tu navegador, guarda la página como archivo y cárgala aquí.",
    "Not fetched yet.": "Aún sin descargar.",
    "no answer": "sin respuesta",
    "Last fetch {time} ({how}): {code} — {detail}":
        "Última descarga {time} ({how}): {code} — {detail}",
    "Kept copy: {path}": "Copia guardada: {path}",
    "Enter your account id to fetch automatically.":
        "Escribe el id de tu cuenta para descargar automáticamente.",
    "Next automatic fetch: after {time}": "Próxima descarga automática: después de {time}",
    "{count} requests in the last 24 hours. Many requests in a short time have already made Warframe's server lock an address out of the game's login. Wait before fetching again.":
        "{count} solicitudes en las últimas 24 horas. Muchas solicitudes en poco tiempo ya han hecho que el servidor de Warframe bloquee una dirección en el inicio de sesión del juego. Espera antes de volver a descargar.",
    "Fetching your profile...": "Descargando tu perfil...",
    "Enter a valid account id first (24 hex characters).":
        "Primero escribe un id de cuenta válido (24 caracteres hexadecimales).",
    "Enter your account id first.": "Primero escribe el id de tu cuenta.",
    "Address copied. Open it in a browser, save what it shows as a file, then load that file here.":
        "Dirección copiada. Ábrela en un navegador, guarda lo que muestre como archivo y cárgalo aquí.",
    "The profile page you saved": "La página de perfil que guardaste",
    "Profile data (*.json *.txt *.html);;All files (*)":
        "Datos de perfil (*.json *.txt *.html);;Todos los archivos (*)",
    "{count} item(s) in the profile, nothing new — {already} already marked, {short} not yet at their rank cap.":
        "{count} objeto(s) en el perfil, nada nuevo: {already} ya marcados, {short} aún no en su rango máximo.",
    "{done} of {total} tracked items are marked as mastered.":
        "{done} de {total} objetos con seguimiento marcados como dominados.",
    "Mastery from your Warframe profile": "Maestría de tu perfil de Warframe",
    "Account id — 24 hex characters": "Id de cuenta: 24 caracteres hexadecimales",
    "Copy address": "Copiar dirección",
    "Load saved profile...": "Cargar perfil guardado...",
    "Fetch my profile once a day": "Descargar mi perfil 1 vez al día",
    "Fetch my profile now": "Descargar mi perfil ahora",
    "the result could not be recorded: {error}":
        "no se pudo registrar el resultado: {error}",
    "the answer could not be recorded: {error}":
        "no se pudo registrar la respuesta: {error}",
    "XTranslateCoordinates failed for window 0x{window}":
        "XTranslateCoordinates falló en la ventana 0x{window}",
    "XQueryPointer failed": "XQueryPointer falló",
    "cannot open X display (is DISPLAY set?)":
        "no se puede abrir la pantalla X (¿está definido DISPLAY?)",
    "XGetImage failed for window 0x{window} at {x},{y} {width}x{height} (window is {full_width}x{full_height})":
        "XGetImage falló en la ventana 0x{window} en {x},{y} {width}x{height} (la ventana es {full_width}x{full_height})",
    "That backup is damaged: entry {position} of '{key}' is incomplete or has a value of the wrong kind.":
        "Esa copia de seguridad está dañada: la entrada {position} de '{key}' está incompleta o tiene un valor de tipo erróneo.",
    "That backup is damaged: '{key}' holds something that is not a name.":
        "Esa copia de seguridad está dañada: '{key}' contiene algo que no es un nombre.",
    "Could not read that file: {error}": "No se pudo leer ese archivo: {error}",
    "That file is not a backup written by this tool.":
        "Ese archivo no es una copia de seguridad escrita por este programa.",
    "That file is larger than {size} MB, which no backup of this tool is.":
        "Ese archivo pesa más de {size} MB, algo que ninguna copia de este programa pesa.",
    "The database did not take the backup: {error}":
        "La base de datos no aceptó la copia de seguridad: {error}",
    "That backup is damaged: '{key}' is not a list.":
        "Esa copia de seguridad está dañada: '{key}' no es una lista.",
    "That JSON is not an inventory backup.": "Ese JSON no es una copia de inventario.",
    "That backup is damaged: its format is not a number.":
        "Esa copia de seguridad está dañada: su formato no es un número.",
    "That backup is format {version} and this build reads {format}. Update the tool rather than restoring it half-read.":
        "Esa copia es del formato {version} y esta versión lee {format}. Actualiza el programa en vez de restaurarla a medias.",
    "{filename} not available — its names cannot be dismissed":
        "{filename} no disponible: sus nombres no se pueden descartar",
    "items": "objetos",
    "parts": "piezas",
    "relics": "reliquias",
    "rewards": "recompensas",
    "textures": "texturas",
    "{count} component blueprints registered as aliases of their component":
        "{count} planos de componentes registrados como alias de su componente",
    "{count} items built from a single blueprint got that blueprint registered as their one part":
        "{count} objetos construidos con 1 solo plano recibieron ese plano como su única pieza",
    "{count} recipes produced an item with no resolvable name (e.g. {examples})":
        "{count} recetas produjeron un objeto sin nombre reconocible (p. ej. {examples})",
    "{count} non-set relic rewards added (Forma and friends — Forma alone drops from 2180 relics)":
        "{count} recompensas de reliquia que no son de conjunto añadidas (Forma y similares; solo Forma sale de 2180 reliquias)",
    "{count} reward targets did not resolve to a known part; most common: {examples}":
        "{count} recompensas no correspondieron a una pieza conocida; las más comunes: {examples}",
    "{language} names: manifests unchanged.":
        "nombres en {language}: manifiestos sin cambios.",
    "{language} names: downloading {count} manifest(s)...":
        "nombres en {language}: descargando {count} manifiesto(s)...",
    "{count} fetched": "{count} descargados",
    "{count} missing on the server": "{count} faltan en el servidor",
    "{count} could not be read": "{count} no se pudieron leer",
    "{line}; stopped: {reason}": "{line}; detenido: {reason}",
    "{line}; stopped by you": "{line}; detenido por ti",
    "updated": "actualizado",
    "manifests unchanged": "manifiestos sin cambios",
    "{count} manifest downloaded": "{count} manifiesto descargado",
    "{count} manifests downloaded": "{count} manifiestos descargados",
    "{head}, vault status refreshed": "{head}, estado de bóveda actualizado",
    "the page has no section {missing} - it is not the drop-table page this reads (sections found: {found})":
        "la página no tiene la sección {missing}: no es la página de botín que se lee aquí (secciones encontradas: {found})",
    "none": "ninguna",
    "the {section} section lists no relic - its table layout has changed":
        "la sección {section} no muestra ninguna reliquia: cambió la disposición de su tabla",
    "no reward table names a single relic - the table layout has changed or the page is incomplete":
        "ninguna tabla de recompensas nombra una sola reliquia: cambió la disposición o la página está incompleta",
    "the database holds no relics yet - run a full update first":
        "la base de datos aún no tiene reliquias: primero ejecuta una actualización completa",
    "none of the {count} relics the page drops is in the database (e.g. {examples})":
        "ninguna de las {count} reliquias que suelta la página está en la base de datos (p. ej. {examples})",
    "every one of the {count} relic names in the database would be available - that is not a drop table, refusing to write it":
        "los {count} nombres de reliquia de la base de datos quedarían disponibles: eso no es una tabla de botín, no se escribe",
    "{count} relic(s) drop according to the page but are not in the database yet - a full update loads them: {names}":
        "{count} reliquia(s) salen según la página pero aún no están en la base de datos; una actualización completa las carga: {names}",
    "{count} dropping relic(s) have no contents table on the page: {names}":
        "{count} reliquia(s) que salen no tienen tabla de contenido en la página: {names}",
    "{count} relic name(s) in the database appear nowhere on the page and count as vaulted":
        "{count} nombre(s) de reliquia de la base de datos no aparecen en la página y cuentan como en la bóveda",
    "the page carries no 'Last Update' line; its date is unknown":
        "la página no tiene la línea 'Last Update'; su fecha es desconocida",
    "vault status left as it was (last refreshed {time} UTC)":
        "el estado de bóveda se dejó como estaba (última actualización {time} UTC)",
    "vault status left as it was (never refreshed)":
        "el estado de bóveda se dejó como estaba (nunca actualizado)",
    "sources.droptables_url is not set in {path}":
        "sources.droptables_url no está definido en {path}",
    "there is no database at {path} yet - run a full update":
        "aún no hay base de datos en {path}: ejecuta una actualización completa",
    "download of {url} failed: {error}":
        "falló la descarga de {url}: {error}",
    "the refused page is kept as {path}": "la página rechazada se guarda como {path}",
    "the refused page ({size} bytes) is too large to be kept":
        "la página rechazada ({size} bytes) es demasiado grande para guardarla",
    "drop tables kept at {path} (page dated {date})":
        "tablas de botín guardadas en {path} (página del {date})",
    "drop tables kept at {path}": "tablas de botín guardadas en {path}",
    "the system's language, {why}": "idioma del sistema, {why}",
    "default, {why}": "predeterminado, {why}",
    "set in Settings": "elegido en Ajustes",
    "the game log cannot be read": "no se puede leer el registro del juego",
    "the game log names no language": "el registro del juego no indica idioma",
    "default, the game log names {code}, which the tracker does not know":
        "predeterminado, el registro del juego indica {code}, que el programa no conoce",
    "from the game log": "según el registro del juego",
    "ENGLISH": "INGLÉS",
    "GERMAN": "ALEMÁN",
    "FRENCH": "FRANCÉS",
    "SPANISH": "ESPAÑOL",
    "ITALIAN": "ITALIANO",
    "PORTUGUESE": "PORTUGUÉS",
    "POLISH": "POLACO",
    "TURKISH": "TURCO",
    "no OCR backend: 'tesseract' is missing ({hint})":
        "sin motor de OCR: falta 'tesseract' ({hint})",
    "no OCR backend: install 'tesseract' and 'tesseract-data-eng', optionally 'tesserocr' for the faster in-process API":
        "sin motor de OCR: instala 'tesseract' y 'tesseract-data-eng', y si quieres 'tesserocr' para la API más rápida integrada",
    "no answer recorded": "no se registró ninguna respuesta",
    "the server's copy is no newer than the one kept (from {time} UTC)":
        "la copia del servidor no es más nueva que la guardada (del {time} UTC)",
    "HTTP 200, but {reason}": "HTTP 200, pero {reason}",
    "HTTP 200, but could not save it: {error}":
        "HTTP 200, pero no se pudo guardar: {error}",
    "nothing new — {already} already marked, {short} not yet at their rank cap":
        "nada nuevo: {already} ya marcados, {short} aún no en su rango máximo",
    "{count} item(s) reached their rank cap — review them before they are marked":
        "{count} objeto(s) alcanzaron su rango máximo: revísalos antes de marcarlos",
    "{count} newly mastered: {names}": "{count} dominados nuevos: {names}",
    "{names} (+{more} more)": "{names} (+{more} más)",
    "{message}; server copy from {time} UTC":
        "{message}; copia del servidor del {time} UTC",
    "That file is larger than {size} MB, which a profile is not.":
        "Ese archivo pesa más de {size} MB, algo que un perfil no pesa.",
    "That file is not the profile JSON.": "Ese archivo no es el JSON del perfil.",
    "That file": "Ese archivo",
    "The answer": "La respuesta",
    "{source} is empty. The profile address answers with nothing when given a player name instead of an account id — check the id.":
        "{source} está vacío. La dirección del perfil no responde nada si le das un nombre de jugador en vez de un id de cuenta: revisa el id.",
    "{source} is not the profile JSON. Open the address in a browser and save the page it shows, not a screenshot of it.":
        "{source} no es el JSON del perfil. Abre la dirección en un navegador y guarda la página que muestra, no una captura de pantalla.",
    "{source} has no XPInfo section. It may be a different Warframe endpoint, or the profile may be private.":
        "{source} no tiene la sección XPInfo. Puede ser otro punto de acceso de Warframe o el perfil puede ser privado.",
    "The profile carries no levelling history.":
        "El perfil no incluye historial de progreso.",
    "no release is published yet": "aún no se ha publicado ninguna versión",
    "version {version} is available": "la versión {version} está disponible",
    "up to date (latest release {version})":
        "al día (última versión {version})",
    "the answer is not JSON": "la respuesta no es JSON",
    "the answer is not a release": "la respuesta no es una versión",
    "the release has no version number as its tag":
        "la versión no tiene su número como etiqueta",
    "the release has no web address of this project":
        "la versión no tiene dirección web de este proyecto",
    "unknown": "desconocido",
    "Your parts, items, relics, mods, arcanes and mastery, with the import history and the dismissed readings. Settings, game data, prices and the riven history stay. A backup goes to the trash first, then the tracker starts again.":
        "Tus piezas, objetos, reliquias, mods, arcanos y maestría, con el historial de importaciones y las lecturas descartadas. Los ajustes, los datos del juego, los precios y el historial de Agrietados se quedan. Primero va una copia a la papelera y luego el programa se reinicia.",
    "The inventory as above, the settings, the downloaded game data, the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the tracker starts again as on its first launch.":
        "El inventario de arriba, los ajustes, los datos del juego descargados, el perfil guardado, los archivos de registro, los informes de diagnóstico, los precios y el historial de Agrietados. Los archivos van a la papelera y el programa se reinicia como la primera vez.",
    "This deletes your inventory and mastery, the import history, all settings (hotkey, reward regions, theme), the downloaded game data, the saved profile, the log files, the diagnostic reports, the prices and the riven history. The riven history cannot be downloaded again: the source only offers the current week.\n\nThe files go to the trash. Recordings and screenshots in your own folders stay, and so does the program itself.\n\nThe tracker then starts again as on its first launch.":
        "Esto borra tu inventario y maestría, el historial de importaciones, todos los ajustes (tecla rápida, zonas de recompensas, tema), los datos del juego descargados, el perfil guardado, los archivos de registro, los informes de diagnóstico, los precios y el historial de Agrietados. El historial de Agrietados no se puede volver a descargar: la fuente solo ofrece la semana actual.\n\nLos archivos van a la papelera. Las grabaciones y capturas de pantalla de tus carpetas se quedan, igual que el programa.\n\nDespués el programa se reinicia como la primera vez.",
    "Warframes": "Warframes",
    "Primary": "Primaria",
    "Secondary": "Secundaria",
    "Melee": "Cuerpo a cuerpo",
    "Archwing": "Archwing",
    "Archgun": "Archcañón",
    "Archmelee": "Arch cuerpo a cuerpo",
    "Necramech": "Necramech",
    "Companion": "Compañero",
    "Companion Weapon": "Arma de compañero",
    "Beast": "Bestia",
    # Import and inventory
    "accepted by the scan at {score} — Enter confirms, pick another only if the reading says otherwise":
        "aceptada por el escaneo con {score}: Enter confirma; elige otra solo si la lectura dice otra cosa",
    "{name} is already recognised on another tile — a second one is usually a skin named after it":
        "{name} ya se reconoció en otra casilla: una segunda suele ser un diseño con su nombre",
    "several names fit this reading equally well":
        "varios nombres encajan igual de bien con esta lectura",
    "the reading is too damaged to be sure":
        "la lectura está demasiado dañada para estar seguro",
    "Record":
        "Grabar",
    "Record one inventory tab at a time, scrolling slowly from top to bottom, or take a screenshot of each screen (on KDE Spectacle does both; the guide has the keys). The tabs to record are Warframes, Weapons, Companions (tick ONLY SELLABLE there), Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. Leave out the tab that shows everything: most of it is not tracked, and what resembles a tracked name there becomes a question in the review. Put the files of one import in a folder of their own. A tile seen several times is read several times, and the repetition corrects the reading.":
        "Graba 1 pestaña del inventario cada vez, desplazándote despacio de arriba abajo, o haz una captura de cada pantalla (en KDE, Spectacle hace ambas cosas; la guía tiene las teclas). Las pestañas que hay que grabar son Warframes, Weapons, Companions (marca ahí ONLY SELLABLE), Prime Parts, Vehicles, Archwing Weapons, Necramechs y Relics. Deja fuera la pestaña que muestra todo: la mayoría no se sigue, y lo que se parece a un nombre con seguimiento se convierte en una pregunta en la revisión. Pon los archivos de una importación en una carpeta propia. Una casilla vista varias veces se lee varias veces, y la repetición corrige la lectura.",
    "Scan":
        "Escanear",
    "Reading a 4K recording takes a few minutes. Progress and a time estimate are shown throughout, and it can be cancelled without losing what was already read.":
        "Leer una grabación en 4K tarda unos minutos. Durante todo el proceso se muestran el avance y el tiempo estimado, y se puede cancelar sin perder lo ya leído.",
    "Review":
        "Revisar",
    "Uncertain readings are shown beside a picture of the tile they came from, grouped so each distinct reading is one decision rather than one per tile.":
        "Las lecturas dudosas se muestran junto a una imagen de la casilla de la que vienen, agrupadas para que cada lectura distinta sea 1 decisión y no 1 por casilla.",
    "Nothing reaches the database until this step. The final table lists every change against what is currently recorded, and each row can be unticked.":
        "Nada llega a la base de datos hasta este paso. La tabla final enumera cada cambio respecto a lo registrado ahora, y cada fila se puede desmarcar.",
    "Choose recording...":
        "Elegir grabación...",
    "Every recording and screenshot in the folder, read as one import. One capture per category keeps cosmetics out of the scan, and cosmetics read as the Warframe they belong to are most of what ends up in the review queue.":
        "Todas las grabaciones y capturas de la carpeta, leídas como 1 importación. 1 captura por categoría deja los cosméticos fuera del escaneo, y los cosméticos leídos como el warframe al que pertenecen son la mayoría de lo que acaba en la revisión.",
    "No file selected.":
        "Ningún archivo seleccionado.",
    "Start scan":
        "Iniciar escaneo",
    "No recording has been applied yet — the inventory is empty or hand-entered.":
        "Aún no se ha aplicado ninguna grabación: el inventario está vacío o se escribió a mano.",
    "Currently recorded from a recording: {parts} part(s) across {kinds} kind(s), {items} built item(s). Applying a new scan replaces these — a recording is a photo of the current state, not an addition to it.":
        "Registrado ahora a partir de una grabación: {parts} pieza(s) de {kinds} tipo(s), {items} objeto(s) construido(s). Aplicar un escaneo nuevo los reemplaza: una grabación es una foto del estado actual, no una suma.",
    "These were read by an older version of the reader (revision {stored}, now {current}). Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Los leyó una versión anterior del lector (revisión {stored}, ahora {current}). En particular, las cantidades apiladas salían mal tan seguido como bien antes de la actual. Escanear de nuevo los reemplaza.",
    "These were read by an older version of the reader. Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Los leyó una versión anterior del lector. En particular, las cantidades apiladas salían mal tan seguido como bien antes de la actual. Escanear de nuevo los reemplaza.",
    "Choose inventory recording":
        "Elegir grabación del inventario",
    "Video files (*.mp4 *.mkv *.webm *.mov *.avi);;All files (*)":
        "Archivos de video (*.mp4 *.mkv *.webm *.mov *.avi);;Todos los archivos (*)",
    "Choose a folder of captures":
        "Elige una carpeta de capturas",
    "Nothing to read":
        "Nada que leer",
    "That folder holds no recordings or screenshots.\n\nLooked for: {suffixes}":
        "Esa carpeta no tiene grabaciones ni capturas de pantalla.\n\nSe buscó: {suffixes}",
    "Scanning...":
        "Escaneando...",
    "estimating…":
        "estimando…",
    "Cancel scan":
        "Cancelar escaneo",
    "There are no item names to match tiles against, so this scan would read every tile and recognise none of them.\n\nOpen Setup, press Download game data, then scan.":
        "No hay nombres de objetos con qué comparar las casillas, así que este escaneo leería todas y no reconocería ninguna.\n\nAbre Preparación, presiona “Descargar datos del juego” y escanea.",
    "This game language cannot be read yet":
        "Este idioma del juego aún no se puede leer",
    "The game is set to {language}, and a recording of it cannot be read here yet:\n\n{problem}.":
        "El juego está en {language} y aquí todavía no se puede leer una grabación suya:\n\n{problem}.",
    "Scanning {path}":
        "Escaneando {path}",
    "{stage} — estimating…":
        "{stage}: estimando…",
    "{stage} — about {minutes} min left":
        "{stage}: quedan unos {minutes} min",
    "{stage} — about {seconds} s left":
        "{stage}: quedan unos {seconds} s",
    "Cancelling…":
        "Cancelando…",
    "stopping — the frame being read has to finish first":
        "deteniendo: primero tiene que terminar el fotograma que se está leyendo",
    "Scan failed":
        "Falló el escaneo",
    "Could not open the review":
        "No se pudo abrir la revisión",
    "The scan finished but preparing the review failed:\n\n{error}\n\nThe scan itself is not lost — nothing has been written, and running it again after the fault is fixed will not cost anything else.":
        "El escaneo terminó, pero falló la preparación de la revisión:\n\n{error}\n\nEl escaneo no se perdió: no se ha escrito nada y repetirlo después de arreglar el fallo no costará nada más.",
    "No grid found":
        "No se encontró ninguna cuadrícula",
    "Needs review":
        "Por revisar",
    "Accepted":
        "Aceptadas",
    "Search a reading or a name":
        "Buscar una lectura o un nombre",
    "Narrow the list to rows whose reading, answer or reason contains this text. The filter above still applies.":
        "Limita la lista a las filas cuya lectura, respuesta o motivo contenga este texto. El filtro de arriba sigue en vigor.",
    "↑↓ move  ·  Shift+↑↓ next/previous question  ·  Num 1-6 pick  ·  Num 0 ignore  ·  Num +/- or Ctrl+↑↓ count  ·  Enter next  ·  Esc back  ·  M type a name  ·  Space keep/drop  ·  click a tile to see where it came from":
        "↑↓ mover  ·  Shift+↑↓ pregunta siguiente/anterior  ·  Num 1-6 elegir  ·  Num 0 ignorar  ·  Num +/- o Ctrl+↑↓ cantidad  ·  Enter siguiente  ·  Esc volver  ·  M escribir un nombre  ·  Space mantener/descartar  ·  clic en una casilla para ver de dónde salió",
    "Discard import":
        "Descartar importación",
    "Throw this scan away. Nothing has been written yet.":
        "Tira este escaneo. Aún no se ha escrito nada.",
    "Next question  (Enter)":
        "Siguiente pregunta  (Enter)",
    "Finish review":
        "Terminar revisión",
    "No tile in the recording could be read. Check that the capture shows the inventory screen and that the names are legible in it.":
        "No se pudo leer ninguna casilla de la grabación. Comprueba que la captura muestra la pantalla del inventario y que los nombres se leen en ella.",
    "Nothing was recognised. {reason}":
        "No se reconoció nada. {reason}",
    "{sure} tile(s) read without a question, {asked} across {readings} reading(s) to answer. Every tile is in this list.":
        "{sure} casilla(s) leídas sin preguntas, {asked} en {readings} lectura(s) por responder. Todas las casillas están en esta lista.",
    "ignored":
        "ignorado",
    "{left} question(s) left  ·  {rows} row(s) shown":
        "quedan {left} pregunta(s)  ·  {rows} fila(s) visibles",
    "Every question answered  ·  {rows} row(s) shown":
        "Todas las preguntas respondidas  ·  {rows} fila(s) visibles",
    "Choose again":
        "Elegir otra vez",
    "Review anyway":
        "Revisar igualmente",
    "Discard this import?":
        "¿Descartar esta importación?",
    "The scan and every decision made in the review will be thrown away. Nothing has been written to the database.":
        "Se perderán el escaneo y todas las decisiones tomadas en la revisión. No se ha escrito nada en la base de datos.",
    "Unreviewed readings":
        "Lecturas sin revisar",
    "This capture showed the following counts. Applying replaces the recorded count for each checked row with what was seen.":
        "Esta captura mostró las siguientes cantidades. Aplicar reemplaza la cantidad registrada de cada fila marcada con lo que se vio.",
    "Apply":
        "Aplicar",
    "Kind":
        "Tipo",
    "Name":
        "Nombre",
    "Currently recorded":
        "Registrado ahora",
    "Write this":
        "Escribir esto",
    "Write to database":
        "Guardar en la base de datos",
    "Some typed names matched nothing":
        "Algunos nombres escritos no coinciden con nada",
    "These were typed by hand but do not match anything in the database, so they cannot be written:\n\n  {names}\n\nGo back and correct them, or leave them — everything else on this page is unaffected.":
        "Estos se escribieron a mano pero no coinciden con nada de la base de datos, así que no se pueden guardar:\n\n  {names}\n\nVuelve y corrígelos, o déjalos: el resto de esta página no se ve afectado.",
    "{kind}, gone?{source}":
        "{kind}, ¿ya no está?{source}",
    "{kind}, built":
        "{kind}, construido",
    "not mastered":
        "sin dominar",
    "rank 30 seen":
        "rango 30 visto",
    "Type a different number if the scan miscounted.":
        "Escribe otro número si el escaneo contó mal.",
    "{lowered} row(s) at the top would write 0 or less than is recorded ({gone} gone?, {built} built). Look at those first.":
        "{lowered} fila(s) de arriba escribirían 0 o menos de lo registrado ({gone} “¿ya no está?”, {built} construidas). Revísalas primero.",
    "Rows marked \"gone?\" were recorded before and are absent from this capture. They are proposed as 0 and left unchecked: absence is weaker evidence than presence, since a category you did not capture looks exactly like one you sold. A part being built in the foundry is missing from every capture too: if you know it is there, leave the row unchecked. Rows from your own hand entries or relic picks are marked.":
        "Las filas marcadas “¿ya no está?” estaban registradas antes y no aparecen en esta captura. Se proponen como 0 y quedan sin marcar: la ausencia es una prueba más débil que la presencia, porque una categoría que no capturaste se ve igual que una que vendiste. Una pieza que se está construyendo en la fundición también falta en toda captura: si sabes que está ahí, deja la fila sin marcar. Las filas de tus entradas a mano o de elecciones de reliquia están marcadas.",
    " (by hand)":
        " (a mano)",
    " (picked)":
        " (elegido)",
    " (test)":
        " (prueba)",
    " (profile)":
        " (perfil)",
    "{category} parts":
        "piezas de {category}",
    "built {category} items":
        "objetos de {category} construidos",
    "Too few tiles to judge: {groups}. Nothing there is proposed as gone.":
        "Demasiado pocas casillas para juzgar: {groups}. Allí no se propone nada como desaparecido.",
    "{missing} of {total} recorded {group} are absent from this capture. If the recording did not reach the end of the tab, leave them unticked.":
        "Faltan en esta captura {missing} de {total} {group} registrados. Si la grabación no llegó al final de la pestaña, déjalos sin marcar.",
    "{missing} of {total} recorded {group} ({share}) are absent from this capture — too many to be sales, so they are left alone. Capture that tab again if they really are gone.":
        "Faltan en esta captura {missing} de {total} {group} registrados ({share}): demasiados para ser ventas, así que no se tocan. Captura esa pestaña otra vez si de verdad ya no están.",
    "Import applied":
        "Importación aplicada",
    "Wrote {written} record(s), {moved} of them a change.\n\nRecorded as import #{journal}. The Import page lists it with what it moved, and can take it back.":
        "Se escribieron {written} registro(s), {moved} de ellos con cambios.\n\nQuedó como importación n.º {journal}. La página Importar la enumera con lo que movió y puede deshacerla.",
    "set mastered":
        "conjunto dominado",
    "Its recipe asks for {needed}, but the set is built and nothing else is built from it":
        "Su receta pide {needed}, pero el conjunto está construido y no se construye nada más con ella",
    "Its recipe asks for {needed}, but the set is mastered and nothing else is built from it":
        "Su receta pide {needed}, pero el conjunto está dominado y no se construye nada más con ella",
    "Its recipe asks for {needed}":
        "Su receta pide {needed}",
    "Inventory":
        "Inventario",
    "Progress":
        "Progreso",
    "Duplicates":
        "Duplicados",
    "Add and correct":
        "Añadir y corregir",
    "Nothing tracked has parts or a finished copy recorded yet. Use Collection → Add and correct, or import a recording on the Import page.":
        "Aún no hay nada con seguimiento que tenga piezas o una copia terminada registradas. Usa Colección → Añadir y corregir o importa una grabación en la página Importar.",
    "Parts held":
        "Piezas que tienes",
    "Built":
        "Construidos",
    "Double-click a row to see what the set still needs, or click a heading to reorder the list.":
        "Haz doble clic en una fila para ver lo que le falta al conjunto o clic en un encabezado para reordenar la lista.",
    "These numbers were read by an older version":
        "Estos números los leyó una versión anterior",
    "Stack counts in particular: a fixed piece of tile artwork used to be read as a count on things that do not stack, so a Warframe can appear here four times over. Re-import the recording to replace them — nothing else needs doing.":
        "En particular las cantidades apiladas: un dibujo fijo de la casilla se leía como cantidad en cosas que no se apilan, así que un warframe puede aparecer aquí 4 veces. Importa la grabación otra vez para reemplazarlos; no hace falta nada más.",
    "sets complete":
        "conjuntos completos",
    "sets partial":
        "conjuntos parciales",
    "copies built":
        "copias construidas",
    "items touched":
        "objetos tocados",
    "Nothing recorded yet":
        "Aún no hay nada registrado",
    "The inventory only knows what you tell it. The game shows what is in your pockets and never what you have already built, so a part you spent looks the same as one you never had. There are two ways to fill it in:\n\n1. Add entries by hand under Collection → Add and correct — quick for a handful of items you already know you have or have built.\n\n2. Record a screen capture of your inventory and read it in on the Import page — the way to capture everything at once, including duplicates and quantities.\n\nAn empty list here is not a bug: it means nothing has been recorded, not that you own nothing.":
        "El inventario solo sabe lo que tú le dices. El juego muestra lo que llevas encima y nunca lo que ya construiste, así que una pieza gastada se ve igual que una que nunca tuviste. Hay 2 formas de rellenarlo:\n\n1. Añade entradas a mano en Colección → Añadir y corregir: rápido para unos pocos objetos que ya sabes que tienes o construiste.\n\n2. Graba una captura de pantalla de tu inventario y léela en la página Importar: la forma de capturar todo de una vez, incluidos duplicados y cantidades.\n\nUna lista vacía aquí no es un error: significa que no se ha registrado nada, no que no tengas nada.",
    "Parts free to trade — extras worth ducats":
        "Piezas libres para comerciar: sobrantes que valen ducados",
    "Duplicate built items — check before you sell":
        "Objetos construidos duplicados: revisa antes de vender",
    "No part is held beyond what its set needs.":
        "No tienes ninguna pieza por encima de lo que necesita su conjunto.",
    "You have":
        "Tienes",
    "Kept back":
        "Reservadas",
    "Spare":
        "Sobran",
    "Why":
        "Motivo",
    "Ducats each":
        "Ducados c/u",
    "Sellable value":
        "Valor vendible",
    "No duplicate built items recorded yet.":
        "Aún no hay objetos construidos duplicados registrados.",
    "{name} (needs {needed}x)":
        "{name} (necesita {needed}x)",
    "still needed for {names} — do not sell blindly":
        "aún la necesitan {names}: no vendas a ciegas",
    "not needed elsewhere — safe ducat fodder":
        "no la necesita nada más: perfecta para ducados",
    "Verdict":
        "Veredicto",
    "Add or update an entry":
        "Añadir o actualizar una entrada",
    "Name, e.g. {part} or {relic}": "Nombre, p. ej. {part} o {relic}",
    "How many you hold in total, not how many to add":
        "Cuántos tienes en total, no cuántos añadir",
    "How many you hold at this rank, not how many to add":
        "Cuántos tienes en este rango, no cuántos añadir",
    "Save as:":
        "Guardar como:",
    "Choose...":
        "Elegir...",
    "Built item":
        "Objeto construido",
    "Type a part, a finished item or a relic; the form works out which. The number is the new total, not an addition: found a third Lith Q3 and holding two, enter 3. A count of 0 removes the entry. Built items are worth entering: the game cannot show you what you have already spent parts on. A relic without a refinement in brackets is taken as {intact} — write it as it reads on the tile, e.g. {relic}.":
        "Escribe una pieza, un objeto terminado o una reliquia; el formulario averigua cuál es. El número es el total nuevo, no una suma: si encuentras una tercera Lith Q3 y tienes 2, escribe 3. Una cantidad de 0 quita la entrada. Vale la pena anotar los objetos construidos: el juego no puede mostrarte en qué ya gastaste piezas. Una reliquia sin refinamiento entre paréntesis se toma como {intact}; escríbela como se lee en la casilla, p. ej. {relic}.",
    "Mastery":
        "Maestría",
    "Item, e.g. Rhino Prime":
        "Objeto, p. ej. Rhino Prime",
    "Mastery is kept when an item is sold, so an import can set this but never take it back. Anything levelled and sold before the first scan has to be entered here.":
        "La maestría se conserva al vender un objeto, así que una importación puede marcarla pero nunca quitarla. Lo que subiste y vendiste antes del primer escaneo se anota aquí.",
    "Mastery for items you levelled and sold is imported from your Warframe profile — on the Import page.":
        "La maestría de objetos que subiste y vendiste se importa de tu perfil de Warframe, en la página Importar.",
    "Recorded by source":
        "Registrado por origen",
    "Remove everything from this source":
        "Quitar todo de este origen",
    "Backup":
        "Copia",
    "Save a backup...":
        "Guardar una copia...",
    "Restore from a backup...":
        "Restaurar una copia...",
    "Save the inventory":
        "Guardar el inventario",
    "Backup (*.json);;All files (*)":
        "Copia de seguridad (*.json);;Todos los archivos (*)",
    "Could not write it: {error}":
        "No se pudo escribir: {error}",
    "A backup written by this tool":
        "Una copia escrita por este programa",
    "at an unknown time":
        "en un momento desconocido",
    "Nothing was restored. {reason}":
        "No se restauró nada. {reason}",
    "No item called {name}.":
        "No hay ningún objeto llamado {name}.",
    "{name} is now mastered.":
        "{name} está ahora dominado.",
    "{name} is now not mastered.":
        "{name} ya no está dominado.",
    "{done} of {total} tracked items.":
        "{done} de {total} objetos con seguimiento.",
    ("kind", "part"):
        "pieza",
    ("kind", "built item"):
        "objeto construido",
    ("kind", "relic"):
        "reliquia",
    "{name} is not counted: Forma, Kuva and the like are not inventory.":
        "{name} no se cuenta: Forma, Kuva y similares no son inventario.",
    "Did you mean: {names}?":
        "¿Querías decir: {names}?",
    "Enter a name first.":
        "Primero escribe un nombre.",
    "{name} is both a part and a built item. Choose which one under Save as.":
        "{name} es pieza y también objeto construido. Elige cuál en “Guardar como”.",
    "Nothing called {name}.":
        "No hay nada llamado {name}.",
    "{label}: built x{count}":
        "{label}: construido x{count}",
    "On record: {label} ({kind}) — {held}. Save writes the number on the right, so use the arrow to add one.":
        "Registrado: {label} ({kind}): {held}. Guardar escribe el número de la derecha, así que usa la flecha para sumar 1.",
    "Removed":
        "Quitados",
    "Nothing recorded yet.":
        "Aún no hay nada registrado.",
    "read from a recording":
        "leído de una grabación",
    "from your Warframe profile":
        "de tu perfil de Warframe",
    "recorded after a relic run":
        "registrado tras una misión de reliquias",
    "entered by hand":
        "escrito a mano",
    "restored by an undo":
        "restaurado al deshacer",
    "written by the self-test":
        "escrito por la autoprueba",
    "Spare parts — {total} ducats from {copies} part(s) of {kinds} kind(s)":
        "Piezas sobrantes: {total} ducados de {copies} pieza(s) de {kinds} tipo(s)",
    "{total} part(s) across {rows} kind(s) — {where}":
        "{total} pieza(s) en {rows} tipo(s): {where}",
    "{total} built item(s) across {rows} kind(s) — {where}":
        "{total} objeto(s) construido(s) en {rows} tipo(s): {where}",
    "{rows} item(s) marked as mastered, none held — {where}":
        "{rows} objeto(s) marcados como dominados, ninguno en propiedad: {where}",
    "Unticked readings are not written":
        "Las lecturas sin marcar no se guardan",
    "How many of these you actually have":
        "Cuántos de estos tienes de verdad",
    "Wrong?":
        "¿Mal?",
    "Show the alternatives for this reading":
        "Mostrar las alternativas de esta lectura",
    "read \"{reading}\"":
        "se leyó “{reading}”",
    "What past imports wrote":
        "Lo que escribieron las importaciones anteriores",
    "Take this import back":
        "Deshacer esta importación",
    "Read as":
        "Leído como",
    "Was":
        "Antes",
    "Now":
        "Ahora",
    "Change":
        "Cambio",
    "#{id}  ·  {time}  ·  {changed} change(s) of {rows}":
        "#{id}  ·  {time}  ·  {changed} cambio(s) de {rows}",
    "(taken back)":
        "(deshecha)",
    "{tiles} tile(s) read, {questions} needed review. From {source}.":
        "{tiles} casilla(s) leídas, {questions} necesitaron revisión. De {source}.",
    "Take import #{id} back?":
        "¿Deshacer la importación n.º {id}?",
    "Import taken back":
        "Importación deshecha",
    "read as \"{reading}\"":
        "leído como “{reading}”",
    "\"{reading}\"":
        "“{reading}”",
    "Ignore — this tile is not a second one":
        "Ignorar: esta casilla no es una segunda",
    "Ignore — not a tracked item":
        "Ignorar: no es un objeto con seguimiento",
    "Manual:":
        "Manual:",
    "a name — a relic may carry its refinement, e.g. {relic}":
        "un nombre; una reliquia puede llevar su refinamiento, p. ej. {relic}",
    "How many:":
        "Cuántos:",
    "How many of this you actually have":
        "Cuántos de esto tienes de verdad",
    "matches a known item":
        "coincide con un objeto conocido",
    "will be written as “{name}”":
        "se escribirá como “{name}”",
    "no such name — did you mean “{name}”?":
        "no existe ese nombre; ¿querías decir “{name}”?",
    "no such name — this will not be written":
        "no existe ese nombre; no se escribirá",
    "Click to see where this came from":
        "Haz clic para ver de dónde salió",
    "Click to see this tile full size":
        "Haz clic para ver esta casilla en tamaño completo",
    "Where this came from":
        "De dónde salió",
    "Close  (Esc)":
        "Cerrar  (Esc)",
    ("kind", "item"):
        "objeto",
    ("kind", "mastery"):
        "maestría",
    ("category", "warframe"):
        "Warframe",
    ("category", "primary"):
        "Primaria",
    ("category", "secondary"):
        "Secundaria",
    ("category", "melee"):
        "Cuerpo a cuerpo",
    ("category", "archwing"):
        "Archwing",
    ("category", "archgun"):
        "Archcañón",
    ("category", "archmelee"):
        "Arch cuerpo a cuerpo",
    ("category", "necramech"):
        "Necramech",
    ("category", "companion"):
        "Compañero",
    ("category", "companion_weapon"):
        "Arma de compañero",
    ("category", "beast"):
        "Bestia",
    ("category", "amp"):
        "Amp",
    ("category", "weapon"):
        "Arma",
    ("category", "special"):
        "Especial",
    ("category", "other"):
        "Otro",
    ("category", "component_only"):
        "Solo componente",
    ("category", "reward_other"):
        "Otra recompensa",
    ("category", "unknown"):
        "Desconocido",
    "the {language} names of the game are not downloaded yet: update the game data, then read the recording again":
        "los nombres del juego en {language} aún no están descargados: actualiza los datos del juego y lee la grabación otra vez",
    "the {language} names of the things that are not tracked are missing: update the game data, or they may be read as tracked ones":
        "faltan los nombres en {language} de lo que no se sigue: actualiza los datos del juego o pueden leerse como cosas con seguimiento",
    "{file} is {width}x{height} pixels, more than the limit of {limit} ([inventory] max_image_pixels in the config).":
        "{file} mide {width}x{height} píxeles, más que el límite de {limit} ([inventory] max_image_pixels en la configuración).",
    "{file} is too large: {error}":
        "{file} es demasiado grande: {error}",
    "column fit too weak (score {score}) — is this an inventory recording?":
        "ajuste de columnas muy débil (puntuación {score}): ¿es una grabación del inventario?",
    "too few populated rows to estimate the row pitch":
        "muy pocas filas con contenido para estimar la separación de filas",
    "row fit weak (score {score})":
        "ajuste de filas débil (puntuación {score})",
    ("scan stage", "re-reading names"):
        "releyendo nombres",
    ("scan stage", "checking repeats"):
        "comprobando repeticiones",
    ("scan stage", "reading stack counts"):
        "leyendo cantidades apiladas",
    ("scan stage", "reading"):
        "leyendo",
    "cancelled":
        "cancelado",
    "{stage} {done}, estimating...":
        "{stage} {done}, estimando...",
    "{minutes}:{seconds} left":
        "quedan {minutes}:{seconds}",
    "{seconds}s left":
        "quedan {seconds} s",
    "{stage} {percent}  ({done}/{total}, {words} words, {left})":
        "{stage} {percent}  ({done}/{total}, {words} palabras, {left})",
    "this tile's own name reads \"{own}\", which is longer than \"{page}\" — the picture says which":
        "el nombre propio de esta casilla dice “{own}”, que es más largo que “{page}”: la imagen dice cuál",
    "the tile reads as the blueprint of {name}, not the built item — the picture says which":
        "la casilla se lee como el plano de {name}, no como el objeto construido: la imagen dice cuál",
    "no rank was read under the name, so this may be the blueprint of {name} — the picture says which":
        "no se leyó ningún rango bajo el nombre, así que puede ser el plano de {name}: la imagen dice cuál",
    "this tile's own name reads \"{own}\", the page pass read \"{page}\" — the picture says which":
        "el nombre propio de esta casilla dice “{own}”, la lectura de la página dio “{page}”: la imagen dice cuál",
    "the stack count read differently in different frames ({counts}) — {value} is what most of them said":
        "la cantidad apilada se leyó distinta en distintos fotogramas ({counts}): {value} es lo que dijo la mayoría",
    "{name} has a Prime version, and a reading that lost the word would look exactly like this":
        "{name} tiene una versión Prime y una lectura que perdiera la palabra se vería justo así",
    "the reading does not clearly carry the word {word}":
        "la lectura no muestra claramente la palabra {word}",
    "folder: {videos} recording(s) and {pictures} screenshot(s)":
        "carpeta: {videos} grabación(es) y {pictures} captura(s) de pantalla",
    ("scan stage", "sampling"):
        "muestreando",
    "cancelled after {frames} frames — the partial result is still usable":
        "cancelado tras {frames} fotogramas: el resultado parcial aún sirve",
    "this import shows the tab {tab}, which lists the whole inventory: record one tab at a time instead":
        "esta importación muestra la pestaña {tab}, que enumera todo el inventario: mejor graba 1 pestaña cada vez",
    "tile grid remembered from an earlier scan: {rows}px rows, {columns}px columns":
        "cuadrícula de casillas recordada de un escaneo anterior: filas de {rows}px, columnas de {columns}px",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s) (spread {spread}px)":
        "cuadrícula de casillas medida en la imagen: filas de {rows}px, columnas de {columns}px, de {frames} fotograma(s) (dispersión {spread}px)",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s)":
        "cuadrícula de casillas medida en la imagen: filas de {rows}px, columnas de {columns}px, de {frames} fotograma(s)",
    ("scan stage", "sweeping the grid"):
        "recorriendo la cuadrícula",

    # -- collection, ducats, rivens, trading, item window, market -----------
    "Everything recorded: what is held, what each set needs, and what drops it.":
        "Todo lo registrado: lo que tienes, lo que necesita cada conjunto y lo que lo suelta.",
    "Items":
        "Objetos",
    "Relics":
        "Reliquias",
    "Everything you can hand to the kiosk without costing a set a piece. Checked against every recipe first.":
        "Todo lo que puedes entregar en el quiosco sin dejar un conjunto sin una pieza. Antes se compara con cada receta.",
    "{item} (needs {count}x)":
        "{item} (necesita {count}x)",
    "{ducats} in spare parts":
        "{ducats} en piezas sobrantes",
    "{ducats} in mastered sets":
        "{ducats} en conjuntos dominados",
    "Nothing spare on the shelf.":
        "No tienes nada de sobra.",
    "{ducats} of those ducats sit in pieces that also form whole mastered sets below. Trade the parts or sell the set — not both, so they count once here.":
        "{ducats} de esos ducados están en piezas que además forman conjuntos dominados completos abajo. Cambia las piezas o vende el conjunto, no ambos, así que aquí cuentan 1 vez.",
    "Copies a set no longer has a claim on. A recipe holds its count back while the set is still worth building; once its mastery is banked, the whole holding is surplus — unless the item is itself a piece of something not yet mastered, which keeps its own pieces on the shelf.":
        "Copias sobre las que ya ningún conjunto tiene derecho. Una receta reserva su cantidad mientras el conjunto aún vale la pena construirlo; una vez asegurada la maestría, todo lo que tienes sobra, salvo que el objeto sea a su vez pieza de algo sin dominar, que conserva sus propias piezas.",
    "Spare part":
        "Pieza sobrante",
    "Each":
        "Cada una",
    "Total":
        "Total",
    "Click a part to see its set, a heading to reorder, or the last column once it has left the shelf":
        "Haz clic en una pieza para ver su conjunto, en un encabezado para reordenar o en la última columna cuando ya no la tengas",
    "{held} held, {kept} kept back for the recipe":
        "tienes {held}, {kept} reservadas para la receta",
    "The set is complete and mastered — it is offered whole further down as well, and it is worth more to a player than to the kiosk":
        "El conjunto está completo y dominado: también se ofrece entero más abajo y vale más para un jugador que para el quiosco",
    "Its set is built, and a built item is not traded, so nothing is kept back. Mastery comes from levelling the one you built.":
        "Su conjunto está construido y un objeto construido no se intercambia, así que no se reserva nada. La maestría llega al subir de nivel el que construiste.",
    "Its set is mastered, so nothing is kept back. Check you will not want to build one for its own sake.":
        "Su conjunto está dominado, así que no se reserva nada. Comprueba que no vayas a querer construir uno por gusto.",
    "No mastered set is sitting complete on the shelf.":
        "No tienes ningún conjunto dominado completo.",
    "Click a set to see it, a heading to reorder, or the last column once it has left the shelf":
        "Haz clic en un conjunto para verlo, en un encabezado para reordenar o en la última columna cuando ya no lo tengas",
    "Built more than once — {count}":
        "Construidos más de 1 vez: {count}",
    "Finished items you hold several of. Whether one is spare depends on what else eats it, which is the column on the right.":
        "Objetos terminados de los que tienes varios. Que alguno sobre depende de qué más lo consume, que es la columna de la derecha.",
    "Click an item to see it, a heading to reorder, or the last column once one has left the shelf":
        "Haz clic en un objeto para verlo, en un encabezado para reordenar o en la última columna cuando ya no tengas uno",
    "Nothing is kept back: its set is already built, and a built item is not traded. Building another would earn no mastery.":
        "No se reserva nada: su conjunto ya está construido y un objeto construido no se intercambia. Construir otro no daría maestría.",
    "Nothing is kept back: its set is already mastered, so the recipe has no further claim. Building one again would mean farming the pieces afresh.":
        "No se reserva nada: su conjunto ya está dominado, así que la receta no pide nada más. Volver a construirlo significaría farmear las piezas de nuevo.",
    "Nothing is kept back — this is the whole holding.":
        "No se reserva nada: esto es todo lo que tienes.",
    "It’s gone":
        "Ya no está",
    "Gone?":
        "¿Ya no está?",
    "Careful: {names} is built out of this. Selling one may cost you that set.":
        "Cuidado: con esto se construye {names}. Vender uno puede costarte ese conjunto.",
    "Mastery is kept.":
        "La maestría se conserva.",
    "No pieces of this set are recorded, so there is nothing to take off the shelf.":
        "No hay piezas de este conjunto registradas, así que no hay nada que quitar.",
    "These come off the shelf:\n\n{listing}\n\nMastery is kept — the points were banked at rank 30.":
        "Se quitan estas:\n\n{listing}\n\nLa maestría se conserva: los puntos se aseguraron en el rango 30.",
    "(bid {price}p)":
        "(oferta {price}p)",
    "Search items...":
        "Buscar objetos...",
    "Mastered":
        "Dominado",
    "Not mastered":
        "Sin dominar",
    "Select an item to see its set composition, ducat values and which relics drop each piece.":
        "Selecciona un objeto para ver la composición de su conjunto, los valores en ducados y qué reliquias sueltan cada pieza.",
    "{name}   built":
        "{name}   construido",
    "No matches.":
        "Sin coincidencias.",
    "No set pieces recorded for this item — it may be built from a blueprint and raw materials only.":
        "No hay piezas de conjunto registradas para este objeto: puede que se construya solo con un plano y materiales.",
    "Needed":
        "Necesitas",
    "{held}  (need {count} more)":
        "{held}  (faltan {count})",
    "Relics dropping {name}":
        "Reliquias que sueltan {name}",
    "No relic data.":
        "Sin datos de reliquias.",
    "{relic}   ·   you hold {held}":
        "{relic}   ·   tienes {held}",
    "{relic}   ·   none held":
        "{relic}   ·   ninguna",
    "Search relics, e.g. Axi H3...":
        "Buscar reliquias, p. ej. Axi H3...",
    "Select a relic to see what it drops and whether it is vaulted.":
        "Selecciona una reliquia para ver lo que suelta y si está en la bóveda.",
    "(vaulted)":
        "(en la bóveda)",
    "({count} different relics share this name)":
        "({count} reliquias distintas comparten este nombre)",
    "VAULTED":
        "EN LA BÓVEDA",
    "{share} of sources vaulted":
        "{share} de las fuentes en la bóveda",
    "Library":
        "Biblioteca",
    "What rivens for a weapon actually trade for — DE's weekly numbers for PC, real trades rather than listings. The roll dominates any single price; these are ballpark figures.":
        "Por cuánto se intercambian de verdad los agrietados de un arma: las cifras semanales de DE para PC, intercambios reales y no ofertas. La tirada pesa más que cualquier precio suelto; son cifras aproximadas.",
    "This week could not be fetched: {error}":
        "No se pudo descargar esta semana: {error}",
    "The week's riven prices could not be fetched: {error}\n\nThe next attempt happens on the next program start. The data changes once a week, so nothing is missed by waiting.":
        "No se pudieron descargar los precios de Agrietados de la semana: {error}\n\nEl siguiente intento es al iniciar el programa. Los datos cambian 1 vez por semana, así que no se pierde nada por esperar.",
    "Reading the week…":
        "Leyendo la semana…",
    "No data yet — the first successful weekly fetch fills this page.":
        "Aún no hay datos: la primera descarga semanal correcta llena esta página.",
    "Weapons":
        "Armas",
    "The stored weeks hold no weapon rows.":
        "Las semanas guardadas no tienen filas de armas.",
    "Filter by weapon name":
        "Filtrar por nombre de arma",
    "Every type":
        "Todos los tipos",
    "Weapon":
        "Arma",
    "Type":
        "Tipo",
    "Median unrolled":
        "Mediana sin tirar",
    "Median rolled":
        "Mediana tirado",
    "Max rolled":
        "Máx. tirado",
    "Trades":
        "Ventas",
    "Click a weapon for its week-by-week history, or a heading to reorder the list":
        "Haz clic en un arma para ver su historial semana a semana o en un encabezado para reordenar la lista",
    "Faint rows have two trades or fewer on record — a rumour, not a price. Trades reads week / all stored weeks.":
        "Las filas tenues tienen 2 ventas o menos registradas: un rumor, no un precio. Ventas se lee semana / todas las semanas guardadas.",
    "Weapons — {shown} of {total}":
        "Armas: {shown} de {total}",
    "Weapons — {total}":
        "Armas: {total}",
    "Veiled":
        "Sin revelar",
    "What an unopened riven of each type went for this week — the baseline under every unveiled number above.":
        "Por cuánto se vendió esta semana un agrietado sin abrir de cada tipo: la referencia bajo cada cifra de revelado de arriba.",
    "Avg":
        "Media",
    "Median":
        "Mediana",
    "Min–Max":
        "Mín–Máx",
    "{type} riven  ·  history grows locally — a week the tool never saw stays a gap":
        "agrietado de {type}  ·  el historial crece localmente: una semana que el programa no vio queda en blanco",
    "Week":
        "Semana",
    "Trades unrolled":
        "Ventas sin tirar",
    "Avg rolled":
        "Media tirado",
    "Min–Max rolled":
        "Mín–Máx tirado",
    "Stddev rolled":
        "Desv. tirado",
    "Trades rolled":
        "Ventas tirado",
    "Jan":
        "Ene",
    "Feb":
        "Feb",
    "Mar":
        "Mar",
    "Apr":
        "Abr",
    ("month", "May"):
        "May",
    "Jun":
        "Jun",
    "Jul":
        "Jul",
    "Aug":
        "Ago",
    "Sep":
        "Sep",
    "Oct":
        "Oct",
    "Nov":
        "Nov",
    "Dec":
        "Dic",
    "{month} {day}":
        "{day} {month}",
    "Prime sets you are missing parts of, as a message for the trading chat.":
        "Conjuntos Prime de los que te faltan piezas, como mensaje para el chat de comercio.",
    "Prime parts no set of yours needs, as a message for the trading chat.":
        "Piezas Prime que ningún conjunto tuyo necesita, como mensaje para el chat de comercio.",
    "Sets missing at most":
        "Faltan como máximo",
    "parts (0 = no limit)":
        "piezas (0 = sin límite)",
    "Cheapest seller asks at most":
        "El vendedor más barato pide como máximo",
    "platinum (0 = no limit)":
        "Platinum (0 = sin límite)",
    "Only sets I have not mastered":
        "Solo conjuntos que no he dominado",
    "Vaulted only":
        "Solo en la bóveda",
    "Include parts without a price":
        "Incluir piezas sin precio",
    "Trade for":
        "Cambiar por",
    "Message":
        "Mensaje",
    "Copy message":
        "Copiar mensaje",
    "Save as CSV...":
        "Guardar en CSV...",
    "Save as HTML...":
        "Guardar en HTML...",
    "Open in browser":
        "Abrir en el navegador",
    "Save as CSV opens in a spreadsheet; Save as HTML makes a page to look at, print or send. Open in browser writes that page to {path}, replacing it each time.":
        "Guardar en CSV se abre en una hoja de cálculo; Guardar en HTML crea una página para ver, imprimir o enviar. Abrir en el navegador escribe esa página en {path}, reemplazándola cada vez.",
    "Could not save the setting: {error}":
        "No se pudo guardar el ajuste: {error}",
    "Stock last changed: {stock}. Mastery last imported: {mastery}. Import first if either is old.":
        "Inventario cambiado por última vez: {stock}. Maestría importada por última vez: {mastery}. Si alguno es antiguo, importa primero.",
    "never recorded":
        "nunca registrado",
    "not recorded yet":
        "sin registrar aún",
    "Got one":
        "Conseguida",
    "No part matches the filters.":
        "Ninguna pieza coincide con los filtros.",
    "Count":
        "Cantidad",
    "Needs":
        "Necesita",
    "Got it?":
        "¿La tienes?",
    "Nothing to copy: no part matches the filters.":
        "Nada que copiar: ninguna pieza coincide con los filtros.",
    "Click an item to see its set, a heading to reorder, or the last column once it is booked":
        "Haz clic en un objeto para ver su conjunto, en un encabezado para reordenar o en la última columna cuando esté anotado",
    "{price}p · {age}":
        "{price}p · {age}",
    "Could not write {path}: {error}":
        "No se pudo escribir {path}: {error}",
    "Save the list as CSV":
        "Guardar la lista en CSV",
    "CSV (*.csv);;All files (*)":
        "CSV (*.csv);;Todos los archivos (*)",
    "Save the list as a web page":
        "Guardar la lista como página web",
    "Web page (*.html);;All files (*)":
        "Página web (*.html);;Todos los archivos (*)",
    "Saved the page to {path}.":
        "Página guardada en {path}.",
    "Opened {path}":
        "Se abrió {path}",
    "Copied ({count} characters). Paste it into the chat.":
        "Copiado ({count} caracteres). Pégalo en el chat.",
    "Copied":
        "Copiado",
    "{date} ({age})":
        "{date} ({age})",
    "Piece":
        "Pieza",
    "needs {pieces}":
        "necesita {pieces}",
    "{need}   (+{count} spare)":
        "{need}   (+{count} de sobra)",
    "Every piece is here — this set can be built.":
        "Están todas las piezas: este conjunto se puede construir.",
    "Relics that drop the missing pieces. \"Held\" counts what is in your inventory, at the refinement it is stored at — a relic you own is a relic you can open whether or not it still drops.":
        "Reliquias que sueltan las piezas que faltan. “Tienes” cuenta lo que hay en tu inventario, con el refinamiento guardado: una reliquia que tienes la puedes abrir, siga saliendo o no.",
    "Double-click a relic to see everything it drops":
        "Haz doble clic en una reliquia para ver todo lo que suelta",
    "{held} of {total} pieces held":
        "tienes {held} de {total} piezas",
    "built x{count}":
        "construido x{count}",
    "{count} (1 kept)":
        "{count} (guarda 1)",
    "0 (1 to keep)":
        "0 (guardar 1)",
    ("list", "and"):
        "y",
    "Keep one {item} for myself, not for crafting {parents}":
        "Guardar {item} para mí, no para fabricar {parents}",
    "With the box ticked the tool counts one {item} more than {parents} needs, and holds that many sets of pieces back.":
        "Con la casilla marcada, el programa cuenta 1 {item} más de lo que necesita {parents} y reserva esa cantidad de conjuntos de piezas.",
    "Keep one {item} for myself, not for crafting the items built from it":
        "Guardar {item} para mí, no para fabricar lo que se hace con él",
    "With the box ticked the tool counts one {item} more than the items built from it needs, and holds that many sets of pieces back.":
        "Con la casilla marcada, el programa cuenta 1 {item} más de lo que necesitan los objetos que se hacen con él y reserva esa cantidad de conjuntos de piezas.",
    "No price here is newer than {age}.":
        "Ningún precio aquí es más reciente que {age}.",
    "Refreshing is paused: warframe.market refused a request less than {age} ago.":
        "La actualización está en pausa: warframe.market rechazó una solicitud hace menos de {age}.",
    "{count} request(s) at two a second — about {seconds} second(s).":
        "{count} solicitud(es) a 2 por segundo: unos {seconds} segundo(s).",
    "Look up platinum prices ({count})":
        "Consultar precios en Platinum ({count})",
    "Platinum prices are current":
        "Los precios en Platinum están al día",
    "{cost} Prices fetched in the last {age} are not asked again, except {count} that an older version of the tracker stored.":
        "{cost} Los precios descargados en los últimos {age} no se vuelven a pedir, salvo {count} guardados por una versión anterior del programa.",
    "{cost} Prices fetched in the last {age} are not asked again.":
        "{cost} Los precios descargados en los últimos {age} no se vuelven a pedir.",
    "Refresh all prices ({count})":
        "Actualizar todos los precios ({count})",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone, except {count} that an older version of the tracker stored.":
        "{cost} Vuelve a preguntar aunque un precio se considera vigente durante {age}; el consultado hace menos de {recent} se deja, salvo {count} guardados por una versión anterior del programa.",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone.":
        "{cost} Vuelve a preguntar aunque un precio se considera vigente durante {age}; el consultado hace menos de {recent} se deja.",
    "Every price here was checked less than {age} ago.":
        "Todos los precios aquí se consultaron hace menos de {age}.",
    "Nothing here is traded on warframe.market.":
        "Nada de aquí se intercambia en warframe.market.",
    "Stopped: warframe.market refused a request in the meantime.":
        "Detenido: warframe.market rechazó una solicitud entretanto.",
    "Fetching the market's item list…":
        "Descargando la lista de objetos del mercado…",
    "Asking warframe.market… {done} of {total}":
        "Consultando warframe.market… {done} de {total}",
    "No refresh for {age}.":
        "No se actualiza durante {age}.",
    "warframe.market has not been asked yet.":
        "Aún no se ha consultado warframe.market.",
    "Prices from warframe.market, checked {dates}.":
        "Precios de warframe.market, consultados {dates}.",
    "the index is larger than {count} bytes":
        "el índice supera los {count} bytes",
    "warframe.market is rate-limiting this connection ({code}).":
        "warframe.market está limitando las solicitudes de esta conexión ({code}).",
    "warframe.market refused the request ({code}).":
        "warframe.market rechazó la solicitud ({code}).",
    "warframe.market answered {code}":
        "warframe.market respondió {code}",
    "warframe.market sent something that is not JSON":
        "warframe.market envió algo que no es JSON",
    "the item list came back empty":
        "la lista de objetos llegó vacía",
    "nothing in warframe.market's item list matches the stored game data":
        "nada de la lista de objetos de warframe.market coincide con los datos del juego guardados",
    ("dative", "{count} days"):
        "{count} días",
    "{count} days":
        "{count} días",
    "the riven file did not parse: {error}":
        "no se pudo analizar el archivo de agrietados: {error}",
    "no sources.riven_prices_url is configured":
        "no hay ningún sources.riven_prices_url configurado",
    "the riven file parsed to {count} rows where a week has ~800 — refusing to store it":
        "el archivo de agrietados dio {count} filas cuando una semana tiene unas 800: no se guarda",
    "the riven file is not readable text: {error}":
        "el archivo de agrietados no es texto legible: {error}",
    "{first} to {last}":
        "de {first} a {last}",
    "Companions":
        "Compañeros",
    "Companion Weapons":
        "Armas de compañero",
    "Arch-Gun":
        "Archcañón",
    "Parts (same ducat value)":
        "Piezas (mismo valor en ducados)",
    "Platinum":
        "Platinum",
    "Parts or platinum":
        "Piezas o Platinum",
    "{days} d ago":
        "hace {days} d",
    "needs {n}x {item}":
        "necesita {n}x {item}",
    "{path} is not a folder of your own that only you can open":
        "{path} no es una carpeta tuya que solo tú puedas abrir",
    # -- words for a first-time user, window sizes -----------------------------
    '{parts} parts and {items} built items read from a recording, last import {when}':
        '{parts} piezas y {items} objetos construidos leídos de una grabación, última importación {when}',
    'Deleted {holdings}, and {imports} import(s) from the history.\n\n{where}\n\nThe tracker starts again now.':
        'Se borraron: {holdings}; además, {imports} importación(es) del historial.\n\n{where}\n\nEl programa se reinicia ahora.',
    'Saved {holdings} and {dismissed} dismissed reading(s) to {path}.':
        'Se guardaron {holdings} y {dismissed} lectura(s) descartada(s) en {path}.',
    'Recorded now: {holdings}.':
        'Registrado ahora: {holdings}.',
    'In the backup: {holdings}, written {time}.':
        'En la copia: {holdings}, escrita {time}.',
    'Restored {holdings} and {dismissed} dismissed reading(s).':
        'Se restauraron {holdings} y {dismissed} lectura(s) descartada(s).',
    'Remove everything listed as {where}?':
        '¿Quitar todo lo que figura como {where}?',
    'Removed {holdings}.':
        'Se quitaron: {holdings}.',
    '{total} part(s) across {rows} kind(s)':
        '{total} pieza(s) en {rows} tipo(s)',
    '{total} built item(s) across {rows} kind(s)':
        '{total} objeto(s) construido(s) en {rows} tipo(s)',
    '{total} relic(s) across {rows} kind(s)':
        '{total} reliquia(s) en {rows} tipo(s)',
    '{rows} item(s) marked as mastered':
        '{rows} objeto(s) marcados como dominados',
    '{total} relic(s) across {rows} kind(s) — {where}':
        '{total} reliquia(s) en {rows} tipo(s): {where}',
    'the inventory has been deleted since':
        'el inventario se ha borrado desde entonces',
    'The reading failed: {detail}':
        'La lectura falló: {detail}',
    '"Read the names" recognised no name in these regions.':
        '“Leer los nombres” no reconoció ningún nombre en estas zonas.',
    'Nothing was recognised':
        'No se reconoció nada',
    'No weapon matches the filter.':
        'Ningún arma coincide con el filtro.',
    'Warframe probably uses this key itself. A key the game leaves alone, such as a function key, is safer.':
        'Es probable que Warframe use esta tecla. Es más segura una tecla que el juego no use, como una tecla de función.',
    'parts with ducats':
        'piezas con ducados',
    'set pieces':
        'piezas de conjuntos',
    'rewards not matched':
        'recompensas sin asignar',
    'look-alike names':
        'nombres parecidos',
    "names in the game's language":
        'nombres en el idioma del juego',
    'relics the page lists as dropping':
        'reliquias que salen según la página',
    'relic names known':
        'nombres de reliquia conocidos',
    'names available':
        'nombres disponibles',
    'could not reach {host}; check your internet connection':
        'no se pudo contactar con {host}; revisa tu conexión a internet',
    'could not reach the server; check your internet connection':
        'no se pudo contactar con el servidor; revisa tu conexión a internet',
    'something went wrong inside the tracker; the log file says more':
        'algo falló dentro del programa; el archivo de registro da más detalles',
    'create a report: Settings, tab Rewards':
        'crea un informe: Ajustes, pestaña Recompensas',
    '{key} is not a known key name':
        '{key} no es un nombre de tecla conocido',
    'does not load ({hint})':
        'no se carga ({hint})',
    'Building the item list from {count} downloaded file(s)…':
        'Creando la lista de objetos a partir de {count} archivo(s) descargado(s)…',
    'Item list built — {total} name(s) to match against. Vault status is not in it; Setup fetches that.':
        'Lista de objetos creada: {total} nombre(s) con los que comparar. No incluye el estado de bóveda; lo descarga Preparación.',
    'No game data yet — open Setup and press Download game data.':
        'Aún no hay datos del juego: abre Preparación y presiona “Descargar datos del juego”.',
    'Could not build the item list: {message} — open Setup and press Download game data.':
        'No se pudo crear la lista de objetos: {message}. Abre Preparación y presiona “Descargar datos del juego”.',
    'Remove these lines and use the measured values?':
        '¿Quitar estas líneas y usar los valores medidos?',
    'Wrong picture?':
        '¿Imagen equivocada?',
    'The kiosk pays {ducats} ducats. You have {held} now and {after} afterwards. {fate}':
        'El quiosco paga {ducats} ducados. Ahora tienes {held} y después tendrás {after}. {fate}',
    'You have {held} now and {after} afterwards. Mastery is kept.':
        'Ahora tienes {held} y después tendrás {after}. La maestría se conserva.',
    'Every piece held and the mastery already banked. Building these earns no points, so the pieces are worth more at the kiosk than in the foundry — and the whole set is worth more to another player than to the kiosk.':
        'Todas las piezas en propiedad y la maestría ya asegurada. Construirlos no da puntos, así que las piezas valen más en el quiosco que en la fundición, y el conjunto entero vale más para otro jugador que para el quiosco.',
    'Marked as gone: {count} × {name}. You now have {after}.':
        'Anotado que ya no está: {count} × {name}. Ahora tienes {after}.',
    'Marked as gone: 1 {name} set.':
        'Anotado que ya no está: 1 conjunto {name}.',
    'Mark as gone?':
        '¿Marcar que ya no está?',
    'Mark 1 built {name} as gone?':
        '¿Marcar que 1 unidad construida de {name} ya no está?',
    'Mark set as gone?':
        '¿Marcar que el conjunto ya no está?',
    'Mark 1 {name} set as gone?':
        '¿Marcar que 1 conjunto {name} ya no está?',
    'The first figure is the lowest asking price; "bid" is the highest offer of a buyer.':
        'La primera cifra es el precio de venta más bajo; “oferta” es lo máximo que ofrece un comprador.',
    'No open fissure matches the buttons above.':
        'Ninguna fisura abierta coincide con los botones de arriba.',
    'No relic of yours is of the era you picked.':
        'Ninguna de tus reliquias es de la era que elegiste.',
    'No relics are recorded yet. Record your relics on the Import page, or add them under Collection → Add and correct.':
        'Aún no hay reliquias registradas. Registra tus reliquias en la página Importar o añádelas en Colección → Añadir y corregir.',
    'None of your relics drops a part you are missing.':
        'Ninguna de tus reliquias da una pieza que te falte.',
    'The letter and the number after a part: how rare it is in this relic, and the chance to get it from one opening.':
        'La letra y el número tras una pieza: lo rara que es en esta reliquia y la probabilidad de obtenerla al abrir 1.',
    'No game data yet. Every tile would match nothing and the review would come back empty — open Setup and press Download game data first. It reuses what is already downloaded.':
        'Aún no hay datos del juego. Ninguna casilla coincidiría con nada y la revisión saldría vacía: abre Preparación y presiona “Descargar datos del juego” primero. Reutiliza lo que ya está descargado.',
    'Whole inventory recorded':
        'Se grabó el inventario entero',
    'This import shows the tab {tab}, which lists your whole inventory. The tool does not track most of what is on it, and the review will ask you many questions. Better record one tab at a time: the first step on this page lists them.\n\nReview it anyway?':
        'Esta importación muestra la pestaña {tab}, que enumera todo tu inventario. El programa no sigue la mayor parte de lo que hay en ella y la revisión te hará muchas preguntas. Mejor graba 1 pestaña cada vez: el primer paso de esta página las enumera.\n\n¿Revisarla de todos modos?',
    'Discard the scan?':
        '¿Descartar el escaneo?',
    'There is nothing to match tiles against yet — open Setup and press Download game data first.':
        'Aún no hay nada con qué comparar las casillas: abre Preparación y presiona “Descargar datos del juego” primero.',
    'No game data yet':
        'Aún no hay datos del juego',
    'There is no game data yet, so no tile could match anything — open Setup, press Download game data, and scan again.':
        'Aún no hay datos del juego, así que ninguna casilla podía coincidir: abre Preparación, presiona “Descargar datos del juego” y escanea otra vez.',
    'No inventory was found in this recording. Record one tab of the inventory per recording or screenshot, as the guide says under "Record your inventory".':
        'No se encontró ningún inventario en esta grabación. Graba 1 pestaña del inventario por grabación o captura de pantalla, como indica la guía en “Record your inventory”.',
    'Continue without them?':
        '¿Continuar sin ellas?',
    'Mark as not mastered':
        'Marcar como no dominado',
    'Restore this backup?':
        '¿Restaurar esta copia?',
    'Replace what is recorded with the backup?':
        '¿Reemplazar lo registrado con la copia?',
    '{label}: removed':
        '{label}: se quitó',
    'Remove this source?':
        '¿Quitar este origen?',
    'Mastery cannot be re-scanned, so save a backup first if you are unsure.':
        'La maestría no se puede volver a escanear, así que guarda antes una copia si no estás seguro.',
    'No relics yet. Use the Import page.':
        'Aún no hay reliquias. Usa la página Importar.',
    'No game data yet. Open Setup.':
        'Aún no hay datos del juego. Abre Preparación.',
    'Drawings over the game window. Mouse clicks go through them to the game, and nothing is sent to it. While the reward overlay is up, the tool looks at the heading of the reward screen to know when to take it away, and at your left clicks if it counts your pick.':
        'Dibujos sobre la ventana del juego. Los clics del ratón los atraviesan hasta el juego y no se le envía nada. Mientras el overlay de recompensas está visible, el programa mira el encabezado de la pantalla de recompensas para saber cuándo retirarlo, y tus clics izquierdos si cuenta tu elección.',
    "All back to the theme's colours":
        'Todos a los colores del tema',
    "Back to the theme's colour":
        'Volver al color del tema',
    'No piece matches the filter and the buttons above.':
        'Ninguna pieza coincide con el filtro y los botones de arriba.',
    'Every piece held and the mastery still owed. Building these is the shortest way to move the number at the top of the page.':
        'Todas las piezas en propiedad y la maestría sin ganar. Construirlos es la forma más rápida de subir la cifra de arriba.',
    'Marked as built: 1 {name}. The parts it took came off your inventory.':
        'Anotado como construido: 1 {name}. Las piezas usadas se descontaron de tu inventario.',
    'Mark as built?':
        '¿Marcar como construido?',
    'Mark 1 {name} as built?':
        '¿Marcar que construiste 1 {name}?',
    'game window name {window_class}   ·   hotkey {hotkey}':
        'nombre de la ventana del juego {window_class}   ·   tecla rápida {hotkey}',
    'not found — nothing matches {window_class}. "Detect..." (Settings, tab Capture) lists what is open.':
        'no encontrada: nada coincide con {window_class}. “Detectar...” (Ajustes, pestaña Captura) muestra lo que está abierto.',
    'Press the hotkey on a reward screen and the tool switches to this page, with the four options ranked. Its window does not come to the front by itself.':
        'Presiona la tecla rápida en una pantalla de recompensas y el programa cambia a esta página, con las 4 opciones ordenadas. Su ventana no pasa al frente por sí sola.',
    'Key name, e.g. F8':
        'Nombre de tecla, p. ej. F8',
    'Game window name':
        'Nombre de la ventana del juego',
    'Move pictures to the trash after':
        'Enviar imágenes a la papelera tras',
    'No window name':
        'Falta el nombre de ventana',
    'Written to {path}.\nThe hotkey and the window name are in use from now on; no restart is needed.':
        'Escrito en {path}.\nLa tecla rápida y el nombre de la ventana ya están en uso; no hace falta reiniciar.',
    '"{key}" is not a key name the tool knows (it wants names such as F8, PAUSE or BACKSLASH). Use "Choose a key..." and press the key instead.':
        '“{key}” no es un nombre de tecla que el programa conozca (quiere nombres como F8, PAUSE o BACKSLASH). Usa “Elegir tecla...” y presiona la tecla.',
    'Game window name is empty, so nothing was saved. It is the name the desktop knows the game\'s window by, and without it no screen can be read. With Warframe running, "Detect..." lists the open windows: double-click the game\'s.':
        'El nombre de la ventana del juego está vacío, así que no se guardó nada. Es el nombre con el que el escritorio conoce la ventana del juego, y sin él no se puede leer ninguna pantalla. Con Warframe en ejecución, “Detectar...” muestra las ventanas abiertas: haz doble clic en la del juego.',
    'Delete your inventory now?':
        '¿Borrar tu inventario ahora?',
    'Delete everything now?':
        '¿Borrar todo ahora?',
    'Restart now?':
        '¿Reiniciar ahora?',
    'Something is missing: {detail}. "Create report" (Settings, tab Rewards) lists every part.':
        'Falta algo: {detail}. “Crear informe” (Ajustes, pestaña Recompensas) muestra todos los componentes.',
    'Choose file...':
        'Elegir archivo...',
    'There is no X display, so the game window cannot be looked for. Warframe runs through XWayland on a Wayland desktop; if this stays, "Create report" (Settings, tab Rewards) tells more.':
        'No hay pantalla X, así que no se puede buscar la ventana del juego. En un escritorio Wayland, Warframe funciona a través de XWayland; si esto sigue así, “Crear informe” (Ajustes, pestaña Recompensas) dice más.',
    'No keyboard device can be read, although the "input" group is active. Is a keyboard connected? "Create report" (Settings, tab Rewards) lists what the tool sees.':
        'No se puede leer ningún teclado, aunque el grupo “input” está activo. ¿Hay un teclado conectado? “Crear informe” (Ajustes, pestaña Recompensas) muestra lo que ve el programa.',
    'The message and the web page are written in English, because other players read them.':
        'El mensaje y la página web están en inglés, porque los leen otros jugadores.',
    'Booked: 1 × {name}. You now have {count}.':
        'Anotado: 1 × {name}. Ahora tienes {count}.',
    'Undone. You have {count} × {name} again.':
        'Deshecho. Vuelves a tener {count} × {name}.',
    'You are not missing a part of any Prime set.':
        'No te falta ninguna pieza de ningún conjunto Prime.',
    'No spare Prime part: every part you hold is still needed by a set of yours.':
        'No sobra ninguna pieza Prime: algún conjunto tuyo aún necesita cada pieza que tienes.',
    'Nothing was undone: the number of {name} has changed since.':
        'No se deshizo nada: la cantidad de {name} ha cambiado desde entonces.',
    'You have {held} now and {after} afterwards.':
        'Ahora tienes {held} y después tendrás {after}.',
    'Mark 1 {name} as gone?':
        '¿Marcar que 1 {name} ya no está?',
    'Adds 1 of this part to your stock; Undo above takes it back.':
        'Añade 1 unidad de esta pieza a tu inventario; “Deshacer”, arriba, la quita.',
    'Undo':
        'Deshacer',
    'Takes this one booking back':
        'Deshace solo esta anotación',
    'Nothing to show yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.':
        'Aún no hay nada que mostrar: los datos del juego no están descargados. Abre Preparación (abajo a la izquierda) y presiona “Descargar datos del juego”.',
    'Nothing to show yet: no inventory is recorded. Record it on the Import page, or add items by hand under Collection → Add and correct.':
        'Aún no hay nada que mostrar: no hay ningún inventario registrado. Regístralo en la página Importar o añade objetos a mano en Colección → Añadir y corregir.',
    'Take import back?':
        '¿Deshacer importación?',
    'Choose a key...':
        'Elegir tecla...',
    'The lookup failed: {error}':
        'Falló la consulta: {error}',
    'Next automatic run: within {minutes} minutes if pictures are missing, and after the next import':
        'Próxima ejecución automática: en {minutes} minutos como máximo si faltan imágenes, y tras la próxima importación',
    'Marks everything this account has ever levelled to its rank cap, including items levelled and sold long ago. A scan cannot see those — nothing about them is on screen. With your account id in and the switch below on, the tool fetches your profile by itself, once a day.':
        'Marca todo lo que esta cuenta ha subido alguna vez hasta su rango máximo, incluidos objetos subidos y vendidos hace mucho. Un escaneo no puede verlos: no aparece nada de ellos en pantalla. Con el id de tu cuenta puesto y el interruptor de abajo activado, el programa descarga tu perfil solo, 1 vez al día.',
    'Next automatic fetch: within {minutes} minutes':
        'Próxima descarga automática: en {minutes} minutos como máximo',
    'This relic is not in the game data.':
        'Esta reliquia no está en los datos del juego.',
    ('riven', 'Rifle'):
        'Rifle',
    ('riven', 'Shotgun'):
        'Escopeta',
    ('riven', 'Pistol'):
        'Pistola',
    ('riven', 'Melee'):
        'Cuerpo a cuerpo',
    ('riven', 'Archgun'):
        'Archcañón',
    ('riven', 'Companion Weapon'):
        'Arma para compañero',
    ('mission', 'Capture'):
        'Captura',
    ('mission', 'Extermination'):
        'Exterminio',
    # -- added by tests/tools/catalogue_sync.py -------------------------------
    'That is not an account id: it has 24 characters, only the digits 0 to 9 and the letters a to f.':
        'Eso no es un id de cuenta: tiene 24 caracteres, solo las cifras del 0 al 9 y las letras de la a a la f.',
    'yesterday':
        'ayer',
    'last update {stamp} ({age})':
        'última actualización {stamp} ({age})',
    'found, last written {when} ({age})':
        'encontrado, escrito por última vez {when} ({age})',
    'Vault status refreshed {age}.':
        'Estado de bóveda actualizado {age}.',
    'Type the name of an item first.':
        'Primero escribe el nombre de un objeto.',
    'Already taken back. The table still shows what the import wrote.':
        'Ya estaba deshecha. La tabla sigue mostrando lo que escribió la importación.',
    'mods':
        'mods',
    'arcanes':
        'arcanos',
    'This deletes every part, item, relic, mod and arcane you own, all mastery, the import history and the dismissed readings.\n\nSettings, the downloaded game data, prices and the riven history stay.\n\nA backup of what is deleted goes to the trash first; "Restore from a backup..." on the Collection page, tab "Add and correct", reads it.\n\nThe tracker then starts again.':
        'Esto borra todas las piezas, objetos, reliquias, mods y arcanos que tienes, toda la maestría, el historial de importaciones y las lecturas descartadas.\n\nLos ajustes, los datos del juego descargados, los precios y el historial de Agrietados se quedan.\n\nPrimero va a la papelera una copia de lo que se borra; “Restaurar una copia...” en la página Colección, pestaña “Añadir y corregir”, la lee.\n\nDespués el programa se reinicia.',
    'Parts, built items, mastery, relics, mods, arcanes and the readings you have dismissed — everything you put in, and nothing that can be rebuilt from the manifests. Restoring replaces what is recorded.':
        'Piezas, objetos construidos, maestría, reliquias, mods, arcanos y las lecturas que descartaste: todo lo que tú pusiste y nada que se pueda reconstruir desde los manifiestos. Restaurar reemplaza lo registrado.',
    'This backup is from before mods and arcanes were kept; yours stay as they are.':
        'Esta copia de seguridad es anterior a que se guardaran los mods y arcanos; los tuyos se quedan como están.',
    'From {source}.':
        'De {source}.',
    ('kind', 'mod'):
        'mod',
    ('kind', 'arcane'):
        'arcano',
    'read from a file':
        'leído de un archivo',
    '{total} mod(s) and arcane(s) across {rows} kind(s) — {where}':
        '{total} mod(s) y arcano(s) de {rows} tipo(s): {where}',
    'warframe.market sent no list of orders':
        'warframe.market no envió ninguna lista de ofertas',
    '{total} mod(s) and arcane(s) across {rows} kind(s)':
        '{total} mod(s) y arcano(s) de {rows} tipo(s)',
    'Rank 0':
        'Rango 0',
    'Max rank':
        'Rango máx.',
    'Prices of mods and arcanes':
        'Precios de mods y arcanos',
    'Fetch the prices of mods and arcanes by itself':
        'Descargar solos los precios de mods y arcanos',
    'While the tracker is open it asks warframe.market by itself, one request for each mod or arcane, what you hold first. Prices of Prime parts still come only when you press a button or the reward hotkey.':
        'Mientras el programa está abierto, consulta warframe.market por sí solo, 1 solicitud por cada mod o arcano, primero lo que tienes. Los precios de las piezas Prime siguen llegando solo cuando presionas un botón o la tecla rápida de recompensas.',
    'Requests a minute, at most':
        'Solicitudes por minuto, como máximo',
    'Ask for a price again after':
        'Volver a pedir un precio tras',
    '{current} of {total} prices are current.':
        '{current} de {total} precios están al día.',
    "warframe.market's item list has no mods or arcanes stored yet.":
        'La lista de objetos de warframe.market aún no tiene guardados mods ni arcanos.',
    'Switched off.':
        'Desactivado.',
    'Asking warframe.market now.':
        'Consultando warframe.market ahora.',
    'Paused: warframe.market refused a request less than {age} ago.':
        'En pausa: warframe.market rechazó una solicitud hace menos de {age}.',
    'Waiting until {time}: the last request got no answer or failed.':
        'Esperando hasta las {time}: la última solicitud quedó sin respuesta o falló.',
    'Waiting while a page looks up prices.':
        'Esperando mientras una página consulta precios.',
    'Asking for them one after the other.':
        'Pidiéndolos uno tras otro.',
    'Waiting: the requests for the rest failed; they are asked again after {age}.':
        'Esperando: las solicitudes del resto fallaron; se repetirán tras {age}.',
    'Resting: no price is old enough to ask for again.':
        'En reposo: ningún precio es lo bastante antiguo para volver a pedirlo.',
    'Last fetched: {name}, {when}.':
        'Última descarga: {name}, {when}.',
    'Mods':
        'Mods',
    'Arcanes':
        'Arcanos',
    'Mod':
        'Mod',
    'Arcane':
        'Arcano',
    'Copies you can give away: of each mod, everything but one at its highest rank.':
        'Copias que puedes dar: de cada mod, todas salvo 1 en su rango más alto.',
    'Arcanes you can give away: what goes beyond a full stack of the highest rank.':
        'Arcanos que puedes dar: lo que supere una pila completa del rango máximo.',
    'Mods you do not have and warframe.market trades.':
        'Mods que no tienes y que se intercambian en warframe.market.',
    'Arcanes below a full stack of the highest rank, and how many unranked copies are still needed.':
        'Arcanos que no llegan a una pila completa del rango máximo y cuántas copias sin rango faltan aún.',
    'warframe.market’s list of mods and arcanes is not here yet. It comes by itself while the tracker is open, or press the button above.':
        'La lista de mods y arcanos de warframe.market aún no está aquí. Llega sola mientras el programa está abierto, o presiona el botón de arriba.',
    'No mod is missing.':
        'No falta ningún mod.',
    'Every arcane is at a full stack.':
        'Todos los arcanos tienen una pila completa.',
    'Nothing is recorded yet. Enter what you hold on the {page} page under Collection, or read a file in with the command “wf upgrades import FILE”.':
        'Aún no hay nada registrado. Anota lo que tienes en la página {page} de Colección o carga un archivo con el comando “wf upgrades import FILE”.',
    'Everything spare is under {price}p.':
        'Todo lo que sobra está por debajo de {price}p.',
    'No spare mod: of what warframe.market trades, you hold no copy you could give away.':
        'No sobra ningún mod: de lo que se intercambia en warframe.market, no tienes ninguna copia que puedas dar.',
    'No spare arcane: nothing goes beyond a full stack.':
        'No sobra ningún arcano: nada supera una pila completa.',
    'No price for these rows yet. Prices come by themselves while the tracker is open, or press the button below.':
        'Aún no hay precio para estas filas. Los precios llegan solos mientras el programa está abierto, o presiona el botón de abajo.',
    'No price for these rows yet. Press the button below to ask for them.':
        'Aún no hay precio para estas filas. Presiona el botón de abajo para pedirlos.',
    'Together: {platinum}p. Rows with too few offers are not counted.':
        'En total: {platinum}p. No se cuentan las filas con muy pocas ofertas.',
    'Which card is gone?':
        '¿Qué carta ya no está?',
    'Hide them':
        'Ocultarlas',
    'Show them':
        'Mostrarlas',
    'Fetch the market’s item list':
        'Descargar lista de objetos del mercado',
    'Prices fetched in the last {age} are not asked again.':
        'Los precios descargados en los últimos {age} no se vuelven a pedir.',
    'Worth':
        'Valor',
    'Not counted in the total: too few offers for a market price.':
        'No se cuenta en el total: muy pocas ofertas para un precio de mercado.',
    'The message is written in English, because other players read it.':
        'El mensaje está escrito en inglés porque lo leen otros jugadores.',
    'Save as a text file...':
        'Guardar como texto...',
    'Save the message as a text file':
        'Guardar el mensaje como archivo de texto',
    'Markdown (*.md);;All files (*)':
        'Markdown (*.md);;Todos los archivos (*)',
    'Saved the message to {path}.':
        'Mensaje guardado en {path}.',
    'Double-click a row to correct what you hold of it.':
        'Haz doble clic en una fila para corregir lo que tienes de eso.',
    'A ranked arcane counts as the unranked copies it holds.':
        'Un arcano con rango cuenta como las copias sin rango que contiene.',
    ('special of a mod', 'Requiem'):
        'Réquiem',
    ('special of a mod', 'Riven'):
        'Agrietado',
    ('special of a mod', 'Operator'):
        'Operador',
    ('special of a mod', 'Conclave'):
        'Cónclave',
    ('special of a mod', 'flawed'):
        'defectuoso',
    ('special of a mod', 'hidden'):
        'oculto',
    ('special of a mod', 'variant'):
        'variante',
    '{owned} of {total} owned':
        '{owned} de {total} en propiedad',
    '{owned} of {total} collected':
        '{owned} de {total} reunidos',
    'read {date}':
        'leído el {date}',
    'Nothing is recorded yet. Double-click a row to enter what you hold, or read a file in with the command “wf upgrades import FILE”.':
        'Aún no hay nada registrado. Haz doble clic en una fila para anotar lo que tienes o carga un archivo con el comando “wf upgrades import FILE”.',
    'Owned':
        'En propiedad',
    'Missing':
        'Faltan',
    'Search mods...':
        'Buscar mods...',
    'Search arcanes...':
        'Buscar arcanos...',
    'Max':
        'Máx.',
    'Have':
        'Tienes',
    'Copies':
        'Copias',
    'To max rank':
        'Hasta rango máx.',
    'rank not known':
        'rango desconocido',
    '×{count} (charges)':
        '×{count} (cargas)',
    'charges':
        'cargas',
    'Rank {rank}':
        'Rango {rank}',
    '{count} more':
        '{count} más',
    'done':
        'completo',
    'done, {count} spare':
        'completo, {count} de sobra',
    'checked {date}':
        'consultado el {date}',
    '{count} mod(s) and arcane(s)':
        '{count} mod(s) y arcano(s)',
    ('mod type', 'Warframe'):
        'Warframe',
    ('mod type', 'Primary'):
        'Primaria',
    ('mod type', 'Secondary'):
        'Secundaria',
    ('mod type', 'Melee'):
        'Cuerpo a cuerpo',
    ('mod type', 'Stance'):
        'Guardia',
    ('mod type', 'Aura'):
        'Aura',
    ('mod type', 'Sentinel'):
        'Centinela',
    ('mod type', 'Kavat'):
        'Kavat',
    ('mod type', 'Kubrow'):
        'Kubrow',
    ('mod type', 'Helminth Charger'):
        'Cargador Helminto',
    ('mod type', 'Archwing'):
        'Archwing',
    ('mod type', 'Arch-Gun'):
        'Archcañón',
    ('mod type', 'Arch-Melee'):
        'Archmelé',
    ('mod type', 'Railjack'):
        'Railjack',
    ('mod type', 'Parazon'):
        'Parazon',
    ('mod type', 'Requiem'):
        'Réquiem',
    ('mod type', 'Riven'):
        'Agrietado',
    ('mod type', 'Operator'):
        'Operador',
    ('mod type', 'Conclave'):
        'Cónclave',
    ('mod type', 'Flawed'):
        'Defectuoso',
    ('mod type', 'Hidden'):
        'Oculto',
    ('mod type', 'Variant'):
        'Variante',
}

PLURALS: dict = {
    ("{n} day ago", "{n} days ago"): ("hace {n} día",
         "hace {n} días"),
    ("{n} relic still drops it", "{n} relics still drop it"):
        ("aún la suelta {n} reliquia",
         "aún la sueltan {n} reliquias"),
    ("Open next — {n} relic(s) can drop something you need",
     "Open next — {n} relic(s) can drop something you need"):
        ("Para abrir después: {n} reliquia puede soltar algo que necesitas",
         "Para abrir después: {n} reliquias pueden soltar algo que necesitas"),
    ("Open next — {shown} of {n} relic(s) can drop something you need",
     "Open next — {shown} of {n} relic(s) can drop something you need"):
        ("Para abrir después: {shown} de {n} reliquia puede soltar algo que necesitas",
         "Para abrir después: {shown} de {n} reliquias pueden soltar algo que necesitas"),
    ("Open now — {n} fissure(s)", "Open now — {n} fissure(s)"):
        ("Abiertas ahora: {n} fisura",
         "Abiertas ahora: {n} fisuras"),
    ("Ready to build — {n} complete set(s)", "Ready to build — {n} complete set(s)"):
        ("Listos para construir: {n} conjunto completo",
         "Listos para construir: {n} conjuntos completos"),
    ("1 picture, {size} MB", "{n} pictures, {size} MB"):
        ("1 imagen, {size} MB",
         "{n} imágenes, {size} MB"),
    ("{n} recording", "{n} recordings"):
        ("{n} grabación",
         "{n} grabaciones"),
    ("{n} screenshot", "{n} screenshots"):
        ("{n} captura de pantalla",
         "{n} capturas de pantalla"),
    ("{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of.", "{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of."):
        ("{n} pieza fue a la fundición: esta captura muestra objetos terminados que la anterior no, y construir consume la receta. Desmarca las que tuvieras de sobra.",
         "{n} piezas fueron a la fundición: esta captura muestra objetos terminados que la anterior no, y construir consume la receta. Desmarca las que tuvieras de sobra."),
    ("{n} tiles", "{n} tiles"):
        ("{n} casilla",
         "{n} casillas"),
    ("{n} row(s) put back as they were.", "{n} row(s) put back as they were."):
        ("{n} fila restaurada como estaba.",
         "{n} filas restauradas como estaban."),
    ("\"{reading}\"  —  {n} tile(s)", "\"{reading}\"  —  {n} tile(s)"):
        ("“{reading}”  —  {n} casilla",
         "“{reading}”  —  {n} casillas"),
    ("{n} tiles claim to be this relic and they cannot all be right — the pictures say which", "{n} tiles claim to be this relic and they cannot all be right — the pictures say which"):
        ("{n} casilla dice ser esta reliquia y no pueden acertar todas: las imágenes dicen cuál",
         "{n} casillas dicen ser esta reliquia y no pueden acertar todas: las imágenes dicen cuál"),
    ("{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake.", "{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake."):
        ("{n} de estos tipos queda libre porque su conjunto ya está dominado, marcado abajo. El quiosco no devuelve nada, así que vale la pena mirarlo de nuevo si aún pudieras construir uno por gusto.",
         "{n} de estos tipos quedan libres porque su conjunto ya está dominado, marcados abajo. El quiosco no devuelve nada, así que vale la pena mirarlos de nuevo si aún pudieras construir uno por gusto."),
    ("Mastered sets — {total} ducats from {n} set(s)", "Mastered sets — {total} ducats from {n} set(s)"):
        ("Conjuntos dominados: {total} ducados de {n} conjunto",
         "Conjuntos dominados: {total} ducados de {n} conjuntos"),
    ("Week of {first} – {last}, published {published} · {n} week collected", "Week of {first} – {last}, published {published} · {n} weeks collected"):
        ("Semana del {first} – {last}, publicado {published} · {n} semana recopilada",
         "Semana del {first} – {last}, publicado {published} · {n} semanas recopiladas"),
    ("{n} more set(s) miss more than {limit} parts; 0 lists them all.", "{n} more set(s) miss more than {limit} parts; 0 lists them all."):
        ("A {n} conjunto más le faltan más de {limit} piezas; 0 los muestra todos.",
         "A {n} conjuntos más les faltan más de {limit} piezas; 0 los muestra todos."),
    ("Saved {n} row(s) to {path}.", "Saved {n} row(s) to {path}."):
        ("Se guardó {n} fila en {path}.",
         "Se guardaron {n} filas en {path}."),
    ("{n} price(s) here are older than {age}.", "{n} price(s) here are older than {age}."):
        ("{n} precio aquí tiene más de {age}.",
         "{n} precios aquí tienen más de {age}."),
    ("{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again.", "{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again."):
        ("{n} precio aquí lo guardó una versión anterior del programa; una consulta lo vuelve a pedir.",
         "{n} precios aquí los guardó una versión anterior del programa; una consulta los vuelve a pedir."),
    ("First fetches warframe.market's item list once: {n} part(s) are not in the stored one.", "First fetches warframe.market's item list once: {n} part(s) are not in the stored one."):
        ("Primero descarga 1 vez la lista de objetos de warframe.market: {n} pieza no está en la guardada.",
         "Primero descarga 1 vez la lista de objetos de warframe.market: {n} piezas no están en la guardada."),
    ("{count} of {n} parts have no price yet; Look up platinum prices asks for them.", "{count} of {n} parts have no price yet; Look up platinum prices asks for them."):
        ("{count} de {n} pieza aún no tiene precio; “Consultar precios en Platinum” lo pide.",
         "{count} de {n} piezas aún no tienen precio; “Consultar precios en Platinum” los pide."),
    ("{count} of {n} parts are not traded on warframe.market.", "{count} of {n} parts are not traded on warframe.market."):
        ("{count} de {n} pieza no se intercambia en warframe.market.",
         "{count} de {n} piezas no se intercambian en warframe.market."),
    ("{count} of {n} parts had no seller on warframe.market at the last lookup.", "{count} of {n} parts had no seller on warframe.market at the last lookup."):
        ("{count} de {n} pieza no tenía vendedor en warframe.market en la última consulta.",
         "{count} de {n} piezas no tenían vendedor en warframe.market en la última consulta."),
    ("{count} hour", "{count} hours"):
        ("{count} hora",
         "{count} horas"),
    ("dative", "{count} hour", "{count} hours"):
        ("{count} hora",
         "{count} horas"),
    # -- words for a first-time user, window sizes -----------------------------
    ('{n} row(s) left alone: changed since this import.', '{n} row(s) left alone: changed since this import.'):
        ('{n} fila sin cambiar: se modificó después de esta importación.',
         '{n} filas sin cambiar: se modificaron después de esta importación.'),
    ('{n} row(s) already stood as before this import.', '{n} row(s) already stood as before this import.'):
        ('{n} fila ya estaba como antes de esta importación.',
         '{n} filas ya estaban como antes de esta importación.'),
    ('{n} mastery mark(s) kept: another import recorded them too.', '{n} mastery mark(s) kept: another import recorded them too.'):
        ('{n} marca de maestría conservada: otra importación también la registró.',
         '{n} marcas de maestría conservadas: otra importación también las registró.'),
    ('inventory import {n} day old', 'inventory import {n} days old'):
        ('inventario importado hace {n} día',
         'inventario importado hace {n} días'),
    ('mastery import {n} day old', 'mastery import {n} days old'):
        ('maestría importada hace {n} día',
         'maestría importada hace {n} días'),
    ('vault status {n} day old', 'vault status {n} days old'):
        ('estado de bóveda de hace {n} día',
         'estado de bóveda de hace {n} días'),
    ('{n} copy stays for its recipe.', '{n} copies stay for its recipe.'):
        ('{n} unidad se queda para su receta.',
         '{n} unidades se quedan para su receta.'),
    ('Mark {n} spare {name} as gone?', 'Mark all {n} spare {name} as gone?'):
        ('¿Marcar que {n} unidad sobrante de {name} ya no está?',
         '¿Marcar que las {n} unidades sobrantes de {name} ya no están?'),
    ('{n} reading was never opened and will be skipped rather than guessed at.', '{n} readings were never opened and will be skipped rather than guessed at.'):
        ('{n} lectura no se abrió nunca y se omitirá en lugar de adivinarla.',
         '{n} lecturas no se abrieron nunca y se omitirán en lugar de adivinarlas.'),
    ('It is your only spare copy. What its set still needs stays on the shelf.', '1 of your {n} spare copies goes. What its set still needs stays on the shelf.'):
        ('Es tu única unidad sobrante. Lo que aún necesita su conjunto se queda reservado.',
         'Sale 1 de tus {n} unidades sobrantes. Lo que aún necesita su conjunto se queda reservado.'),
    ('{n} row(s) will be put back as they were.', '{n} row(s) will be put back as they were.'):
        ('{n} fila se restaurará como estaba.',
         '{n} filas se restaurarán como estaban.'),
    ('{n} row(s) will be left alone: changed since this import.', '{n} row(s) will be left alone: changed since this import.'):
        ('{n} fila se dejará como está: cambió después de esta importación.',
         '{n} filas se dejarán como están: cambiaron después de esta importación.'),
    ('{n} row(s) already stand as before this import.', '{n} row(s) already stand as before this import.'):
        ('{n} fila ya está como antes de esta importación.',
         '{n} filas ya están como antes de esta importación.'),
    ('{n} mastery mark(s) will be kept: another import recorded them too.', '{n} mastery mark(s) will be kept: another import recorded them too.'):
        ('{n} marca de maestría se conservará: otra importación también la registró.',
         '{n} marcas de maestría se conservarán: otra importación también las registró.'),
    ('{n} copy', '{n} copies'):
        ('{n} copia',
         '{n} copias'),
    ('{price}p (only {n} offer)', '{price}p (only {n} offers)'):
        ('{price}p (solo {n} oferta)',
         '{price}p (solo {n} ofertas)'),
    ('only {n} offer', 'only {n} offers'):
        ('solo {n} oferta',
         'solo {n} ofertas'),
    ('Old prices: {n} row here was checked more than {age} ago, the oldest on {date}. Do not take it for today’s price.', 'Old prices: {n} rows here were checked more than {age} ago, the oldest on {date}. Do not take them for today’s prices.'):
        ('Precios antiguos: {n} fila de aquí se consultó hace más de {age}, la más antigua el {date}. No la tomes como el precio de hoy.',
         'Precios antiguos: {n} filas de aquí se consultaron hace más de {age}, la más antigua el {date}. No las tomes como los precios de hoy.'),
    ('{n} row here shows a price that came with the program, checked {dates}.', '{n} rows here show a price that came with the program, checked {dates}.'):
        ('{n} fila de aquí muestra un precio que venía con el programa, consultado {dates}.',
         '{n} filas de aquí muestran un precio que venía con el programa, consultado {dates}.'),
    ('{n} copy under {price}p is listed as well.', '{n} copies under {price}p are listed as well.'):
        ('{n} copia por debajo de {price}p también está en la lista.',
         '{n} copias por debajo de {price}p también están en la lista.'),
    ('{n} more copy under {price}p', '{n} more copies under {price}p'):
        ('{n} copia más por debajo de {price}p',
         '{n} copias más por debajo de {price}p'),
    ('{n} full stack {price}p', '{n} full stacks {price}p each'):
        ('{n} pila completa {price}p',
         '{n} pilas completas a {price}p'),
}
