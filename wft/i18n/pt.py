"""The Portuguese texts of the interface (`wft.i18n`): the English text is the key.

Brazilian Portuguese. The words for the game's things are the Portuguese game's
own (Relíquia, Diagrama, Fenda do Void, Maestria, Forja, Platina, esquadrão);
Prime, Forma, Riven and Void stay. The reader is addressed with "você". Names of
items, relics and missions never stand here. The names of the game's inventory
tabs are not in its text tables and stay English. A key with a second meaning is
`(context, english)`; a plural is `(one, other)`.
"""

TEXTS: dict = {
    # -- the window ---------------------------------------------------------
    "Playing": "Jogando",
    "Rewards": "Recompensas",
    "Fissures": "Fendas",
    "Plan": "Plano",
    "Overlays": "Overlays",
    "Collection": "Coleção",
    "Ducats": "Ducats",
    "Rivens": "Rivens",
    "Import": "Importar",
    "Trading": "Trocas",
    "I want": "Eu quero",
    "I offer": "Eu ofereço",
    "Setup": "Configuração",
    "Settings": "Opções",
    "{page} — under construction": "{page} — em construção",
    "relic & inventory helper": "ajudante de relíquias e inventário",
    '<b>Version {new} is available</b> (you have {current}). <a href="{page}">Release page</a> - how to install it: <b>{chapter}</b> in the guide ({guide}).':
        '<b>A versão {new} está disponível</b> (você tem a {current}). <a href="{page}">Página da versão</a> - como instalar: <b>{chapter}</b> no guia ({guide}).',
    "This is the portable download: take the file with <b>portable</b> in its name.":
        "Este é o download portátil: pegue o arquivo com <b>portable</b> no nome.",
    "{count} part(s)": "Peças: {count}",
    "{count} built": "Construídos: {count}",
    "{count} relic(s)": "Relíquias: {count}",
    "{mastered} of {total} mastered": "{mastered} de {total} dominados",
    "inventory import from today": "inventário importado hoje",
    "inventory never imported": "inventário nunca importado",
    "mastery import from today": "maestria importada hoje",
    "mastery import not recorded yet": "maestria ainda não importada",
    "vault status from today": "status do Cofre de hoje",
    "vault status never fetched": "status do Cofre nunca buscado",

    # -- the reward screen --------------------------------------------------
    "TAKE {position} — {name}": "PEGUE {position} — {name}",
    "NOTHING WORTH TAKING": "NADA VALE A PENA",
    "TAKE THIS": "PEGUE ESTE",
    "initial selection": "primeira sugestão",
    "new pick: platinum price": "nova escolha: preço em Platina",
    "Could not read the reward screen": "Não foi possível ler a tela de recompensas",
    "Open Warframe Tracker to see what happened.":
        "Abra o Warframe Tracker para ver o que aconteceu.",
    "I took this   ({position})": "Peguei este   ({position})",
    "already mastered": "já dominado",
    "not mastered yet": "ainda não dominado",
    "{ducats} ducats": "{ducats} Ducats",
    "{owned}/{total} pieces": "{owned}/{total} peças",
    "needs {part}": "falta: {part}",
    "needs {count} other pieces": "faltam outras {count} peças",
    "your relics give ~{chance:.0%}": "suas relíquias dão ~{chance:.0%}",
    "FORMA": "FORMA",
    "NOT RECOGNISED": "NÃO RECONHECIDO",
    "MISSING": "FALTA",
    "COMPLETES SET": "COMPLETA O CONJUNTO",
    "{owned}/{total} parts": "{owned}/{total} peças",
    "NO OTHER SOURCE": "SEM OUTRA FONTE",
    "SCARCE": "ESCASSO",
    "BUILT": "CONSTRUÍDO",
    "OWNED": "EM POSSE",
    "OWNED ×{count}": "EM POSSE ×{count}",
    "platinum: {price}": "Platina: {price}",
    "{line}  ·  often sold": "{line}  ·  vende muito",
    "{line}  ·  rarely sold": "{line}  ·  vende pouco",
    "waiting": "aguardando",
    "no seller": "sem vendedor",
    "not tradable": "não negociável",
    "market unreachable": "mercado inacessível",
    "lookups paused": "consultas pausadas",
    "just now": "agora mesmo",
    "{minutes} min ago": "há {minutes} min",
    "{hours} h ago": "há {hours} h",

    # -- the reasons of a recommendation -----------------------------------
    "Forma": "Forma",
    "not recognised": "não reconhecido",
    "missing": "falta",
    "owned {count}/{wanted}": "em posse {count}/{wanted}",
    "{item} wants {count}": "{item} precisa de {count}",
    "needed for {item}": "necessário para {item}",
    "completes the set ({total} parts)": "completa o conjunto ({total} peças)",
    "no relic drops it and you hold none":
        "nenhuma relíquia o solta e você não tem nenhum",
    "scarce — your relics give ~{chance:.0%}":
        "escasso — suas relíquias dão ~{chance:.0%}",
    "scarce — {count} relic still drops it":
        "escasso — só {count} relíquia ainda o solta",
    "vault status unknown": "status do Cofre desconhecido",
    "owned": "em posse",
    "owned x{count}": "em posse x{count}",
    "{item} already built": "{item} já construído",
    "{reason}, {ducats} ducats": "{reason}, {ducats} Ducats",
    "nothing recognised": "nada reconhecido",
    "nothing worth taking": "nada vale a pena",
    "{name} — {reason}": "{name} — {reason}",
    "{headline}   (or {name} for {ducats} ducats)":
        "{headline}   (ou {name} por {ducats} Ducats)",

    # -- why a part is on offer (Ducats) -------------------------------------
    "spare copy": "sobrando",
    "set built": "conjunto construído",
    "whole set": "conjunto inteiro",
    "mastered": "dominado",

    # -- the Setup page ------------------------------------------------------
    "What the tool needs before it can read a reward screen. The first three steps are required; the others only help.":
        "O que o programa precisa antes de poder ler uma tela de recompensas. Os 3 primeiros passos são obrigatórios; os outros só ajudam.",
    "Open the guide": "Abrir o guia",
    "{pdf} is only in the release archive; this opens its source, {source}.":
        "{pdf} só está no arquivo da versão; isto abre a fonte dele, {source}.",
    "There is no guide in this folder. {pdf} comes with the release archive.":
        "Não há guia nesta pasta. {pdf} vem com o arquivo da versão.",
    "GUIDE.pdf": "GUIDE.pdf",
    "docs/GUIDE.md": "docs/GUIDE.md",
    "How to update": "How to update",
    "The desktop did not open {name}. Open the file yourself: {path}":
        "A área de trabalho não abriu {name}. Abra o arquivo você mesmo: {path}",
    "Game data": "Dados do jogo",
    "Keyboard access": "Acesso ao teclado",
    "Hotkey": "Tecla de atalho",
    "Game log (EE.log)": "Log do jogo (EE.log)",
    "Game window": "Janela do jogo",
    "First reward screen": "Primeira tela de recompensas",
    "Your inventory": "Seu inventário",
    "Program parts": "Partes do programa",
    "Done": "Feito",
    "To do": "A fazer",
    "Note": "Aviso",
    "Check": "Verificar",
    "Done.": "Feito.",
    "Failed: {message}": "Falhou: {message}",
    "{done} of {total} required steps done. Next: {step}.":
        "{done} de {total} passos obrigatórios feitos. Próximo: {step}.",
    "All required steps are done. Start a relic mission in Warframe and press {key} on the reward screen; the result appears on the Rewards page.":
        "Todos os passos obrigatórios foram feitos. Comece uma missão de relíquia no Warframe e aperte {key} na tela de recompensas; o resultado aparece na página Recompensas.",
    "today": "hoje",
    "Game data is loaded (last updated {stamp}, {age}).":
        "Os dados do jogo estão carregados (última atualização {stamp}, {age}).",
    "That is older than {days} days; the button fetches what is new.":
        "Isso tem mais de {days} dias; o botão busca o que há de novo.",
    "Download game data": "Baixar dados do jogo",
    "Update game data": "Atualizar dados do jogo",
    "The tool needs the names of Warframe's items and relics to recognise what the reward screen shows. The button downloads them from Digital Extremes, the game's maker. It needs an internet connection.":
        "O programa precisa dos nomes dos itens e relíquias do Warframe para reconhecer o que a tela de recompensas mostra. O botão os baixa da Digital Extremes, criadora do jogo. É preciso ter conexão com a internet.",
    "The last attempt failed: {error}. Check the connection and press the button again.":
        "A última tentativa falhou: {error}. Verifique a conexão e clique no botão de novo.",
    "The bundled parts load, and the system has what they borrow from it.":
        "As partes incluídas carregam, e o sistema tem o que elas usam dele.",
    "The tool can read the keyboard, so it hears your hotkey while Warframe is in front.":
        "O programa consegue ler o teclado, então ouve sua tecla de atalho com o Warframe em primeiro plano.",
    'You are in the "input" group, but this login session started before that. Log out of the desktop and log in again, once. Nothing else is needed.':
        "Você está no grupo “input”, mas esta sessão começou antes disso. Encerre a sessão da área de trabalho e entre de novo, uma vez. Nada mais é necessário.",
    'Linux only lets a program read raw key presses if your user is in the "input" group. The tool needs that to hear the hotkey while Warframe has the focus. That is a wide permission: every program you run can then read all keystrokes. Run this command once in a terminal, then log out of the desktop and log in again:':
        "O Linux só deixa um programa ler teclas diretamente se o seu usuário estiver no grupo “input”. O programa precisa disso para ouvir a tecla de atalho enquanto o Warframe está em foco. É uma permissão ampla: qualquer programa que você executar poderá ler todas as teclas. Execute este comando uma vez num terminal, depois encerre a sessão da área de trabalho e entre de novo:",
    "The bundled Python package evdev does not load, so the tool cannot read keys. Unpack the archive again and run ./install.sh from it.":
        "O pacote Python evdev incluído não carrega, então o programa não consegue ler teclas. Extraia o arquivo de novo e execute ./install.sh a partir dele.",
    "The Python package python-evdev is not installed, so the tool cannot read keys. ./install.sh installs it; so does the package manager (package name: python-evdev).":
        "O pacote Python python-evdev não está instalado, então o programa não consegue ler teclas. ./install.sh o instala; o gerenciador de pacotes também (nome do pacote: python-evdev).",
    "Copy": "Copiar",
    "The hotkey is {key}. Press it on the reward screen while Warframe is in front. You can choose another key at any time.":
        "A tecla de atalho é {key}. Aperte-a na tela de recompensas com o Warframe em primeiro plano. Você pode escolher outra tecla quando quiser.",
    "Choose the key you will press on Warframe's reward screen, for example F8 or Pause. Pick one the game does not use. Press the button, then the key.":
        "Escolha a tecla que vai apertar na tela de recompensas do Warframe, por exemplo F8 ou Pause. Use uma que o jogo não use. Clique no botão e depois aperte a tecla.",
    '"{key}" is not a key name the tool knows. Press the button and then the key, instead of typing it.':
        "“{key}” não é um nome de tecla que o programa conheça. Clique no botão e depois aperte a tecla, em vez de digitar o nome.",
    "{key} is set, but it cannot be checked without python-evdev (see Keyboard access).":
        "{key} está definida, mas não dá para verificar sem o python-evdev (veja Acesso ao teclado).",
    "Found, last written {when}. With it the tool knows which relics your squad opened.":
        "Encontrado, gravado pela última vez {when}. Com ele o programa sabe quais relíquias seu esquadrão abriu.",
    "The game log is not where the settings say, but the tool found it in your Steam libraries. Use it, and the tool knows which relics your squad opened.":
        "O log do jogo não está onde as opções indicam, mas o programa o encontrou nas suas bibliotecas da Steam. Use-o, e o programa saberá quais relíquias seu esquadrão abriu.",
    "Found elsewhere": "Achado em outro lugar",
    "The tool did not find the game log at the path in the settings (below). Warframe writes it when it runs, so start the game once. If the game is not installed through Steam, or sits in an unusual place, choose the file yourself. Without it the tool still works, but it is less sure about the names.":
        "O programa não encontrou o log do jogo no caminho das opções (abaixo). O Warframe o grava enquanto roda, então abra o jogo uma vez. Se o jogo não foi instalado pela Steam, ou está num lugar incomum, escolha o arquivo você mesmo. Sem ele o programa ainda funciona, mas tem menos certeza dos nomes.",
    "Not found": "Não encontrado",
    "Use this file": "Usar este arquivo",
    "Could not save: {error}": "Não foi possível salvar: {error}",
    "Choose Warframe's EE.log": "Escolha o EE.log do Warframe",
    "Log files (*.log);;All files (*)": "Arquivos de log (*.log);;Todos os arquivos (*)",
    "Warframe is running and the tool finds its window ({width}x{height}).":
        "O Warframe está rodando e o programa encontra a janela dele ({width}x{height}).",
    "Start Warframe to check that the tool finds its window. This is only a check, nothing is needed here.":
        "Abra o Warframe para verificar se o programa encontra a janela dele. É só uma verificação, não é preciso fazer nada aqui.",
    "Not running": "Não está aberto",
    "No display": "Sem display",
    "The game window could not be looked for: {detail}":
        "Não foi possível procurar a janela do jogo: {detail}",
    "press {key}": "aperte {key}",
    "press your hotkey": "aperte sua tecla de atalho",
    "Do a relic run and {press} on the reward screen. The tool reads it and shows here how many names it recognised. Nothing needs setting up for this: calibrate only if the names come out wrong, the default regions fit a 16:9 window.":
        "Faça uma missão de relíquia e {press} na tela de recompensas. O programa a lê e mostra aqui quantos nomes reconheceu. Não é preciso configurar nada para isso: calibre só se os nomes saírem errados; as áreas padrão servem para uma janela 16:9.",
    "Waiting": "Aguardando",
    "{recognised} of {total} names recognised ({age}). There is nothing to calibrate unless names you can read on the reward screen come out wrong.":
        "{recognised} de {total} nomes reconhecidos ({age}). Não há o que calibrar, a menos que nomes que você consegue ler na tela de recompensas saiam errados.",
    "The last reward screen could not be read":
        "A última tela de recompensas não pôde ser lida",
    "0 of {total} names recognised on the last reward screen":
        "0 de {total} nomes reconhecidos na última tela de recompensas",
    "{what} ({age}). If it was a reward screen and you can read the names on it, the tool is probably looking in the wrong place; calibrating on this very screen takes one dragged box. If it was not a reward screen, press the hotkey on one instead.":
        "{what} ({age}). Se era uma tela de recompensas e você consegue ler os nomes nela, o programa provavelmente está olhando no lugar errado; para calibrar nesta mesma tela, basta arrastar 1 retângulo. Se não era uma tela de recompensas, aperte a tecla de atalho em uma.",
    "Calibrate with this screen": "Calibrar com esta tela",
    "Import your inventory. Without it the tool does not know what you already have, so it cannot say which reward you still need. The Import page reads a recording or screenshots of your inventory: Choose recording... or Choose folder...":
        "Importe seu inventário. Sem isso o programa não sabe o que você já tem e não pode dizer de qual recompensa você ainda precisa. A página Importar lê uma gravação ou capturas de tela do seu inventário: “Escolher gravação...” ou “Escolher pasta...”",
    "Not yet": "Ainda não",
    "Import your inventory": "Importe seu inventário",
    "{detail}. A new import replaces these numbers.":
        "{detail}. Uma nova importação substitui esses números.",
    "Import again": "Importar de novo",

    # -- what readiness and its helpers find (Setup, `wf doctor` in English) --
    "not found ({hint})": "não encontrado ({hint})",
    "could not run tesseract --list-langs": "não foi possível executar tesseract --list-langs",
    "language data present": "dados de idioma presentes",
    "missing ({hint})": "falta ({hint})",
    "not found ({hint}): no desktop notification":
        "não encontrado ({hint}): sem notificação na área de trabalho",
    "not found: the game window cannot be captured":
        "não encontrado: não é possível capturar a janela do jogo",
    "does not load: {error}": "não carrega: {error}",
    "the window may not open on a Wayland desktop":
        "a janela pode não abrir numa área de trabalho Wayland",
    "the overlays will not work": "os overlays não vão funcionar",
    "{file} is not there: {effect}": "{file} não está lá: {effect}",
    "its system libraries cannot be checked (no ldd)":
        "não é possível verificar as bibliotecas do sistema (sem ldd)",
    "system libraries missing: {libraries} - {effect}":
        "faltam bibliotecas do sistema: {libraries} - {effect}",
    "system libraries present": "bibliotecas do sistema presentes",
    "all parts present": "todas as partes presentes",
    "{name}: {text}": "{name}: {text}",
    "part of this download: unpack the archive again":
        "parte deste download: extraia o arquivo de novo",
    "package {package}": "pacote {package}",
    "'{package}' of your system, not part of this download":
        "'{package}' do seu sistema, não faz parte deste download",
    "download the game data": "baixe os dados do jogo",
    "not built yet - Setup -> Download game data":
        "ainda não montado - Configuração -> Baixar dados do jogo",
    "built, but no update time recorded": "montado, mas sem horário de atualização registrado",
    "{detail}, older than the {days}-day reminder":
        "{detail}, mais antigo que o lembrete de {days} dias",
    "python-evdev missing": "falta o python-evdev",
    "install python-evdev": "instale o python-evdev",
    "{count} readable input device(s)": "{count} dispositivo(s) de entrada legível(is)",
    "member of 'input', but not active yet - log out and back in":
        "membro de 'input', mas ainda não ativo - encerre a sessão e entre de novo",
    "log out and back in so keyboard access starts":
        "encerre a sessão e entre de novo para o acesso ao teclado valer",
    "not a member of 'input'; the hotkey cannot read input devices":
        "não é membro de 'input'; a tecla de atalho não consegue ler dispositivos de entrada",
    "give yourself keyboard access": "dê a si mesmo acesso ao teclado",
    "no readable key device": "nenhum teclado legível",
    "no keyboard device could be read": "nenhum teclado pôde ser lido",
    "none configured": "nenhuma definida",
    "choose a hotkey": "escolha uma tecla de atalho",
    "{key} (not validated, python-evdev missing)":
        "{key} (não validada, falta o python-evdev)",
    "choose the hotkey again": "escolha a tecla de atalho de novo",
    "not found at {path}": "não encontrado em {path}",
    "no DISPLAY, cannot look": "sem DISPLAY, não dá para procurar",
    "not found - game not running?": "não encontrado - o jogo não está aberto?",
    "nothing imported yet": "nada importado ainda",
    "import your inventory": "importe seu inventário",
    "date unknown": "data desconhecida",
    'KDE holds notifications back while a fullscreen window has focus, so the recommendation does not appear while the game is in front. To change that: System Settings > Notifications, Do Not Disturb mode, Enable automatically: untick "While a fullscreen application is focused".':
        "O KDE segura as notificações enquanto uma janela em tela cheia está em foco, então a recomendação não aparece com o jogo na frente. Para mudar isso: Configurações do sistema > Notificações, modo Não perturbe, ativar automaticamente: desmarque a opção de aplicativos em tela cheia.",
    "English": "Inglês",
    "German": "Alemão",
    "French": "Francês",
    "Spanish": "Espanhol",
    "Italian": "Italiano",
    "Portuguese": "Português",
    "Polish": "Polonês",
    "Turkish": "Turco",
    "The {language} names of the game are not downloaded yet; update the game data":
        "Os nomes do jogo em {language} ainda não foram baixados; atualize os dados do jogo",
    "Tesseract's {language} data is missing ({hint})":
        "Faltam os dados do Tesseract para {language} ({hint})",

    # -- shared building blocks ----------------------------------------------
    "All": "Todos",
    "click to show": "clique para mostrar",

    # -- the Rewards page ----------------------------------------------------
    "Open Setup": "Abrir Configuração",
    "Best on your shelf": "O melhor do seu estoque",
    "Closest to finishing": "Quase completos",
    'Which did you take?  ·  press "I took this" on its card':
        "Qual você pegou?  ·  clique em “Peguei este” no cartão",
    "or type what you took": "ou digite o que você pegou",
    "Which relic was yours?": "Qual era a sua relíquia?",
    "Which {relic} did you refine?": "Qual {relic} você refinou?",
    "Which {relic} was yours?": "Qual {relic} era a sua?",
    '<a href="folder">Picture kept: {name}</a>':
        '<a href="folder">Imagem guardada: {name}</a>',
    "Not ready  ·  {todo}": "Ainda não pronto  ·  {todo}",
    "Ready  ·  press {key} on the reward screen":
        "Pronto  ·  aperte {key} na tela de recompensas",
    "No relic recorded here can drop a piece you still need. Import your relics, or this page will only ever be useful after the run rather than before it.":
        "Nenhuma relíquia registrada aqui solta uma peça de que você ainda precisa. Importe suas relíquias, ou esta página só vai ser útil depois da missão, não antes.",
    "vaulted": "no cofre",
    "<span style='color:{good}'>{percent}</span> chance of a part you need · <span style='color:{dim}'>{wants}</span>":
        "<span style='color:{good}'>{percent}</span> de chance de uma peça que falta · <span style='color:{dim}'>{wants}</span>",
    "Nothing is close to finished. Import your inventory and this fills itself in.":
        "Nada está perto de ficar pronto. Importe seu inventário e isto se preenche sozinho.",
    "no {name} is recorded as held": "nenhum {name} está registrado como em posse",
    "none of the relics in play is recorded as held":
        "nenhuma das relíquias em jogo está registrada como em posse",
    "{feedback}  ·  no relic taken off the shelf — {reason}":
        "{feedback}  ·  nenhuma relíquia tirada do estoque — {reason}",
    "{feedback}  ·  run as {relic}": "{feedback}  ·  usada como {relic}",
    "{feedback}  ·  no click seen, taken as your own card": "{feedback}  ·  nenhum clique visto, considerado o seu próprio cartão",
    "RESCAN — {hotkey}": "RELER — {hotkey}",
    "RESCAN": "RELER",
    "The last one was never recorded — nothing was added for it. ({name} was the pick.)":
        "A última nunca foi registrada — nada foi somado por ela. ({name} era a escolha.)",
    "None of them read. If this keeps happening the capture is looking in the wrong place — Settings → Capture → Calibrate reward regions.":
        "Nenhum deles foi lido. Se isso continuar, a captura está olhando no lugar errado — Opções → Captura → Calibrar áreas de recompensa.",
    "{advice}  Saw: {seen}": "{advice}  Lido: {seen}",
    "Nothing on this screen was recognised. If you can read the names on it yourself, the regions are probably not where your screen has them: calibrating on this very screen takes one dragged box. If it was not a reward screen, ignore this.":
        "Nada nesta tela foi reconhecido. Se você consegue ler os nomes nela, as áreas provavelmente não estão onde a sua tela os mostra: para calibrar nesta mesma tela, basta arrastar 1 retângulo. Se não era uma tela de recompensas, ignore isto.",
    "This screen could not be read. If it was a reward screen, calibrating on this very screen takes one dragged box; if not, ignore this.":
        "Esta tela não pôde ser lida. Se era uma tela de recompensas, para calibrar nesta mesma tela basta arrastar 1 retângulo; se não, ignore isto.",
    "Not recognised — type the name instead.":
        "Não reconhecido — digite o nome.",
    "Recorded: {name} (+1)": "Registrado: {name} (+1)",
    "Recorded: {name}": "Registrado: {name}",
    "Clicking another card moves this rather than adding to it.":
        "Clicar em outro cartão muda a escolha em vez de somar.",
    "No part called {typed} — closest is {closest}":
        "Nenhuma peça chamada {typed} — a mais próxima é {closest}",
    "No part called {typed}": "Nenhuma peça chamada {typed}",

    # -- the capture and hotkey checks (Settings) ----------------------------
    "Relic": "Relíquia",
    "Relics in play": "Relíquias em jogo",
    "The Rewards page fills when the hotkey reads a reward screen. This shows what it is doing and lets you test it without waiting for a reward screen.":
        "A página Recompensas se preenche quando a tecla de atalho lê uma tela de recompensas. Aqui você vê o que está acontecendo e pode testar sem esperar por uma tela de recompensas.",
    "The panel could not be created — check the log printed at startup. Nothing on this page will work until that is fixed.":
        "Não foi possível criar o painel — veja o log exibido na inicialização. Nada nesta página vai funcionar até isso ser resolvido.",
    "(not configured)": "(não configurado)",
    "(not set)": "(não definido)",
    "checking…": "verificando…",
    "Trigger test capture": "Testar captura",
    "Log": "Log",
    "found, {width}x{height}": "encontrada, {width}x{height}",
    "the log names relics this database does not know — run an update":
        "o log cita relíquias que este banco de dados não conhece — faça uma atualização",
    "none in the log yet — matching falls back to every prime part, which still works but is less certain":
        "nenhuma no log ainda — a comparação usa todas as peças Prime, o que também funciona, mas com menos certeza",
    "log unreadable: {error}": "log ilegível: {error}",
    "{detail} — Setup tests that the key arrives. If it does nothing in the game, the button below bypasses it.":
        "{detail} — a Configuração testa se a tecla chega. Se ela não fizer nada no jogo, o botão abaixo a dispensa.",
    "{detail} — choose it on the Setup page":
        "{detail} — escolha na página Configuração",

    # -- one relic -----------------------------------------------------------
    "Common": "Comum",
    "Uncommon": "Incomum",
    "Rare": "Raro",
    "not tracked": "não acompanhado",
    "NEED  {held} of {need}": "FALTA  {held} de {need}",
    "built": "construído",
    "have {held} of {need}": "tem {held} de {need}",
    "have {held}": "tem {held}",
    "vaulted — no more of these will drop": "no cofre — não cai mais",
    "available — still drops": "disponível — ainda cai",
    "{count} held": "{count} em posse",
    "none held": "nenhuma em posse",
    "odds shown for {refinement}": "chances para {refinement}",
    "On the shelf: {spread}": "No estoque: {spread}",
    "Reward": "Recompensa",
    "Belongs to": "Pertence a",
    "Rarity": "Raridade",
    "Chance": "Chance",
    "You": "Você",
    "(unresolved)": "(não identificado)",

    # -- choosing the key ----------------------------------------------------
    "Test the key": "Testar a tecla",
    "Cancelled.": "Cancelado.",
    "Cancel": "Cancelar",
    "Stop testing": "Parar o teste",
    "Press the key you want to use, now. {key} cancels.":
        "Aperte agora a tecla que você quer usar. {key} cancela.",
    "Choose a key first.": "Primeiro escolha uma tecla.",
    "Press {key} now to check that it arrives.":
        "Aperte {key} agora para verificar se chega.",
    "Received {name}. This key arrives.": "{name} recebida. Esta tecla chega.",
    "That was {name}; the hotkey is {key}. Press {key}.":
        "Essa foi {name}; a tecla de atalho é {key}. Aperte {key}.",
    "Could not save the key: {error}": "Não foi possível salvar a tecla: {error}",
    "{name} is saved. Press it now to check that it arrives.":
        "{name} foi salva. Aperte-a agora para verificar se chega.",
    '{problem} Setup, "Keyboard access", says what to do.':
        "{problem} O que fazer está na Configuração, em “Acesso ao teclado”.",
    "No key was pressed. Try again.":
        "Nenhuma tecla foi apertada. Tente de novo.",
    'No key was pressed. Press "Test the key" to try again.':
        "Nenhuma tecla foi apertada. Clique em “Testar a tecla” para tentar de novo.",
    "python-evdev is not installed, so keys cannot be read":
        "o python-evdev não está instalado, então não dá para ler teclas",
    "cannot list input devices ({error})":
        "não é possível listar os dispositivos de entrada ({error})",
    "no readable input device — is this account in the 'input' group?":
        "nenhum dispositivo de entrada legível — esta conta está no grupo 'input'?",
    "Game window not found (class {name}).":
        "Janela do jogo não encontrada (classe {name}).",

    # -- the overlay ---------------------------------------------------------
    "The overlay could not open its socket: {error}":
        "O overlay não conseguiu abrir a conexão: {error}",
    "The overlay reported: {message}": "O overlay informou: {message}",
    "The overlay helper could not be started ({program}): {error}":
        "Não foi possível iniciar o auxiliar do overlay ({program}): {error}",
    "The overlay helper did not answer within {seconds} seconds.":
        "O auxiliar do overlay não respondeu em {seconds} segundos.",
    "The overlay helper stopped: {reason}": "O auxiliar do overlay parou: {reason}",
    "The overlay helper stopped (exit code {code}).":
        "O auxiliar do overlay parou (código de saída {code}).",
    "The overlay helper ended before it connected.":
        "O auxiliar do overlay encerrou antes de se conectar.",
    "The overlay helper did not confirm in time.":
        "O auxiliar do overlay não confirmou a tempo.",

    # -- calibrating ---------------------------------------------------------
    "Click the picture, then fit with the keyboard: arrow keys move by 1 pixel (with Ctrl by 10), Shift + arrows change the size, Alt + Left/Right change the gap between the cards, Tab switches between the red card and the green name band (Ctrl + Tab leaves the picture). The three small windows below the picture show the card's corner, the gap and the band's corner at 4x.":
        "Clique na imagem e ajuste com o teclado: as setas movem 1 pixel (com Ctrl, 10), Shift + setas mudam o tamanho, Alt + Esquerda/Direita mudam o espaço entre os cartões, Tab alterna entre o cartão vermelho e a faixa verde dos nomes (Ctrl + Tab sai da imagem). As 3 janelinhas abaixo da imagem mostram o canto do cartão, o espaço e o canto da faixa ampliados 4x.",
    "Calibrate the reward regions": "Calibrar as áreas de recompensa",
    "Use the measured values": "Usar os valores medidos",
    "Remove your own reward-row values from config.toml, so the values measured for the program apply again.":
        "Remove do config.toml os seus próprios valores da fileira de recompensas, para que os valores medidos para o programa voltem a valer.",
    "Adjusting:": "Ajustando:",
    "the red card": "o cartão vermelho",
    "the green name band": "a faixa verde dos nomes",
    "Gap between cards:": "Espaço entre cartões:",
    "Cards on this screen:": "Cartões nesta tela:",
    "Capture the game window": "Capturar a janela do jogo",
    "Load a screenshot...": "Carregar captura de tela...",
    "Start from the current regions": "Partir das áreas atuais",
    "Put the red card, the gap and the green band where the regions in effect now lie, to fit them from there.":
        "Coloca o cartão vermelho, o espaço e a faixa verde onde estão as áreas em vigor, para ajustar a partir daí.",
    "Read the names": "Ler os nomes",
    "Crop the name regions out of this picture and read them, so the regions can be checked here rather than mid-mission.":
        "Recorta as áreas dos nomes desta imagem e as lê, para verificar as áreas aqui e não no meio da missão.",
    "Mark again": "Marcar de novo",
    "Save": "Salvar",
    "Close": "Fechar",
    "No picture yet.": "Ainda sem imagem.",
    'A picture comes from a relic run: do one, press {key} on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "A imagem vem de uma missão de relíquia: faça uma, aperte {key} na tela de recompensas e volte aqui. Esta janela então oferece essa tela como “Usar a última tela de recompensas”.",
    'A picture comes from a relic run: do one, press your hotkey (see Setup) on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "A imagem vem de uma missão de relíquia: faça uma, aperte sua tecla de atalho (veja Configuração) na tela de recompensas e volte aqui. Esta janela então oferece essa tela como “Usar a última tela de recompensas”.",
    'Or, with Warframe open on a reward screen, "Capture the game window"; or "Load a screenshot..." of the game window alone.':
        "Ou, com o Warframe aberto numa tela de recompensas, “Capturar a janela do jogo”; ou “Carregar captura de tela...” só da janela do jogo.",
    "Calibrating is only needed when the names come out wrong. The default regions are measured for a 16:9 window.":
        "A calibração só é necessária quando os nomes saem errados. As áreas padrão foram medidas para uma janela 16:9.",
    "Use the last reward screen ({age})": "Usar a última tela de recompensas ({age})",
    "it could not be read at all": "ela não pôde ser lida de jeito nenhum",
    "{recognised} of {total} names were recognised":
        "{recognised} de {total} nomes foram reconhecidos",
    "The last reward screen the hotkey read ({age}; {how}). It is the whole game window, kept in memory only.":
        "A última tela de recompensas lida pela tecla de atalho ({age}; {how}). É a janela inteira do jogo, guardada só na memória.",
    "Game not found": "Jogo não encontrado",
    "No window of class {name} is open.\n\nOpen Warframe on a reward screen, or load a screenshot instead.":
        "Nenhuma janela da classe {name} está aberta.\n\nAbra o Warframe numa tela de recompensas, ou carregue uma captura de tela.",
    "Capture failed": "Falha na captura",
    "The game window, captured just now.": "A janela do jogo, capturada agora há pouco.",
    "A screenshot of a reward screen": "Uma captura de tela de recompensas",
    "Images (*.png *.jpg *.jpeg *.bmp);;All files (*)":
        "Imagens (*.png *.jpg *.jpeg *.bmp);;Todos os arquivos (*)",
    "Image too large": "Imagem grande demais",
    "Not an image": "Não é uma imagem",
    "Could not read {path}.": "Não foi possível ler {path}.",
    "Loaded from {path}.": "Carregada de {path}.",
    "The game window is {window} and this picture is {picture}.":
        "A janela do jogo tem {window} e esta imagem tem {picture}.",
    "This picture is {picture}, which is not the shape of a game window (the game is not running, so it cannot be compared with it).":
        "Esta imagem tem {picture}, que não é o formato de uma janela do jogo (o jogo não está aberto, então não dá para comparar).",
    "{problem} The regions are measured as fractions of the game window, so the picture must show the game and nothing else — not the whole desktop, not a second monitor, not a window frame. Take the screenshot of the game window alone, or use the last reward screen instead.":
        "{problem} As áreas são medidas como frações da janela do jogo, então a imagem precisa mostrar o jogo e mais nada — nem a área de trabalho inteira, nem um segundo monitor, nem a moldura da janela. Capture só a janela do jogo, ou use a última tela de recompensas.",
    "Mark the leftmost reward card": "Marque o cartão de recompensa mais à esquerda",
    "Drag a box around the whole first reward on the left - artwork and name, without the coloured bar below it. The name band (green) and the other cards (orange) appear at once; then fit them with the keys.":
        "Arraste um retângulo em volta de toda a primeira recompensa à esquerda - arte e nome, sem a barra colorida embaixo. A faixa dos nomes (verde) e os outros cartões (laranja) aparecem na hora; depois ajuste com as teclas.",
    "Fit it, then save": "Ajuste e salve",
    "{key}: yours {value}, measured {builtin}":
        "{key}: o seu é {value}, o medido é {builtin}",
    "The tool is using your own calibration from config.toml, not the measured values:\n{lines}":
        "O programa está usando a sua própria calibração do config.toml, não os valores medidos:\n{lines}",
    "Use the measured values?": "Usar os valores medidos?",
    "These lines are removed from [regions.reward] in\n{path}:\n\n{lines}":
        "Estas linhas serão removidas de [regions.reward] em\n{path}:\n\n{lines}",
    "A tile width of {value} of the window is unusual. Four tiles should span roughly half the screen.":
        "Uma largura de cartão de {value} da janela é incomum. 4 cartões devem ocupar mais ou menos metade da tela.",
    "The row would be centred at {value}, which is a long way off centre. Did the first box land on the leftmost tile?":
        "A fileira ficaria centralizada em {value}, muito longe do centro. O primeiro retângulo caiu no cartão mais à esquerda?",
    'The red frame is the first card, the orange ones the rest of the row, the green band is where the names are read (both lines of a wrapped name). Check the numbers below, then "Read the names" and save.':
        "A moldura vermelha é o primeiro cartão, as laranjas o resto da fileira, a faixa verde é onde os nomes são lidos (as duas linhas de um nome quebrado). Confira os números abaixo, depois “Ler os nomes” e salve.",
    "card x {x}, y {y}, {w} x {h} px  ·  gap {gap} px  ·  name band y {band_y}, {band_height} px high  (picture {width} x {height})":
        "cartão x {x}, y {y}, {w} x {h} px  ·  espaço {gap} px  ·  faixa dos nomes y {band_y}, {band_height} px de altura  (imagem {width} x {height})",
    "Reading...": "Lendo...",
    "Could not read: {error}": "Não foi possível ler: {error}",
    "(nothing)": "(nada)",
    "{problem}\n\nSave these regions anyway?":
        "{problem}\n\nSalvar estas áreas mesmo assim?",
    "Saved": "Salvo",
    "The reward regions are written to config.toml and are in effect now. Press the hotkey on a reward screen to check them.":
        "As áreas de recompensa foram gravadas no config.toml e já valem. Aperte a tecla de atalho numa tela de recompensas para conferir.",

    # -- the Fissures page ---------------------------------------------------
    "What is open right now, and which relic on your shelf is worth taking into it.":
        "O que está aberto agora e qual relíquia do seu estoque vale a pena levar.",
    "{hours} h {minutes}": "{hours} h {minutes}",
    "{minutes} min": "{minutes} min",
    "Every era": "Todas as eras",
    "All boards": "Todos os tipos",
    "Open now": "Abertas agora",
    "Open now — unavailable": "Abertas agora — indisponível",
    "Open now — nothing current": "Abertas agora — nada atual",
    "The fissure board could not be read: {error}\n\nIt will be asked again in a couple of minutes. Everything else on this page comes from your own database and is unaffected.":
        "Não foi possível ler a lista de fendas: {error}\n\nEla será pedida de novo em alguns minutos. Todo o resto desta página vem do seu próprio banco de dados e não é afetado.",
    "Reading the board…": "Lendo a lista…",
    "No fissure is open right now.": "Nenhuma fenda está aberta agora.",
    "Era": "Era",
    "Node": "Nodo",
    "Mission": "Missão",
    "Board": "Tipo",
    "Ends in": "Acaba em",
    "Normal": "Normal",
    "Steel Path": "Percurso de Aço",
    "Void Storms": "Tempestades do Void",
    "Takes a relic of any era": "Aceita uma relíquia de qualquer era",
    "Short run — ten reactant and out": "Missão curta — 10 reagentes e pronto",
    "Refresh the board": "Atualizar a lista",
    "The service caches for two minutes, so asking faster than that returns the same answer.":
        "O serviço guarda a resposta por 2 minutos; perguntar mais rápido devolve a mesma.",
    "Chance: how likely one opening gives you a part you still need. At Radiant: the same chance if the relic were refined to Radiant. Refining raises the chance of the rare part and lowers the common ones, so it helps only when what you need is the rare part.":
        "Chance: a probabilidade de uma abertura dar uma peça de que você ainda precisa. Na Radiante: a mesma chance se a relíquia fosse refinada para Radiante. Refinar aumenta a chance da peça rara e reduz a das comuns, então só ajuda quando o que falta é a peça rara.",
    "Held": "Em posse",
    "Refinement": "Refinamento",
    "At Radiant": "Na Radiante",
    "What you want from it": "O que você quer dela",
    "Vaulted — no more of these will drop": "No cofre — não cai mais",
    "How likely one opening gives a part you still need.":
        "A probabilidade de uma abertura dar uma peça de que você ainda precisa.",
    "The chance of a part you still need if this relic were refined to Radiant.":
        "A chance de uma peça de que você precisa se esta relíquia fosse refinada para Radiante.",
    "The rare part you want goes from {now} to {after}.":
        "A peça rara que você quer vai de {now} para {after}.",
    "+{count} more": "+{count} mais",
    "Click a relic to see everything it drops":
        "Clique numa relíquia para ver tudo o que ela solta",
    "no sources.fissures_url is configured": "nenhum sources.fissures_url está configurado",
    "{host} answered {code}": "{host} respondeu {code}",
    "{host} did not answer with JSON": "{host} não respondeu com JSON",
    "the fissure list came back empty": "a lista de fendas veio vazia",
    "warframestat.us is behind - its board still lists a fissure that ended {minutes} minutes ago, so the fissures opened since are missing from it":
        "o warframestat.us está atrasado - a lista ainda mostra uma fenda que acabou há {minutes} minutos, então faltam as fendas abertas desde então",
    "warframestat.us is serving an expired board — its newest fissure ended {minutes} minutes ago":
        "o warframestat.us está servindo uma lista vencida — a fenda mais nova acabou há {minutes} minutos",

    # -- the Plan page -------------------------------------------------------
    "Ranked by vault status, then how close a set is, then ducats.":
        "Ordenado pelo status do Cofre, depois pela proximidade do conjunto, depois pelos Ducats.",
    "Click an item to see what it needs and what drops it":
        "Clique num item para ver do que precisa e o que o solta",
    "Nothing to plan yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.":
        "Nada para planejar ainda: os dados do jogo não foram baixados. Abra a página Configuração (embaixo à esquerda) e clique em “Baixar dados do jogo”.",
    "Nothing to plan yet. Record your inventory on the Import page, or add items by hand under Collection → Add and correct.":
        "Nada para planejar ainda. Registre seu inventário na página Importar, ou adicione itens à mão em Coleção → Adicionar e corrigir.",
    "Mastered — {mastered} of {total} tracked items":
        "Dominados — {mastered} de {total} itens acompanhados",
    "Mastery is kept when an item is sold, so this counts what has been levelled rather than what is held. The farming sections below leave mastered sets out; the missing-pieces list keeps them, dimmed.":
        "A maestria permanece quando um item é vendido, então isto conta o que foi evoluído, não o que você tem. As seções de farm abaixo deixam os conjuntos dominados de fora; a lista de peças que faltam os mantém, esmaecidos.",
    "Pieces you still need — {count}": "Peças que faltam — {count}",
    "Pieces you still need — {shown} of {count}": "Peças que faltam — {shown} de {count}",
    'Every part missing from a set you have started. Sorted by how close the set is, so the top of the list is what finishes something. Sets whose mastery is already banked are dimmed and sort last at equal distance. Filters combine — two chips means both, so "Vaulted" plus "Finishes a set" is the short list worth acting on.':
        "Todas as peças que faltam de um conjunto que você começou. Ordenadas pela proximidade do conjunto, então o topo da lista é o que completa algo. Conjuntos com a maestria já garantida ficam esmaecidos e vão para o fim em caso de empate. Os filtros se combinam — 2 marcados significa os dois, então “No cofre” mais “Completa um conjunto” é a lista curta que vale a pena.",
    "Every set you have started is complete.": "Todos os conjuntos que você começou estão completos.",
    "Filter by item or part name": "Filtrar por nome do item ou da peça",
    "Finishes a set": "Completa um conjunto",
    "Mastery still open": "Maestria pendente",
    "Vaulted": "No cofre",
    "Mastery already banked": "Maestria já garantida",
    "Everything": "Tudo",
    "Part": "Peça",
    "Set": "Conjunto",
    "Need": "Falta",
    "Vault": "Cofre",
    "Relics held": "Relíquias em posse",
    "available": "disponível",
    "Category": "Categoria",
    "Pieces": "Peças",
    "Built it?": "Construiu?",
    "Built it": "Construí",
    "Take the pieces off the shelf and put a copy in the arsenal.":
        "Tira as peças do estoque e põe uma cópia no arsenal.",
    "Click a set to see its pieces, or a heading to reorder them":
        "Clique num conjunto para ver as peças, ou num título para reordenar",
    "No pieces of this set are recorded, so there is nothing for the foundry to take.":
        "Nenhuma peça deste conjunto está registrada, então a forja não tem o que usar.",
    "The foundry takes these:\n\n{listing}\n\n{name} goes into the arsenal. Mastery comes later — a fresh build is rank 0 and the profile import notices when it reaches 30.":
        "A forja usa estas:\n\n{listing}\n\n{name} vai para o arsenal. A maestria vem depois — recém-construído é nível 0, e a importação do perfil percebe quando chega a 30.",

    # -- kept pictures and the grid measurement ------------------------------
    "No pictures yet": "Ainda sem imagens",
    "{pictures}, {day}": "{pictures}, {day}",
    "{pictures}, {first} to {last}": "{pictures}, {first} a {last}",
    "{missing} of {columns} columns carried no readable text in the sampled row":
        "{missing} de {columns} colunas não tinham texto legível na linha amostrada",
    "column pitch varied by {spread:.0f}px across frames — the recording may be scaled inconsistently":
        "o espaçamento das colunas variou {spread:.0f}px entre os quadros — a gravação pode estar redimensionada de forma irregular",

    # -- settings, overlays, updates, profile and pictures ------------------
    "All files (*)": "Todos os arquivos (*)",
    "Dark": "Escuro",
    "Light": "Claro",
    "Reward overlay": "Overlay de recompensas",
    "After you press the hotkey on the reward screen, the recommendation is drawn over the game itself: a frame and TAKE THIS on the card to take, and a few lines under the player names of every card (platinum price, ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick shows on it. It goes away with the reward screen, after 15 seconds at the latest. While it is shown, the desktop notification is not sent. The Rewards page stays as it is. The preview in this card shows the overlay in the chosen colours.":
        "Depois que você aperta a tecla de atalho na tela de recompensas, a recomendação é desenhada sobre o próprio jogo: uma moldura e PEGUE ESTE no cartão a pegar, e algumas linhas abaixo dos nomes dos jogadores de cada cartão (preço em Platina, Ducats, maestria, o que falta) com fundo próprio. Clique no jogo no cartão que você pegar e um visto aparece nele. Ela some junto com a tela de recompensas, no máximo depois de 15 segundos. Enquanto está visível, a notificação na área de trabalho não é enviada. A página Recompensas continua como está. A prévia neste cartão mostra o overlay nas cores escolhidas.",
    "Show the recommendation over the game": "Mostrar a recomendação sobre o jogo",
    "Count the card I click as my pick": "Contar o cartão clicado como minha escolha",
    "Count your own card (the leftmost) when you click none":
        "Contar o seu próprio cartão (o da esquerda) se não clicar em nenhum",
    "If the reward screen closes and you clicked no card, you get the reward of your own relic, the leftmost card, and it is recorded (undo on the Rewards page). Switch this off if you choose with the keyboard or a controller: the tool sees no click then.":
        "Se a tela de recompensas fechar sem você ter clicado em um cartão, você recebe a recompensa da sua própria relíquia, o cartão da esquerda, e ela é registrada (desfazer na página Recompensas). Desative isto se você escolhe com o teclado ou um controle: nesse caso a ferramenta não vê nenhum clique.",
    "While the overlay is up, left clicks in the game are read to see which card you click. A tick shows on it, the last card you click counts, and it is recorded when the overlay goes away (undo on the Rewards page). Nothing is sent to the game and nothing is stored but the card.":
        "Enquanto o overlay está visível, cliques esquerdos no jogo são lidos para ver em qual cartão você clica. Um visto aparece nele, o último cartão clicado vale, e ele é registrado quando o overlay some (desfazer na página Recompensas). Nada é enviado ao jogo e nada além do cartão é guardado.",
    "Colours": "Cores",
    "Red frame, green text": "Moldura vermelha, texto verde",
    "Orange frame, blue text (colour-blind safe)":
        "Moldura laranja, texto azul (para daltônicos)",
    "Theme {name}": "Tema {name}",
    "Custom colours": "Cores próprias",
    "The colours of the overlay, as the preview shows them. With Custom colours every part has a field of its own. Applies the next time the overlay is drawn. The colour for the best value of a line is also used on the Rewards page.":
        "As cores do overlay, como a prévia mostra. Com Cores próprias, cada parte tem seu próprio campo. Vale a partir do próximo desenho do overlay. A cor do melhor valor de uma linha também é usada na página Recompensas.",
    "Frame of the card to take": "Moldura do cartão a pegar",
    "Best value of a line": "Melhor valor de uma linha",
    "Best value of a line (also on the Rewards page)":
        "Melhor valor de uma linha (também em Recompensas)",
    "Also the colour of the best values on the Rewards page.":
        "Também é a cor dos melhores valores na página Recompensas.",
    "Other lines": "Outras linhas",
    "Background of the lines": "Fundo das linhas",
    "Tick on your pick": "Visto na sua escolha",
    "Preview with made-up cards, on a bright picture (left) and a dark one (right).":
        "Prévia com cartões fictícios, sobre uma imagem clara (esquerda) e uma escura (direita).",
    "Example Prime Blueprint": "Exemplo Prime Diagrama",
    "Sample Prime Barrel": "Amostra Prime Cano",
    "Practice Prime Systems": "Treino Prime Sistemas",
    "Test Prime Receiver": "Teste Prime Receptor",
    "Pick the colour in a dialog": "Escolher a cor numa janela",
    "Show over the last reward screen": "Mostrar sobre a última tela de recompensas",
    "Draws the last reading over the game window for 5 seconds, without checking that the reward screen is still up":
        "Desenha a última leitura sobre a janela do jogo por 5 segundos, sem verificar se a tela de recompensas ainda está aberta",
    "Palette grid": "Grade da paleta",
    "Lays a grid with the letters A to E and the numbers 1 to 18 over the colour palette in the Arsenal, so you can name a cell (for example B7) instead of counting. Put the palette on screen, press Start, then align the grid once; it stays where you lock it.":
        "Coloca uma grade com as letras de A a E e os números de 1 a 18 sobre a paleta de cores no Arsenal, para você poder citar uma célula (por exemplo B7) em vez de contar. Abra a paleta na tela, clique em Iniciar e alinhe a grade uma vez; ela fica onde você a fixar.",
    "While aligning: drag the grid with the left mouse button. Drag the yellow square at the bottom right, or hold Shift while dragging, to change its size. The arrow keys move it by 1 pixel, with Shift they change the size; hold Ctrl for 10 pixels. Enter or a double click locks it where it is, Esc takes back what you changed.":
        "Ao alinhar: arraste a grade com o botão esquerdo do mouse. Arraste o quadrado amarelo embaixo à direita, ou segure Shift ao arrastar, para mudar o tamanho. As setas movem 1 pixel; com Shift, mudam o tamanho; segure Ctrl para 10 pixels. Enter ou clique duplo fixa onde está; Esc desfaz o que você mudou.",
    "Start": "Iniciar",
    "Stop": "Parar",
    "Unlock": "Liberar",
    "Align the grid again": "Alinhar a grade de novo",
    "Lock": "Fixar",
    "Keep the grid where it is; clicks go through again":
        "Mantém a grade onde está; os cliques voltam a passar",
    "Reset position": "Redefinir posição",
    "Forget the stored position and align the grid anew":
        "Esquece a posição guardada e alinha a grade de novo",
    "Cell names": "Nomes das células",
    "Write each cell's name into the cell": "Escreve o nome de cada célula dentro dela",
    "Font size": "Tamanho da fonte",
    " pt": " pt",
    "Line opacity": "Opacidade das linhas",
    "Could not save": "Não foi possível salvar",
    "Use a colour like {example}.": "Use uma cor como {example}.",
    "Hard to read on a light picture.": "Difícil de ler numa imagem clara.",
    "Hard to read on the background of the lines.":
        "Difícil de ler no fundo das linhas.",
    "Close to the colour of the other lines: the best value will not stand out.":
        "Parecida com a cor das outras linhas: o melhor valor não vai se destacar.",
    "Hard to read on the cards of the Rewards page.":
        "Difícil de ler nos cartões da página Recompensas.",
    "Best values in this colour are hard to read on the cards of the Rewards page.":
        "Melhores valores nesta cor são difíceis de ler nos cartões da página Recompensas.",
    "The reward screen is gone.": "A tela de recompensas sumiu.",
    "Time is up.": "O tempo acabou.",
    "Hidden.": "Oculto.",
    "Stopped.": "Parado.",
    "Not shown.": "Não mostrado.",
    "The overlay could not be shown.": "Não foi possível mostrar o overlay.",
    "No reward screen has been read yet. Press the hotkey on one first.":
        "Nenhuma tela de recompensas foi lida ainda. Primeiro aperte a tecla de atalho em uma.",
    "Not shown": "Não mostrado",
    "The last reading found nothing to show.":
        "A última leitura não encontrou nada para mostrar.",
    "The game window was not found.": "A janela do jogo não foi encontrada.",
    "Showing for 5 seconds.": "Mostrando por 5 segundos.",
    "Aligning at {where}": "Alinhando em {where}",
    "The position could not be stored: {error}":
        "Não foi possível guardar a posição: {error}",
    "Shown, locked at {where}": "Mostrada, fixada em {where}",
    "Shown over the game.": "Mostrado sobre o jogo.",
    "Rewards page": "Página Recompensas",
    "unavailable: {error}": "indisponível: {error}",
    "Log files: {folder} (one per week, the last {weeks} are kept)":
        "Arquivos de log: {folder} (um por semana, os últimos {weeks} são mantidos)",
    "Create report": "Criar relatório",
    "Open reports folder": "Abrir pasta de relatórios",
    "Diagnostic reports: {folder} ({count} saved, the last {keep} are kept). One text file to pass on when something is wrong; nothing is sent.":
        "Relatórios de diagnóstico: {folder} ({count} salvos, os últimos {keep} são mantidos). Um arquivo de texto para enviar quando algo estiver errado; nada é enviado.",
    "Written: {name}": "Gravado: {name}",
    "The report could not be written:\n{message}":
        "Não foi possível gravar o relatório:\n{message}",
    "Cannot create {folder}:\n{error}": "Não foi possível criar {folder}:\n{error}",
    "Reward regions: measured values": "Áreas de recompensa: valores medidos",
    "Reward regions: your own calibration in config.toml ({count} values)":
        "Áreas de recompensa: sua própria calibração no config.toml ({count} valores)",
    "Detection failed": "Falha na detecção",
    "Could not query X11 windows:\n{error}":
        "Não foi possível consultar as janelas X11:\n{error}",
    "No viewable windows found.": "Nenhuma janela visível encontrada.",
    "Not a key name": "Não é um nome de tecla",
    "A piece your collection still needs": "Uma peça que sua coleção ainda precisa",
    "Missing from a set you have not mastered yet, against a duplicate or a piece of a set you already mastered. Lines above this one weigh every reward, lines below it tell the two kinds apart as before.":
        "Falta num conjunto que você ainda não dominou, ao contrário de uma duplicata ou de uma peça de um conjunto já dominado. As linhas acima desta pesam todas as recompensas, as de baixo distinguem os dois tipos como antes.",
    "Hard to get any other way": "Difícil de conseguir de outro jeito",
    "Few or no relics left that drop it, and you hold few or none.":
        'Poucas relíquias, ou nenhuma, ainda a soltam, e você tem poucas ou nenhuma.',
    "Taking it leaves the set with nothing missing.":
        "Ao pegá-la, não falta mais nada no conjunto.",
    "How far the set already is": "Quão adiantado está o conjunto",
    "More pieces of its set in hand beats fewer.":
        "Ter mais peças do conjunto vale mais que ter menos.",
    "Item type": "Tipo de item",
    "Warframe, weapon and so on, by the numbers below.":
        "Warframe, arma e assim por diante, pelos números abaixo.",
    "Smaller set": "Conjunto menor",
    "Fewer pieces to collect for the same progress.":
        "Menos peças a juntar para o mesmo progresso.",
    "Fewer relics drop it": "Menos relíquias o soltam",
    "Harder to come back for later.": "Mais difícil de buscar depois.",
    "Rarer drop": "Queda mais rara",
    "Rare before uncommon before common.": "Raro antes de incomum antes de comum.",
    "More ducats": "Mais Ducats",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set (duplicates, pieces of a mastered set); above it for every reward.":
        "Abaixo de “Uma peça que sua coleção ainda precisa”, só para recompensas que não somam nada a um conjunto (duplicatas, peças de um conjunto dominado); acima, para todas.",
    "More platinum": "Mais Platina",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set; above it for every reward. A price counts once it is known, so the recommendation can still change a moment after the reading. Needs \"Look up platinum prices for the reward screen\".":
        "Abaixo de “Uma peça que sua coleção ainda precisa”, só para recompensas que não somam nada a um conjunto; acima, para todas. Um preço conta depois de conhecido, então a recomendação ainda pode mudar um instante depois da leitura. Requer “Consultar preços em Platina para a tela de recompensas”.",
    "Platinum prices": "Preços em Platina",
    "Look up platinum prices for the reward screen":
        "Consultar preços em Platina para a tela de recompensas",
    "Order of the recommendation": "Ordem da recomendação",
    "When the Rewards page compares two options, the first line of this list that tells them apart decides. Line 1 matters most. Forma is always last.":
        "Quando a página Recompensas compara duas opções, decide a primeira linha desta lista que as distingue. A linha 1 pesa mais. Forma fica sempre por último.",
    "Matters more": "Pesa mais",
    "Matters less": "Pesa menos",
    "Item type: 1 comes first. The same number means the same weight. A type that is not listed counts as Anything else.":
        "Tipo de item: 1 vem primeiro. O mesmo número significa o mesmo peso. Um tipo não listado conta como Todo o resto.",
    "Anything else": "Todo o resto",
    "Reset to default": "Restaurar padrão",
    "Quick missions": "Missões rápidas",
    "The Fissures page marks these mission types in green: short runs, ten reactant and out. Void Storms never count as quick.":
        "A página Fendas marca estes tipos de missão em verde: missões curtas, 10 reagentes e pronto. Tempestades do Void nunca contam como rápidas.",
    "Delete my inventory...": "Excluir meu inventário...",
    "Delete everything...": "Excluir tudo...",
    "Delete your inventory?": "Excluir seu inventário?",
    "Delete my inventory": "Excluir meu inventário",
    "Nothing deleted": "Nada excluído",
    "The inventory could not be deleted:\n{error}":
        "Não foi possível excluir o inventário:\n{error}",
    "There was nothing to back up.": "Não havia nada para salvar em backup.",
    "The backup is in the trash as {name}. To use it, drag it out of the trash into your home folder first.":
        "O backup está na lixeira como {name}. Para usá-lo, primeiro arraste-o da lixeira para a sua pasta pessoal.",
    "The trash was not available; the backup is at\n{path}":
        "A lixeira não estava disponível; o backup está em\n{path}",
    "Inventory deleted": "Inventário excluído",
    "Update running": "Atualização em andamento",
    "The game data is being updated. Wait until it has finished, then delete.":
        "Os dados do jogo estão sendo atualizados. Espere terminar e então exclua.",
    "Delete everything?": "Excluir tudo?",
    "Delete everything": "Excluir tudo",
    "Not everything was deleted": "Nem tudo foi excluído",
    "{error}\n\nThe tracker starts again now with what is left.":
        "{error}\n\nO programa vai reiniciar agora com o que restou.",
    "How the tracker looks, the game data behind the recommendations, how a reward screen is captured and what counts as a quick fissure. First-time steps are on the Setup page.":
        "A aparência do programa, os dados do jogo por trás das recomendações, como uma tela de recompensas é capturada e o que conta como fenda rápida. Os primeiros passos estão na página Configuração.",
    "{source}   ·   Version {number}   ·   {build}   ·   {time}":
        "{source}   ·   Versão {number}   ·   {build}   ·   {time}",
    "What's new": "Novidades",
    "Appearance": "Aparência",
    "Capture": "Captura",
    "Reset": "Redefinir",
    "Theme": "Tema",
    "Text size": "Tamanho do texto",
    "{size} pt": "{size} pt",
    "Dismissed readings": "Leituras descartadas",
    "Forget all": "Esquecer todas",
    "Ask about these readings again on the next import.":
        "Perguntar de novo sobre essas leituras na próxima importação.",
    "The database could not be read — use Update now below to rebuild it.":
        "Não foi possível ler o banco de dados — use “Atualizar agora” abaixo para reconstruí-lo.",
    "{count} reading(s) dismissed during past imports":
        "{count} leitura(s) descartada(s) em importações anteriores",
    "none yet": "nenhuma ainda",
    "Dismissals cleared": "Descartes apagados",
    "Forgot {count} dismissed reading(s). The next import will ask about them again.":
        "{count} leitura(s) descartada(s) esquecida(s). A próxima importação vai perguntar sobre elas de novo.",
    "config: {path}": "configuração: {path}",
    "Reference data": "Dados de referência",
    "Checking...": "Verificando...",
    "Update the reference data by itself, once a day":
        "Atualizar os dados de referência sozinho, uma vez por dia",
    "Update now": "Atualizar agora",
    "Force re-download": "Forçar novo download",
    "Manifests unchanged ({count} in index) — nothing to download.":
        "Manifestos inalterados ({count} no índice) — nada a baixar.",
    "Automatic (from the game's log)": "Automático (pelo log do jogo)",
    "{language} (not tried on a real game)": "{language} (não testado em um jogo de verdade)",
    "Game language": "Idioma do jogo",
    "The game is set to": "O jogo está em",
    "This decides how the reward screen is read and how its rewards are named, not the language of the tracker's own texts. It applies to the next reading. The names of another language come with the next game data update.":
        "Isso decide como a tela de recompensas é lida e como as recompensas são nomeadas, não o idioma dos textos do programa. Vale a partir da próxima leitura. Os nomes de outro idioma vêm com a próxima atualização dos dados do jogo.",
    "Interface language": "Idioma da interface",
    "The tracker is in": "O programa está em",
    "Automatic (the system's language)": "Automático (idioma do sistema)",
    "{language} (translated by machine, not proofread)":
        "{language} (traduzido por máquina, sem revisão)",
    "This decides the language of the tracker's own window, overlay and messages; the names of things in the game follow the game language below. It is read when the tracker starts.":
        "Isso decide o idioma da janela, do overlay e das mensagens do programa; os nomes das coisas do jogo seguem o idioma do jogo abaixo. É lido quando o programa inicia.",
    "Restart now": "Reiniciar agora",
    "After a restart the tracker is in {language}.":
        "Após reiniciar, o programa estará em {language}.",
    "The game data is being updated. Wait until it has finished, then restart.":
        "Os dados do jogo estão sendo atualizados. Espere terminar e então reinicie.",
    "Restart the tracker?": "Reiniciar o programa?",
    "What the Import page has read and not yet written is lost.":
        "O que a página Importar leu e ainda não gravou será perdido.",
    "Restart": "Reiniciar",
    "the answer is larger than {limit} bytes":
        "a resposta é maior que {limit} bytes",
    "set by the variable {name}, which wins over the setting":
        "definido pela variável {name}, que prevalece sobre a opção",
    "chosen in Settings": "escolhido em Opções",
    "the system's language": "o idioma do sistema",
    "default, the system's language is none the tracker has":
        "padrão, o programa não tem o idioma do sistema",
    "Downloading {count} manifest(s)...":
        "Baixando {count} manifesto(s)...",
    "In use: {language}.": "Em uso: {language}.",
    "Program updates": "Atualizações do programa",
    "Look for a new version of the tool by itself, once a day":
        "Procurar sozinho uma versão nova do programa, uma vez por dia",
    "This asks GitHub, where the tool is published, for the number of the newest release - one request, nothing is sent about you, nothing is downloaded or installed. When there is a newer one, a notice with a link appears at the top of the window.":
        "Isso pergunta ao GitHub, onde o programa é publicado, o número da versão mais recente - um único pedido, nada é enviado sobre você, nada é baixado nem instalado. Quando há uma mais nova, um aviso com um link aparece no topo da janela.",
    "Check for updates": "Procurar atualizações",
    "Could not start a check.": "Não foi possível iniciar a verificação.",
    "Version {version} is available (you have {current}). See the notice at the top of the window.":
        "A versão {version} está disponível (você tem a {current}). Veja o aviso no topo da janela.",
    "You are up to date: {version}.": "Você está atualizado: {version}.",
    "Could not check: {message}.": "Não foi possível verificar: {message}.",
    "Detect...": "Detectar...",
    "{language} NAMES NOT UPDATED: {error}":
        "NOMES EM {language} NÃO ATUALIZADOS: {error}",
    "Calibrate reward regions...": "Calibrar áreas de recompensa...",
    "One dragged box on a screenshot of a reward screen, and the Rewards page knows where to look — with a test that reads the names back before you trust it.":
        "Basta 1 retângulo arrastado numa captura de tela de recompensas, e a página Recompensas sabe onde olhar — com um teste que lê os nomes antes de você confiar.",
    "Show the recommendation as a desktop notification":
        "Mostrar a recomendação como notificação",
    "Save capture settings": "Salvar opções de captura",
    "Building database...": "Montando o banco de dados...",
    "Reward pictures": "Imagens de recompensas",
    "Keep a picture of every reward screen":
        "Guardar uma imagem de cada tela de recompensas",
    "Folder": "Pasta",
    "Choose folder...": "Escolher pasta...",
    "Open folder": "Abrir pasta",
    "never": "nunca",
    " days": " dias",
    "Applying vault status from DE's drop tables...":
        "Aplicando o status do Cofre a partir das tabelas de drop da DE...",
    "One picture per reading, one folder per day, about 1.3 MB each at 4K. The pictures show the whole game window, so your squad's names are on them. Use them to look back at what was on the screen, or to measure the reading regions. Old day folders are moved to the trash when the program starts, but only those that hold nothing except these pictures.":
        "Uma imagem por leitura, uma pasta por dia, cerca de 1,3 MB cada em 4K. As imagens mostram a janela inteira do jogo, então os nomes do seu esquadrão aparecem nelas. Use-as para rever o que estava na tela, ou para medir as áreas de leitura. Pastas de dias antigos vão para a lixeira quando o programa inicia, mas só as que não têm nada além dessas imagens.",
    "No folder chosen": "Nenhuma pasta escolhida",
    "Folder for the reward pictures": "Pasta das imagens de recompensas",
    "Could not open": "Não foi possível abrir",
    "VAULT STATUS NOT UPDATED: {error}": "STATUS DO COFRE NÃO ATUALIZADO: {error}",
    "No reference data yet, or it could not be read. Update now will fetch and rebuild it.":
        "Ainda não há dados de referência, ou não puderam ser lidos. “Atualizar agora” os busca e reconstrói.",
    "Reference data has never been downloaded. Click \"Update now\" to fetch the game's item and relic data before using the tool.":
        "Os dados de referência nunca foram baixados. Clique em “Atualizar agora” para buscar os dados de itens e relíquias do jogo antes de usar o programa.",
    "Last updated {stamp} — {age}. That is older than the configured {days}-day reminder; consider updating.":
        "Última atualização {stamp} — {age}. Isso passa do lembrete configurado de {days} dias; considere atualizar.",
    "  note: {note}": "  nota: {note}",
    "The line turns into a reminder after {days} days.":
        "A linha vira um lembrete depois de {days} dias.",
    "The tool updates it by itself once a day.":
        "O programa os atualiza sozinho uma vez por dia.",
    "Last updated {stamp} — {age}.": "Última atualização {stamp} — {age}.",
    "No database built yet.": "Nenhum banco de dados montado ainda.",
    "automatic": "automática",
    "button": "botão",
    "forced re-download": "novo download forçado",
    "Updates itself once a day, but only after the first download: that one is the button's.":
        "Atualiza sozinho uma vez por dia, mas só depois do primeiro download: esse é do botão.",
    "Updates itself once a day; the next check is due now.":
        "Atualiza sozinho uma vez por dia; a próxima verificação já pode ser feita.",
    "Updates itself once a day; the next check comes after {time}.":
        "Atualiza sozinho uma vez por dia; a próxima verificação vem depois de {time}.",
    "Updating by itself is off.": "A atualização automática está desligada.",
    "Last run {time} ({how}): {detail}": "Última execução {time} ({how}): {detail}",
    "The automatic update of {time} failed: {detail}.":
        "A atualização automática de {time} falhou: {detail}.",
    "It tries again after {time}.": "Nova tentativa depois de {time}.",
    "new": "novo",
    "OK": "OK",
    "Uncheck all": "Desmarcar todos",
    "Check all": "Marcar todos",
    "Mark as mastered": "Marcar como dominado",
    "Mastery from your profile": "Maestria do seu perfil",
    "{added} new — {total} mastered in total":
        "{added} novos — {total} dominados no total",
    "Warframe’s profile records the affinity earned on every item the account has levelled, whether or not it is still owned — which is why this finds what a scan of the inventory cannot. The profile lists {total} item(s) at their rank cap. {already} of those are already marked here, so {added} would be added. {short} more have not reached their cap yet and are left alone.\n\nMastery cannot be un-set by a later scan, so it is worth a look before writing.":
        "O perfil do Warframe registra a afinidade ganha em cada item que a conta evoluiu, ainda em posse ou não — por isso ele encontra o que um escaneamento do inventário não consegue. O perfil lista {total} item(ns) no nível máximo. {already} deles já estão marcados aqui, então {added} seriam adicionados. Outros {short} ainda não chegaram ao máximo e ficam como estão.\n\nA maestria não pode ser desmarcada por um escaneamento posterior, então vale a pena olhar antes de gravar.",
    "Item": "Item",
    "Affinity earned": "Afinidade ganha",
    "{held} stored, {missing} still to fetch. They come from Warframe's own content host, one every tenth of a second, and only for things you hold — about {minutes} minute(s).":
        "{held} guardadas, {missing} ainda a buscar. Elas vêm do servidor de conteúdo do próprio Warframe, uma a cada décimo de segundo, e só para coisas que você tem — cerca de {minutes} minuto(s).",
    "{held} stored, nothing missing. Pictures are fetched only for things you did not hold before.":
        "{held} guardadas, nada faltando. Só são buscadas imagens de coisas que você não tinha antes.",
    "No pictures yet. Import an inventory first — pictures are fetched for what you hold, not for the whole game.":
        "Ainda sem imagens. Importe um inventário primeiro — as imagens são buscadas para o que você tem, não para o jogo todo.",
    "Automatic fetching is off.": "A busca automática está desligada.",
    "Next automatic run: after {time}, and after the next import":
        "Próxima execução automática: depois de {time} e após a próxima importação",
    "Fetching pictures...": "Buscando imagens...",
    "Last run just now: {message}.": "Última execução agora há pouco: {message}.",
    "Open the Inventory to see them.": "Abra o inventário para vê-las.",
    "after an import": "após uma importação",
    "reload": "recarregar",
    "Item pictures": "Imagens de itens",
    "Fetch missing pictures by themselves": "Buscar sozinho as imagens que faltam",
    "Fetch missing pictures now": "Buscar imagens que faltam agora",
    "Review...": "Revisar...",
    "Find your id once: log in at warframe.com, press F12, open Storage (Firefox) or Application (Chrome), then Cookies, https://www.warframe.com, select the cookie \"user-info\" and copy \"user_id\" from its parsed value into the field above. If the server ever refuses the tool, copy the address, open it in your browser, save the page as a file and load it here.":
        "Encontre seu ID uma vez: entre em warframe.com, aperte F12, abra Armazenamento (Firefox: Storage) ou Application (Chrome), depois Cookies, https://www.warframe.com, selecione o cookie “user-info” e copie “user_id” do valor interpretado para o campo acima. Se algum dia o servidor recusar o programa, copie o endereço, abra-o no navegador, salve a página como arquivo e carregue-o aqui.",
    "Not fetched yet.": "Ainda não buscado.",
    "no answer": "sem resposta",
    "Last fetch {time} ({how}): {code} — {detail}":
        "Última busca {time} ({how}): {code} — {detail}",
    "Kept copy: {path}": "Cópia guardada: {path}",
    "Enter your account id to fetch automatically.":
        "Digite o ID da sua conta para buscar automaticamente.",
    "Next automatic fetch: after {time}": "Próxima busca automática: depois de {time}",
    "{count} requests in the last 24 hours. Many requests in a short time have already made Warframe's server lock an address out of the game's login. Wait before fetching again.":
        "{count} pedidos nas últimas 24 horas. Muitos pedidos em pouco tempo já fizeram o servidor do Warframe bloquear o login do jogo para um endereço. Espere antes de buscar de novo.",
    "Fetching your profile...": "Buscando seu perfil...",
    "Enter a valid account id first (24 hex characters).":
        "Digite primeiro um ID de conta válido (24 caracteres hexadecimais).",
    "Enter your account id first.": "Digite primeiro o ID da sua conta.",
    "Address copied. Open it in a browser, save what it shows as a file, then load that file here.":
        "Endereço copiado. Abra-o num navegador, salve o que ele mostrar como arquivo e carregue esse arquivo aqui.",
    "The profile page you saved": "A página de perfil que você salvou",
    "Profile data (*.json *.txt *.html);;All files (*)":
        "Dados de perfil (*.json *.txt *.html);;Todos os arquivos (*)",
    "{count} item(s) in the profile, nothing new — {already} already marked, {short} not yet at their rank cap.":
        "{count} item(ns) no perfil, nada novo — {already} já marcados, {short} ainda não no nível máximo.",
    "{done} of {total} tracked items are marked as mastered.":
        "{done} de {total} itens acompanhados estão marcados como dominados.",
    "Mastery from your Warframe profile": "Maestria do seu perfil do Warframe",
    "Account id — 24 hex characters": "ID: 24 caracteres hexadecimais",
    "Copy address": "Copiar endereço",
    "Load saved profile...": "Carregar perfil salvo...",
    "Fetch my profile once a day": "Buscar meu perfil uma vez por dia",
    "Fetch my profile now": "Buscar meu perfil agora",
    "the result could not be recorded: {error}":
        "não foi possível registrar o resultado: {error}",
    "the answer could not be recorded: {error}":
        "não foi possível registrar a resposta: {error}",
    "XTranslateCoordinates failed for window 0x{window}":
        "XTranslateCoordinates falhou para a janela 0x{window}",
    "XQueryPointer failed": "XQueryPointer falhou",
    "cannot open X display (is DISPLAY set?)":
        "não é possível abrir o display X (DISPLAY está definido?)",
    "XGetImage failed for window 0x{window} at {x},{y} {width}x{height} (window is {full_width}x{full_height})":
        "XGetImage falhou para a janela 0x{window} em {x},{y} {width}x{height} (a janela tem {full_width}x{full_height})",
    "That backup is damaged: entry {position} of '{key}' is incomplete or has a value of the wrong kind.":
        "O backup está danificado: a entrada {position} de '{key}' está incompleta ou tem um valor do tipo errado.",
    "That backup is damaged: '{key}' holds something that is not a name.":
        "O backup está danificado: '{key}' contém algo que não é um nome.",
    "Could not read that file: {error}": "Não foi possível ler o arquivo: {error}",
    "That file is not a backup written by this tool.":
        "Esse arquivo não é um backup gravado por este programa.",
    "That file is larger than {size} MB, which no backup of this tool is.":
        "Esse arquivo é maior que {size} MB, coisa que nenhum backup deste programa é.",
    "The database did not take the backup: {error}":
        "O banco de dados não aceitou o backup: {error}",
    "That backup is damaged: '{key}' is not a list.":
        "O backup está danificado: '{key}' não é uma lista.",
    "That JSON is not an inventory backup.": "Esse JSON não é um backup de inventário.",
    "That backup is damaged: its format is not a number.":
        "O backup está danificado: o formato não é um número.",
    "That backup is format {version} and this build reads {format}. Update the tool rather than restoring it half-read.":
        "O backup está no formato {version} e esta versão lê {format}. Atualize o programa em vez de restaurá-lo pela metade.",
    "{filename} not available — its names cannot be dismissed":
        "{filename} indisponível — os nomes dele não podem ser descartados",
    "items": "itens",
    "parts": "peças",
    "relics": "relíquias",
    "rewards": "recompensas",
    "textures": "texturas",
    "{count} component blueprints registered as aliases of their component":
        "{count} diagramas de componentes registrados como apelidos do componente",
    "{count} items built from a single blueprint got that blueprint registered as their one part":
        "{count} itens construídos com um único diagrama tiveram esse diagrama registrado como sua única peça",
    "{count} recipes produced an item with no resolvable name (e.g. {examples})":
        "{count} receitas geram um item sem nome identificável (ex.: {examples})",
    "{count} non-set relic rewards added (Forma and friends — Forma alone drops from 2180 relics)":
        "{count} recompensas de relíquia fora de conjuntos adicionadas (Forma e companhia — só a Forma cai de 2.180 relíquias)",
    "{count} reward targets did not resolve to a known part; most common: {examples}":
        "{count} alvos de recompensa não corresponderam a nenhuma peça conhecida; os mais comuns: {examples}",
    "{language} names: manifests unchanged.":
        "Nomes em {language}: manifestos inalterados.",
    "{language} names: downloading {count} manifest(s)...":
        "Nomes em {language}: baixando {count} manifesto(s)...",
    "{count} fetched": "{count} buscados",
    "{count} missing on the server": "{count} ausentes no servidor",
    "{count} could not be read": "{count} ilegíveis",
    "{line}; stopped: {reason}": "{line}; parado: {reason}",
    "{line}; stopped by you": "{line}; parado por você",
    "updated": "atualizado",
    "manifests unchanged": "manifestos inalterados",
    "{count} manifest downloaded": "{count} manifesto baixado",
    "{count} manifests downloaded": "{count} manifestos baixados",
    "{head}, vault status refreshed": "{head}, status do Cofre atualizado",
    "the page has no section {missing} - it is not the drop-table page this reads (sections found: {found})":
        "a página não tem a seção {missing} - não é a página de tabelas de drop que este leitor lê (seções encontradas: {found})",
    "none": "nenhuma",
    "the {section} section lists no relic - its table layout has changed":
        "a seção {section} não lista nenhuma relíquia - o formato da tabela mudou",
    "no reward table names a single relic - the table layout has changed or the page is incomplete":
        "nenhuma tabela de recompensas cita sequer uma relíquia - o formato da tabela mudou ou a página está incompleta",
    "the database holds no relics yet - run a full update first":
        "o banco de dados ainda não tem relíquias - faça primeiro uma atualização completa",
    "none of the {count} relics the page drops is in the database (e.g. {examples})":
        "nenhuma das {count} relíquias que a página solta está no banco de dados (ex.: {examples})",
    "every one of the {count} relic names in the database would be available - that is not a drop table, refusing to write it":
        "todos os {count} nomes de relíquia do banco de dados ficariam disponíveis - isso não é uma tabela de drop, recusando gravar",
    "{count} relic(s) drop according to the page but are not in the database yet - a full update loads them: {names}":
        "{count} relíquia(s) caem segundo a página, mas ainda não estão no banco de dados - uma atualização completa as carrega: {names}",
    "{count} dropping relic(s) have no contents table on the page: {names}":
        "{count} relíquia(s) que caem não têm tabela de conteúdo na página: {names}",
    "{count} relic name(s) in the database appear nowhere on the page and count as vaulted":
        "{count} nome(s) de relíquia do banco de dados não aparecem em nenhum lugar da página e contam como no cofre",
    "the page carries no 'Last Update' line; its date is unknown":
        "a página não tem a linha 'Last Update'; a data dela é desconhecida",
    "vault status left as it was (last refreshed {time} UTC)":
        "status do Cofre mantido como estava (atualizado pela última vez {time} UTC)",
    "vault status left as it was (never refreshed)":
        "status do Cofre mantido como estava (nunca atualizado)",
    "sources.droptables_url is not set in {path}":
        "sources.droptables_url não está definido em {path}",
    "there is no database at {path} yet - run a full update":
        "ainda não há banco de dados em {path} - faça uma atualização completa",
    "download of {url} failed: {error}":
        "o download de {url} falhou: {error}",
    "the refused page is kept as {path}": "a página recusada foi guardada como {path}",
    "the refused page ({size} bytes) is too large to be kept":
        "a página recusada ({size} bytes) é grande demais para ser guardada",
    "drop tables kept at {path} (page dated {date})":
        "tabelas de drop guardadas em {path} (página datada de {date})",
    "drop tables kept at {path}": "tabelas de drop guardadas em {path}",
    "the system's language, {why}": "o idioma do sistema, {why}",
    "default, {why}": "padrão, {why}",
    "set in Settings": "definido em Opções",
    "the game log cannot be read": "não é possível ler o log do jogo",
    "the game log names no language": "o log do jogo não cita nenhum idioma",
    "default, the game log names {code}, which the tracker does not know":
        "padrão, o log do jogo cita {code}, que o programa não conhece",
    "from the game log": "do log do jogo",
    "ENGLISH": "INGLÊS",
    "GERMAN": "ALEMÃO",
    "FRENCH": "FRANCÊS",
    "SPANISH": "ESPANHOL",
    "ITALIAN": "ITALIANO",
    "PORTUGUESE": "PORTUGUÊS",
    "POLISH": "POLONÊS",
    "TURKISH": "TURCO",
    "no OCR backend: 'tesseract' is missing ({hint})":
        "sem backend de OCR: falta o 'tesseract' ({hint})",
    "no OCR backend: install 'tesseract' and 'tesseract-data-eng', optionally 'tesserocr' for the faster in-process API":
        "sem backend de OCR: instale 'tesseract' e 'tesseract-data-eng' e, opcionalmente, 'tesserocr' para a API mais rápida dentro do processo",
    "no answer recorded": "nenhuma resposta registrada",
    "the server's copy is no newer than the one kept (from {time} UTC)":
        "a cópia do servidor não é mais nova que a guardada (de {time} UTC)",
    "HTTP 200, but {reason}": "HTTP 200, mas {reason}",
    "HTTP 200, but could not save it: {error}":
        "HTTP 200, mas não foi possível salvar: {error}",
    "nothing new — {already} already marked, {short} not yet at their rank cap":
        "nada novo — {already} já marcados, {short} ainda não no nível máximo",
    "{count} item(s) reached their rank cap — review them before they are marked":
        "{count} item(ns) chegaram ao nível máximo — revise antes de marcá-los",
    "{count} newly mastered: {names}": "{count} recém-dominados: {names}",
    "{names} (+{more} more)": "{names} (+{more} mais)",
    "{message}; server copy from {time} UTC":
        "{message}; cópia do servidor de {time} UTC",
    "That file is larger than {size} MB, which a profile is not.":
        "Esse arquivo é maior que {size} MB, coisa que um perfil não é.",
    "That file is not the profile JSON.": "Esse arquivo não é o JSON de perfil.",
    "That file": "Esse arquivo",
    "The answer": "A resposta",
    "{source} is empty. The profile address answers with nothing when given a player name instead of an account id — check the id.":
        "{source} está vazio. O endereço do perfil não responde nada quando recebe um nome de jogador em vez de um ID de conta — confira o ID.",
    "{source} is not the profile JSON. Open the address in a browser and save the page it shows, not a screenshot of it.":
        "{source} não é o JSON de perfil. Abra o endereço num navegador e salve a página que ele mostrar, não uma captura de tela dela.",
    "{source} has no XPInfo section. It may be a different Warframe endpoint, or the profile may be private.":
        "{source} não tem a seção XPInfo. Pode ser outro endpoint do Warframe, ou o perfil pode ser privado.",
    "The profile carries no levelling history.":
        "O perfil não traz histórico de evolução.",
    "no release is published yet": "nenhuma versão foi publicada ainda",
    "version {version} is available": "a versão {version} está disponível",
    "up to date (latest release {version})":
        "atualizado (versão mais recente {version})",
    "the answer is not JSON": "a resposta não é JSON",
    "the answer is not a release": "a resposta não é uma versão publicada",
    "the release has no version number as its tag":
        "a versão publicada não tem número de versão como tag",
    "the release has no web address of this project":
        "a versão publicada não tem endereço web deste projeto",
    "unknown": "desconhecido",
    "Your parts, items, relics, mods, arcanes and mastery, with the import history and the dismissed readings. Settings, game data, prices and the riven history stay. A backup goes to the trash first, then the tracker starts again.":
        "Suas peças, itens, relíquias, mods, arcanos e maestria, com o histórico de importações e as leituras descartadas. Opções, dados do jogo, preços e o histórico de Riven ficam. Primeiro um backup vai para a lixeira, depois o programa reinicia.",
    "The inventory as above, the settings, the downloaded game data, the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the tracker starts again as on its first launch.":
        "O inventário como acima, as opções, os dados do jogo baixados, o perfil salvo, os arquivos de log, os relatórios de diagnóstico, preços e o histórico de Riven. Os arquivos vão para a lixeira e o programa reinicia como na primeira vez.",
    "This deletes your inventory and mastery, the import history, all settings (hotkey, reward regions, theme), the downloaded game data, the saved profile, the log files, the diagnostic reports, the prices and the riven history. The riven history cannot be downloaded again: the source only offers the current week.\n\nThe files go to the trash. Recordings and screenshots in your own folders stay, and so does the program itself.\n\nThe tracker then starts again as on its first launch.":
        "Isto exclui seu inventário e maestria, o histórico de importações, todas as opções (tecla de atalho, áreas de recompensa, tema), os dados do jogo baixados, o perfil salvo, os arquivos de log, os relatórios de diagnóstico, os preços e o histórico de Riven. O histórico de Riven não pode ser baixado de novo: a fonte só oferece a semana atual.\n\nOs arquivos vão para a lixeira. Gravações e capturas de tela nas suas próprias pastas ficam, assim como o programa.\n\nDepois o programa reinicia como na primeira vez.",
    "Warframes": "Warframes",
    "Primary": "Primária",
    "Secondary": "Secundária",
    "Melee": "Corpo a Corpo",
    "Archwing": "Archwing",
    "Archgun": "Arch-Arma",
    "Archmelee": "Arch-Branca",
    "Necramech": "Necramech",
    "Companion": "Companheiro",
    "Companion Weapon": "Arma de Companheiro",
    "Beast": "Fera",
    # Import and inventory
    "accepted by the scan at {score} — Enter confirms, pick another only if the reading says otherwise":
        "aceito pelo escaneamento com {score} — Enter confirma; escolha outro só se a leitura disser outra coisa",
    "{name} is already recognised on another tile — a second one is usually a skin named after it":
        "{name} já foi reconhecido em outro bloco — um segundo costuma ser uma skin com o nome dele",
    "several names fit this reading equally well":
        "vários nomes servem igualmente para esta leitura",
    "the reading is too damaged to be sure":
        "a leitura está danificada demais para ter certeza",
    "Record":
        "Gravar",
    "Record one inventory tab at a time, scrolling slowly from top to bottom, or take a screenshot of each screen (on KDE Spectacle does both; the guide has the keys). The tabs to record are Warframes, Weapons, Companions (tick ONLY SELLABLE there), Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. Leave out the tab that shows everything: most of it is not tracked, and what resembles a tracked name there becomes a question in the review. Put the files of one import in a folder of their own. A tile seen several times is read several times, and the repetition corrects the reading.":
        "Grave uma aba do inventário por vez, rolando devagar de cima a baixo, ou faça uma captura de cada tela (no KDE, o Spectacle faz os dois; o guia tem as teclas). As abas a gravar são Warframes, Weapons, Companions (marque ali ONLY SELLABLE), Prime Parts, Vehicles, Archwing Weapons, Necramechs e Relics. Deixe de fora a aba que mostra tudo: a maior parte não é acompanhada, e o que ali se parece com um nome acompanhado vira uma pergunta na revisão. Ponha os arquivos de uma importação numa pasta própria. Um bloco visto várias vezes é lido várias vezes, e a repetição corrige a leitura.",
    "Scan":
        "Escanear",
    "Reading a 4K recording takes a few minutes. Progress and a time estimate are shown throughout, and it can be cancelled without losing what was already read.":
        "Ler uma gravação 4K leva alguns minutos. O progresso e uma estimativa de tempo aparecem o tempo todo, e dá para cancelar sem perder o que já foi lido.",
    "Review":
        "Revisar",
    "Uncertain readings are shown beside a picture of the tile they came from, grouped so each distinct reading is one decision rather than one per tile.":
        "Leituras incertas aparecem ao lado de uma imagem do bloco de onde vieram, agrupadas para que cada leitura distinta seja uma decisão, e não uma por bloco.",
    "Nothing reaches the database until this step. The final table lists every change against what is currently recorded, and each row can be unticked.":
        "Nada chega ao banco de dados antes deste passo. A tabela final lista cada mudança em relação ao que está registrado, e cada linha pode ser desmarcada.",
    "Choose recording...":
        "Escolher gravação...",
    "Every recording and screenshot in the folder, read as one import. One capture per category keeps cosmetics out of the scan, and cosmetics read as the Warframe they belong to are most of what ends up in the review queue.":
        "Todas as gravações e capturas de tela da pasta, lidas como uma só importação. Uma captura por categoria deixa os cosméticos fora do escaneamento, e cosméticos lidos como o Warframe a que pertencem são a maior parte do que vai para a revisão.",
    "No file selected.":
        "Nenhum arquivo selecionado.",
    "Start scan":
        "Escanear",
    "No recording has been applied yet — the inventory is empty or hand-entered.":
        "Nenhuma gravação foi aplicada ainda — o inventário está vazio ou foi digitado à mão.",
    "Currently recorded from a recording: {parts} part(s) across {kinds} kind(s), {items} built item(s). Applying a new scan replaces these — a recording is a photo of the current state, not an addition to it.":
        "Registrado a partir de uma gravação: peças: {parts}, tipos: {kinds}, itens construídos: {items}. Aplicar um novo escaneamento substitui esses dados — uma gravação é uma foto do estado atual, não um acréscimo.",
    "These were read by an older version of the reader (revision {stored}, now {current}). Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Estes dados foram lidos por uma versão antiga do leitor (revisão {stored}, agora {current}). As contagens de pilhas, em especial, erravam quase tanto quanto acertavam antes da atual. Escanear de novo os substitui.",
    "These were read by an older version of the reader. Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Estes dados foram lidos por uma versão antiga do leitor. As contagens de pilhas, em especial, erravam quase tanto quanto acertavam antes da atual. Escanear de novo os substitui.",
    "Choose inventory recording":
        "Escolha a gravação do inventário",
    "Video files (*.mp4 *.mkv *.webm *.mov *.avi);;All files (*)":
        "Arquivos de vídeo (*.mp4 *.mkv *.webm *.mov *.avi);;Todos os arquivos (*)",
    "Choose a folder of captures":
        "Escolha uma pasta de capturas",
    "Nothing to read":
        "Nada para ler",
    "That folder holds no recordings or screenshots.\n\nLooked for: {suffixes}":
        "Essa pasta não tem gravações nem capturas de tela.\n\nProcurado: {suffixes}",
    "Scanning...":
        "Escaneando...",
    "estimating…":
        "estimando…",
    "Cancel scan":
        "Cancelar escaneamento",
    "There are no item names to match tiles against, so this scan would read every tile and recognise none of them.\n\nOpen Setup, press Download game data, then scan.":
        "Não há nomes de itens para comparar com os blocos, então este escaneamento leria cada bloco sem reconhecer nenhum.\n\nAbra a página Configuração, clique em “Baixar dados do jogo” e depois escaneie.",
    "This game language cannot be read yet":
        "Este idioma do jogo ainda não pode ser lido",
    "The game is set to {language}, and a recording of it cannot be read here yet:\n\n{problem}.":
        "O jogo está em {language}, e uma gravação nele ainda não pode ser lida aqui:\n\n{problem}.",
    "Scanning {path}":
        "Escaneando {path}",
    "{stage} — estimating…":
        "{stage} — estimando…",
    "{stage} — about {minutes} min left":
        "{stage} — faltam cerca de {minutes} min",
    "{stage} — about {seconds} s left":
        "{stage} — faltam cerca de {seconds} s",
    "Cancelling…":
        "Cancelando…",
    "stopping — the frame being read has to finish first":
        "parando — o quadro em leitura precisa terminar primeiro",
    "Scan failed":
        "O escaneamento falhou",
    "Could not open the review":
        "Não foi possível abrir a revisão",
    "The scan finished but preparing the review failed:\n\n{error}\n\nThe scan itself is not lost — nothing has been written, and running it again after the fault is fixed will not cost anything else.":
        "O escaneamento terminou, mas preparar a revisão falhou:\n\n{error}\n\nO escaneamento em si não se perdeu — nada foi gravado, e executá-lo de novo depois de corrigida a falha não custa mais nada.",
    "No grid found":
        "Nenhuma grade encontrada",
    "Needs review":
        "A revisar",
    "Accepted":
        "Aceitos",
    "Search a reading or a name":
        "Buscar leitura ou nome",
    "Narrow the list to rows whose reading, answer or reason contains this text. The filter above still applies.":
        "Restringe a lista às linhas cuja leitura, resposta ou motivo contém este texto. O filtro acima continua valendo.",
    "↑↓ move  ·  Shift+↑↓ next/previous question  ·  Num 1-6 pick  ·  Num 0 ignore  ·  Num +/- or Ctrl+↑↓ count  ·  Enter next  ·  Esc back  ·  M type a name  ·  Space keep/drop  ·  click a tile to see where it came from":
        "↑↓ mover  ·  Shift+↑↓ pergunta seguinte/anterior  ·  Num 1-6 escolher  ·  Num 0 ignorar  ·  Num +/- ou Ctrl+↑↓ quantidade  ·  Enter próximo  ·  Esc voltar  ·  M digitar nome  ·  Espaço manter/descartar  ·  clique num bloco para ver a origem",
    "Discard import":
        "Descartar importação",
    "Throw this scan away. Nothing has been written yet.":
        "Joga fora este escaneamento. Nada foi gravado ainda.",
    "Next question  (Enter)":
        "Próxima pergunta  (Enter)",
    "Finish review":
        "Concluir revisão",
    "No tile in the recording could be read. Check that the capture shows the inventory screen and that the names are legible in it.":
        "Nenhum bloco da gravação pôde ser lido. Confira se a captura mostra a tela do inventário e se os nomes estão legíveis nela.",
    "Nothing was recognised. {reason}":
        "Nada foi reconhecido. {reason}",
    "{sure} tile(s) read without a question, {asked} across {readings} reading(s) to answer. Every tile is in this list.":
        "Blocos lidos sem pergunta: {sure}. A responder: {asked} blocos, leituras: {readings}. Todos os blocos estão nesta lista.",
    "ignored":
        "ignorado",
    "{left} question(s) left  ·  {rows} row(s) shown":
        "Perguntas restantes: {left}  ·  linhas exibidas: {rows}",
    "Every question answered  ·  {rows} row(s) shown":
        "Todas as perguntas respondidas  ·  linhas exibidas: {rows}",
    "Choose again":
        "Escolher de novo",
    "Review anyway":
        "Revisar assim mesmo",
    "Discard this import?":
        "Descartar esta importação?",
    "The scan and every decision made in the review will be thrown away. Nothing has been written to the database.":
        "O escaneamento e todas as decisões da revisão serão jogados fora. Nada foi gravado no banco de dados.",
    "Unreviewed readings":
        "Leituras não revisadas",
    "This capture showed the following counts. Applying replaces the recorded count for each checked row with what was seen.":
        "Esta captura mostrou as quantidades abaixo. Aplicar substitui a quantidade registrada de cada linha marcada pelo que foi visto.",
    "Apply":
        "Aplicar",
    "Kind":
        "Tipo",
    "Name":
        "Nome",
    "Currently recorded":
        "Registrado",
    "Write this":
        "Gravar",
    "Write to database":
        "Gravar no banco de dados",
    "Some typed names matched nothing":
        "Alguns nomes digitados não correspondem a nada",
    "These were typed by hand but do not match anything in the database, so they cannot be written:\n\n  {names}\n\nGo back and correct them, or leave them — everything else on this page is unaffected.":
        "Estes foram digitados à mão, mas não correspondem a nada no banco de dados, então não podem ser gravados:\n\n  {names}\n\nVolte e corrija-os, ou deixe assim — o resto desta página não é afetado.",
    "{kind}, gone?{source}":
        "{kind}, sumiu?{source}",
    "{kind}, built":
        "{kind}, construído",
    "not mastered":
        "não dominado",
    "rank 30 seen":
        "nível 30 visto",
    "Type a different number if the scan miscounted.":
        "Digite outro número se o escaneamento contou errado.",
    "{lowered} row(s) at the top would write 0 or less than is recorded ({gone} gone?, {built} built). Look at those first.":
        "Linhas no topo que gravariam 0 ou menos que o registrado: {lowered} (sumiu?: {gone}, construídos: {built}). Olhe essas primeiro.",
    "Rows marked \"gone?\" were recorded before and are absent from this capture. They are proposed as 0 and left unchecked: absence is weaker evidence than presence, since a category you did not capture looks exactly like one you sold. A part being built in the foundry is missing from every capture too: if you know it is there, leave the row unchecked. Rows from your own hand entries or relic picks are marked.":
        "Linhas marcadas com “sumiu?” estavam registradas antes e não aparecem nesta captura. Elas são propostas como 0 e ficam desmarcadas: a ausência é uma prova mais fraca que a presença, pois uma categoria que você não capturou parece exatamente uma que você vendeu. Uma peça em construção na forja também falta em toda captura: se você sabe que ela está lá, deixe a linha desmarcada. Linhas das suas entradas à mão ou escolhas de relíquia são marcadas.",
    " (by hand)":
        " (à mão)",
    " (picked)":
        " (escolhido)",
    " (test)":
        " (teste)",
    " (profile)":
        " (perfil)",
    "{category} parts":
        "Peças de {category}",
    "built {category} items":
        "itens de {category} construídos",
    "Too few tiles to judge: {groups}. Nothing there is proposed as gone.":
        "Poucos blocos para avaliar: {groups}. Nada ali é proposto como sumido.",
    "{missing} of {total} recorded {group} are absent from this capture. If the recording did not reach the end of the tab, leave them unticked.":
        "{missing} de {total} {group} registrados não aparecem nesta captura. Se a gravação não chegou ao fim da aba, deixe-os desmarcados.",
    "{missing} of {total} recorded {group} ({share}) are absent from this capture — too many to be sales, so they are left alone. Capture that tab again if they really are gone.":
        "{missing} de {total} {group} registrados ({share}) não aparecem nesta captura — demais para serem vendas, então ficam como estão. Capture essa aba de novo se realmente sumiram.",
    "Import applied":
        "Importação aplicada",
    "Wrote {written} record(s), {moved} of them a change.\n\nRecorded as import #{journal}. The Import page lists it with what it moved, and can take it back.":
        "Registros gravados: {written}, dos quais mudanças: {moved}.\n\nRegistrado como importação #{journal}. A página Importar mostra o que ela mudou e pode desfazê-la.",
    "set mastered":
        "conjunto dominado",
    "Its recipe asks for {needed}, but the set is built and nothing else is built from it":
        "A receita pede {needed}, mas o conjunto está construído e nada mais é construído a partir dele",
    "Its recipe asks for {needed}, but the set is mastered and nothing else is built from it":
        "A receita pede {needed}, mas o conjunto está dominado e nada mais é construído a partir dele",
    "Its recipe asks for {needed}":
        "A receita pede {needed}",
    "Inventory":
        "Inventário",
    "Progress":
        "Progresso",
    "Duplicates":
        "Duplicatas",
    "Add and correct":
        "Adicionar e corrigir",
    "Nothing tracked has parts or a finished copy recorded yet. Use Collection → Add and correct, or import a recording on the Import page.":
        "Nada acompanhado tem peças ou uma cópia pronta registrada ainda. Use Coleção → Adicionar e corrigir, ou importe uma gravação na página Importar.",
    "Parts held":
        "Peças em posse",
    "Built":
        "Construídos",
    "Double-click a row to see what the set still needs, or click a heading to reorder the list.":
        "Clique duas vezes numa linha para ver o que falta no conjunto, ou num título para reordenar a lista.",
    "These numbers were read by an older version":
        "Esses números foram lidos por uma versão antiga",
    "Stack counts in particular: a fixed piece of tile artwork used to be read as a count on things that do not stack, so a Warframe can appear here four times over. Re-import the recording to replace them — nothing else needs doing.":
        "Especialmente as contagens de pilhas: um pedaço fixo da arte do bloco era lido como quantidade em coisas que não empilham, então um Warframe pode aparecer aqui 4 vezes. Importe a gravação de novo para substituí-los — nada mais precisa ser feito.",
    "sets complete":
        "conjuntos completos",
    "sets partial":
        "conjuntos parciais",
    "copies built":
        "cópias construídas",
    "items touched":
        "itens registrados",
    "Nothing recorded yet":
        "Nada registrado ainda",
    "The inventory only knows what you tell it. The game shows what is in your pockets and never what you have already built, so a part you spent looks the same as one you never had. There are two ways to fill it in:\n\n1. Add entries by hand under Collection → Add and correct — quick for a handful of items you already know you have or have built.\n\n2. Record a screen capture of your inventory and read it in on the Import page — the way to capture everything at once, including duplicates and quantities.\n\nAn empty list here is not a bug: it means nothing has been recorded, not that you own nothing.":
        "O inventário só sabe o que você conta a ele. O jogo mostra o que está no seu bolso e nunca o que você já construiu, então uma peça gasta parece igual a uma que você nunca teve. Há duas formas de preenchê-lo:\n\n1. Adicione entradas à mão em Coleção → Adicionar e corrigir — rápido para um punhado de itens que você já sabe que tem ou construiu.\n\n2. Grave a tela do seu inventário e leia a gravação na página Importar — o jeito de registrar tudo de uma vez, inclusive duplicatas e quantidades.\n\nUma lista vazia aqui não é um erro: significa que nada foi registrado, não que você não tem nada.",
    "Parts free to trade — extras worth ducats":
        "Peças livres para trocar — sobras que valem Ducats",
    "Duplicate built items — check before you sell":
        "Itens construídos repetidos — confira antes de vender",
    "No part is held beyond what its set needs.":
        "Nenhuma peça está em posse além do que o conjunto precisa.",
    "You have":
        "Você tem",
    "Kept back":
        "Reservado",
    "Spare":
        "Sobra",
    "Why":
        "Por quê",
    "Ducats each":
        "Ducats cada",
    "Sellable value":
        "Valor total",
    "No duplicate built items recorded yet.":
        "Nenhum item construído repetido registrado ainda.",
    "{name} (needs {needed}x)":
        "{name} (precisa de {needed}x)",
    "still needed for {names} — do not sell blindly":
        "ainda necessário para {names} — não venda às cegas",
    "not needed elsewhere — safe ducat fodder":
        "não é usado em outro lugar — pode virar Ducats sem medo",
    "Verdict":
        "Veredito",
    "Add or update an entry":
        "Adicionar ou atualizar uma entrada",
    "Name, e.g. {part} or {relic}": "Nome, ex.: {part} ou {relic}",
    "How many you hold in total, not how many to add":
        "Quantos você tem no total, não quantos adicionar",
    "How many you hold at this rank, not how many to add":
        "Quantos você tem neste nível, não quantos adicionar",
    "Save as:":
        "Salvar como:",
    "Choose...":
        "Escolher...",
    "Built item":
        "Item construído",
    "Type a part, a finished item or a relic; the form works out which. The number is the new total, not an addition: found a third Lith Q3 and holding two, enter 3. A count of 0 removes the entry. Built items are worth entering: the game cannot show you what you have already spent parts on. A relic without a refinement in brackets is taken as {intact} — write it as it reads on the tile, e.g. {relic}.":
        "Digite uma peça, um item pronto ou uma relíquia; o formulário identifica qual é. O número é o novo total, não um acréscimo: achou a terceira Lith Q3 e tinha duas, digite 3. Quantidade 0 remove a entrada. Vale a pena registrar itens construídos: o jogo não mostra no que você já gastou peças. Uma relíquia sem refinamento entre parênteses conta como {intact} — escreva como aparece no bloco, ex.: {relic}.",
    "Mastery":
        "Maestria",
    "Item, e.g. Rhino Prime":
        "Item, ex.: Rhino Prime",
    "Mastery is kept when an item is sold, so an import can set this but never take it back. Anything levelled and sold before the first scan has to be entered here.":
        "A maestria permanece quando um item é vendido, então uma importação pode marcá-la, mas nunca desmarcá-la. Tudo o que foi evoluído e vendido antes do primeiro escaneamento precisa ser informado aqui.",
    "Mastery for items you levelled and sold is imported from your Warframe profile — on the Import page.":
        "A maestria de itens que você evoluiu e vendeu é importada do seu perfil do Warframe — na página Importar.",
    "Recorded by source":
        "Registrado por origem",
    "Remove everything from this source":
        "Remover tudo desta origem",
    "Backup":
        "Backup",
    "Save a backup...":
        "Salvar backup...",
    "Restore from a backup...":
        "Restaurar de um backup...",
    "Save the inventory":
        "Salvar o inventário",
    "Backup (*.json);;All files (*)":
        "Backup (*.json);;Todos os arquivos (*)",
    "Could not write it: {error}":
        "Não foi possível gravar: {error}",
    "A backup written by this tool":
        "Um backup gravado por este programa",
    "at an unknown time":
        "em horário desconhecido",
    "Nothing was restored. {reason}":
        "Nada foi restaurado. {reason}",
    "No item called {name}.":
        "Nenhum item chamado {name}.",
    "{name} is now mastered.":
        "{name} agora está dominado.",
    "{name} is now not mastered.":
        "{name} agora não está dominado.",
    "{done} of {total} tracked items.":
        "{done} de {total} itens acompanhados.",
    ("kind", "part"):
        "peça",
    ("kind", "built item"):
        "item construído",
    ("kind", "relic"):
        "relíquia",
    "{name} is not counted: Forma, Kuva and the like are not inventory.":
        "{name} não é contado: Forma, Kuva e afins não fazem parte do inventário.",
    "Did you mean: {names}?":
        "Você quis dizer: {names}?",
    "Enter a name first.":
        "Primeiro digite um nome.",
    "{name} is both a part and a built item. Choose which one under Save as.":
        "{name} é tanto uma peça quanto um item construído. Escolha qual em Salvar como.",
    "Nothing called {name}.":
        "Nada chamado {name}.",
    "{label}: built x{count}":
        "{label}: construído x{count}",
    "On record: {label} ({kind}) — {held}. Save writes the number on the right, so use the arrow to add one.":
        "Registrado: {label} ({kind}) — {held}. Salvar grava o número à direita; use a seta para somar um.",
    "Removed":
        "Removido",
    "Nothing recorded yet.":
        "Nada registrado ainda.",
    "read from a recording":
        "lido de uma gravação",
    "from your Warframe profile":
        "do seu perfil do Warframe",
    "recorded after a relic run":
        "registrado após uma missão de relíquia",
    "entered by hand":
        "digitado à mão",
    "restored by an undo":
        "restaurado por um desfazer",
    "written by the self-test":
        "gravado pelo autoteste",
    "Spare parts — {total} ducats from {copies} part(s) of {kinds} kind(s)":
        "Peças sobrando — {total} Ducats, peças: {copies}, tipos: {kinds}",
    "{total} part(s) across {rows} kind(s) — {where}":
        "Peças: {total}, tipos: {rows} — {where}",
    "{total} built item(s) across {rows} kind(s) — {where}":
        "Itens construídos: {total}, tipos: {rows} — {where}",
    "{rows} item(s) marked as mastered, none held — {where}":
        "Itens marcados como dominados, nenhum em posse: {rows} — {where}",
    "Unticked readings are not written":
        "Leituras desmarcadas não são gravadas",
    "How many of these you actually have":
        "Quantos destes você realmente tem",
    "Wrong?":
        "Errado?",
    "Show the alternatives for this reading":
        "Mostrar as alternativas para esta leitura",
    "read \"{reading}\"":
        "lido “{reading}”",
    "What past imports wrote":
        "O que as importações anteriores gravaram",
    "Take this import back":
        "Desfazer esta importação",
    "Read as":
        "Lido como",
    "Was":
        "Antes",
    "Now":
        "Agora",
    "Change":
        "Mudança",
    "#{id}  ·  {time}  ·  {changed} change(s) of {rows}":
        "#{id}  ·  {time}  ·  mudanças: {changed} de {rows}",
    "(taken back)":
        "(desfeita)",
    "{tiles} tile(s) read, {questions} needed review. From {source}.":
        "Blocos lidos: {tiles}, a revisar: {questions}. Origem: {source}.",
    "Take import #{id} back?":
        "Desfazer a importação #{id}?",
    "Import taken back":
        "Importação desfeita",
    "read as \"{reading}\"":
        "lido como “{reading}”",
    "\"{reading}\"":
        "“{reading}”",
    "Ignore — this tile is not a second one":
        "Ignorar — este bloco não é um segundo exemplar",
    "Ignore — not a tracked item":
        "Ignorar — não é um item acompanhado",
    "Manual:":
        "Manual:",
    "a name — a relic may carry its refinement, e.g. {relic}":
        "um nome — relíquias podem ter refinamento, ex.: {relic}",
    "How many:":
        "Quantos:",
    "How many of this you actually have":
        "Quantos deste você realmente tem",
    "matches a known item":
        "corresponde a um item conhecido",
    "will be written as “{name}”":
        "será gravado como “{name}”",
    "no such name — did you mean “{name}”?":
        "não existe esse nome — você quis dizer “{name}”?",
    "no such name — this will not be written":
        "não existe esse nome — isto não será gravado",
    "Click to see where this came from":
        "Clique para ver de onde veio",
    "Click to see this tile full size":
        "Clique para ver este bloco em tamanho real",
    "Where this came from":
        "De onde isto veio",
    "Close  (Esc)":
        "Fechar  (Esc)",
    ("kind", "item"):
        "item",
    ("kind", "mastery"):
        "maestria",
    ("category", "warframe"):
        "Warframe",
    ("category", "primary"):
        "Primária",
    ("category", "secondary"):
        "Secundária",
    ("category", "melee"):
        "Corpo a Corpo",
    ("category", "archwing"):
        "Archwing",
    ("category", "archgun"):
        "Arch-Arma",
    ("category", "archmelee"):
        "Arch-Branca",
    ("category", "necramech"):
        "Necramech",
    ("category", "companion"):
        "Companheiro",
    ("category", "companion_weapon"):
        "Arma de Companheiro",
    ("category", "beast"):
        "Fera",
    ("category", "amp"):
        "Amp",
    ("category", "weapon"):
        "Arma",
    ("category", "special"):
        "Especial",
    ("category", "other"):
        "Outros",
    ("category", "component_only"):
        "só componente",
    ("category", "reward_other"):
        "outra recompensa",
    ("category", "unknown"):
        "desconhecido",
    "the {language} names of the game are not downloaded yet: update the game data, then read the recording again":
        "os nomes do jogo em {language} ainda não foram baixados: atualize os dados do jogo e leia a gravação de novo",
    "the {language} names of the things that are not tracked are missing: update the game data, or they may be read as tracked ones":
        "faltam os nomes em {language} das coisas que não são acompanhadas: atualize os dados do jogo, senão elas podem ser lidas como acompanhadas",
    "{file} is {width}x{height} pixels, more than the limit of {limit} ([inventory] max_image_pixels in the config).":
        "{file} tem {width}x{height} pixels, mais que o limite de {limit} ([inventory] max_image_pixels na configuração).",
    "{file} is too large: {error}":
        "{file} é grande demais: {error}",
    "column fit too weak (score {score}) — is this an inventory recording?":
        "ajuste de colunas fraco demais (pontuação {score}) — isto é uma gravação de inventário?",
    "too few populated rows to estimate the row pitch":
        "poucas linhas preenchidas para estimar o espaçamento das linhas",
    "row fit weak (score {score})":
        "ajuste de linhas fraco (pontuação {score})",
    ("scan stage", "re-reading names"):
        "relendo nomes",
    ("scan stage", "checking repeats"):
        "verificando repetidos",
    ("scan stage", "reading stack counts"):
        "lendo pilhas",
    ("scan stage", "reading"):
        "lendo",
    "cancelled":
        "cancelado",
    "{stage} {done}, estimating...":
        "{stage} {done}, estimando...",
    "{minutes}:{seconds} left":
        "faltam {minutes}:{seconds}",
    "{seconds}s left":
        "faltam {seconds}s",
    "{stage} {percent}  ({done}/{total}, {words} words, {left})":
        "{stage} {percent}  ({done}/{total}, palavras: {words}, {left})",
    "this tile's own name reads \"{own}\", which is longer than \"{page}\" — the picture says which":
        "o nome deste bloco é lido como “{own}”, mais longo que “{page}” — a imagem decide",
    "the tile reads as the blueprint of {name}, not the built item — the picture says which":
        "o bloco é lido como o diagrama de {name}, não o item construído — a imagem decide",
    "no rank was read under the name, so this may be the blueprint of {name} — the picture says which":
        "nenhum nível foi lido abaixo do nome, então pode ser o diagrama de {name} — a imagem decide",
    "this tile's own name reads \"{own}\", the page pass read \"{page}\" — the picture says which":
        "o nome deste bloco é lido como “{own}”, a leitura da página deu “{page}” — a imagem decide",
    "the stack count read differently in different frames ({counts}) — {value} is what most of them said":
        "a contagem da pilha foi lida de formas diferentes em quadros diferentes ({counts}) — a maioria disse {value}",
    "{name} has a Prime version, and a reading that lost the word would look exactly like this":
        "{name} tem uma versão Prime, e uma leitura que perdeu a palavra ficaria exatamente assim",
    "the reading does not clearly carry the word {word}":
        "a leitura não traz claramente a palavra {word}",
    "folder: {videos} recording(s) and {pictures} screenshot(s)":
        "pasta: gravações: {videos}, capturas de tela: {pictures}",
    ("scan stage", "sampling"):
        "amostrando",
    "cancelled after {frames} frames — the partial result is still usable":
        "cancelado após {frames} quadros — o resultado parcial ainda serve",
    "this import shows the tab {tab}, which lists the whole inventory: record one tab at a time instead":
        "esta importação mostra a aba {tab}, que lista o inventário inteiro: grave uma aba por vez",
    "tile grid remembered from an earlier scan: {rows}px rows, {columns}px columns":
        "grade de blocos lembrada de um escaneamento anterior: linhas de {rows}px, colunas de {columns}px",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s) (spread {spread}px)":
        "grade de blocos medida na imagem: linhas de {rows}px, colunas de {columns}px, a partir de {frames} quadro(s) (variação {spread}px)",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s)":
        "grade de blocos medida na imagem: linhas de {rows}px, colunas de {columns}px, a partir de {frames} quadro(s)",
    ("scan stage", "sweeping the grid"):
        "varrendo a grade",

    # -- collection, ducats, rivens, trading, item window, market -----------
    "Everything recorded: what is held, what each set needs, and what drops it.":
        "Tudo o que está registrado: o que você tem, o que cada conjunto precisa e o que o solta.",
    "Items":
        "Itens",
    "Relics":
        "Relíquias",
    "Everything you can hand to the kiosk without costing a set a piece. Checked against every recipe first.":
        "Tudo o que você pode entregar no quiosque sem tirar uma peça de nenhum conjunto. Conferido antes em todas as receitas.",
    "{item} (needs {count}x)":
        "{item} (precisa de {count}x)",
    "{ducats} in spare parts":
        "{ducats} em peças sobrando",
    "{ducats} in mastered sets":
        "{ducats} em conjuntos dominados",
    "Nothing spare on the shelf.":
        "Nada sobrando no estoque.",
    "{ducats} of those ducats sit in pieces that also form whole mastered sets below. Trade the parts or sell the set — not both, so they count once here.":
        "{ducats} desses Ducats estão em peças que também formam conjuntos dominados inteiros abaixo. Troque as peças ou venda o conjunto — não os dois, por isso contam uma vez só aqui.",
    "Copies a set no longer has a claim on. A recipe holds its count back while the set is still worth building; once its mastery is banked, the whole holding is surplus — unless the item is itself a piece of something not yet mastered, which keeps its own pieces on the shelf.":
        "Cópias que nenhum conjunto precisa mais. A receita segura a quantidade dela enquanto ainda vale construir o conjunto; com a maestria garantida, tudo sobra — a menos que o item seja ele mesmo uma peça de algo ainda não dominado, que mantém as próprias peças no estoque.",
    "Spare part":
        "Peça sobrando",
    "Each":
        "Cada",
    "Total":
        "Total",
    "Click a part to see its set, a heading to reorder, or the last column once it has left the shelf":
        "Clique numa peça para ver o conjunto, num título para reordenar ou na última coluna quando ela sair do estoque",
    "{held} held, {kept} kept back for the recipe":
        "{held} em posse, {kept} reservadas para a receita",
    "The set is complete and mastered — it is offered whole further down as well, and it is worth more to a player than to the kiosk":
        "O conjunto está completo e dominado — também é oferecido inteiro mais abaixo, e vale mais para um jogador do que no quiosque",
    "Its set is built, and a built item is not traded, so nothing is kept back. Mastery comes from levelling the one you built.":
        "O conjunto está construído, e item construído não é negociado, então nada fica reservado. A maestria vem de evoluir o que você construiu.",
    "Its set is mastered, so nothing is kept back. Check you will not want to build one for its own sake.":
        "O conjunto está dominado, então nada fica reservado. Confira se não vai querer construir um só por gosto.",
    "No mastered set is sitting complete on the shelf.":
        "Nenhum conjunto dominado está completo no estoque.",
    "Click a set to see it, a heading to reorder, or the last column once it has left the shelf":
        "Clique num conjunto para vê-lo, num título para reordenar ou na última coluna quando ele sair do estoque",
    "Built more than once — {count}":
        "Construídos mais de uma vez — {count}",
    "Finished items you hold several of. Whether one is spare depends on what else eats it, which is the column on the right.":
        "Itens prontos que você tem repetidos. Se um sobra depende do que mais o consome, que é a coluna à direita.",
    "Click an item to see it, a heading to reorder, or the last column once one has left the shelf":
        "Clique num item para vê-lo, num título para reordenar ou na última coluna quando um sair do estoque",
    "Nothing is kept back: its set is already built, and a built item is not traded. Building another would earn no mastery.":
        "Nada fica reservado: o conjunto já está construído, e item construído não é negociado. Construir outro não daria maestria.",
    "Nothing is kept back: its set is already mastered, so the recipe has no further claim. Building one again would mean farming the pieces afresh.":
        "Nada fica reservado: o conjunto já está dominado, então a receita não precisa de mais nada. Construir outro exigiria farmar as peças de novo.",
    "Nothing is kept back — this is the whole holding.":
        "Nada fica reservado — isto é tudo o que você tem.",
    "It’s gone":
        "Saiu",
    "Gone?":
        "Saiu?",
    "Careful: {names} is built out of this. Selling one may cost you that set.":
        "Cuidado: {names} é construído com isto. Vender um pode custar esse conjunto.",
    "Mastery is kept.":
        "A maestria permanece.",
    "No pieces of this set are recorded, so there is nothing to take off the shelf.":
        "Nenhuma peça deste conjunto está registrada, então não há nada a tirar do estoque.",
    "These come off the shelf:\n\n{listing}\n\nMastery is kept — the points were banked at rank 30.":
        "Estes saem do estoque:\n\n{listing}\n\nA maestria permanece — os pontos foram garantidos no nível 30.",
    "(bid {price}p)":
        "(oferta {price}p)",
    "Search items...":
        "Buscar itens...",
    "Mastered":
        "Dominado",
    "Not mastered":
        "Não dominado",
    "Select an item to see its set composition, ducat values and which relics drop each piece.":
        "Selecione um item para ver a composição do conjunto, os valores em Ducats e quais relíquias soltam cada peça.",
    "{name}   built":
        "{name}   construído",
    "No matches.":
        "Nenhum resultado.",
    "No set pieces recorded for this item — it may be built from a blueprint and raw materials only.":
        "Nenhuma peça de conjunto registrada para este item — talvez seja construído só com um diagrama e matérias-primas.",
    "Needed":
        "Necessário",
    "{held}  (need {count} more)":
        "{held}  (faltam {count})",
    "Relics dropping {name}":
        "Relíquias que soltam {name}",
    "No relic data.":
        "Sem dados de relíquias.",
    "{relic}   ·   you hold {held}":
        "{relic}   ·   você tem {held}",
    "{relic}   ·   none held":
        "{relic}   ·   nenhuma em posse",
    "Search relics, e.g. Axi H3...":
        "Buscar relíquias, ex.: Axi H3...",
    "Select a relic to see what it drops and whether it is vaulted.":
        "Selecione uma relíquia para ver o que ela solta e se está no cofre.",
    "(vaulted)":
        "(no cofre)",
    "({count} different relics share this name)":
        "({count} relíquias diferentes têm este nome)",
    "VAULTED":
        "NO COFRE",
    "{share} of sources vaulted":
        "{share} das fontes no cofre",
    "Library":
        "Biblioteca",
    "What rivens for a weapon actually trade for — DE's weekly numbers for PC, real trades rather than listings. The roll dominates any single price; these are ballpark figures.":
        "Por quanto os Rivens de uma arma são realmente negociados — os números semanais da DE para PC, vendas reais e não anúncios. O roll domina qualquer preço isolado; são valores aproximados.",
    "This week could not be fetched: {error}":
        "Não foi possível buscar esta semana: {error}",
    "The week's riven prices could not be fetched: {error}\n\nThe next attempt happens on the next program start. The data changes once a week, so nothing is missed by waiting.":
        "Não foi possível buscar os preços de Riven da semana: {error}\n\nA próxima tentativa acontece na próxima vez que o programa iniciar. Os dados mudam uma vez por semana, então nada se perde esperando.",
    "Reading the week…":
        "Lendo a semana…",
    "No data yet — the first successful weekly fetch fills this page.":
        "Ainda sem dados — a primeira busca semanal bem-sucedida preenche esta página.",
    "Weapons":
        "Armas",
    "The stored weeks hold no weapon rows.":
        "As semanas guardadas não têm linhas de armas.",
    "Filter by weapon name":
        "Filtrar por nome da arma",
    "Every type":
        "Todos os tipos",
    "Weapon":
        "Arma",
    "Type":
        "Tipo",
    "Median unrolled":
        "Mediana sem roll",
    "Median rolled":
        "Mediana com roll",
    "Max rolled":
        "Máx. com roll",
    "Trades":
        "Vendas",
    "Click a weapon for its week-by-week history, or a heading to reorder the list":
        "Clique numa arma para ver o histórico semana a semana, ou num título para reordenar a lista",
    "Faint rows have two trades or fewer on record — a rumour, not a price. Trades reads week / all stored weeks.":
        "Linhas esmaecidas têm 2 vendas ou menos registradas — um boato, não um preço. “Vendas” mostra: semana / todas as semanas guardadas.",
    "Weapons — {shown} of {total}":
        "Armas — {shown} de {total}",
    "Weapons — {total}":
        "Armas — {total}",
    "Veiled":
        "Oculto",
    "What an unopened riven of each type went for this week — the baseline under every unveiled number above.":
        "Por quanto saiu um Riven fechado de cada tipo nesta semana — o piso de todos os números revelados acima.",
    "Avg":
        "Média",
    "Median":
        "Mediana",
    "Min–Max":
        "Mín.–Máx.",
    "{type} riven  ·  history grows locally — a week the tool never saw stays a gap":
        "Riven {type}  ·  o histórico cresce localmente — uma semana que o programa não viu fica como lacuna",
    "Week":
        "Semana",
    "Trades unrolled":
        "Vendas sem roll",
    "Avg rolled":
        "Média com roll",
    "Min–Max rolled":
        "Mín.–Máx. com roll",
    "Stddev rolled":
        "Desvio com roll",
    "Trades rolled":
        "Vendas com roll",
    "Jan":
        "jan.",
    "Feb":
        "fev.",
    "Mar":
        "mar.",
    "Apr":
        "abr.",
    ("month", "May"):
        "mai.",
    "Jun":
        "jun.",
    "Jul":
        "jul.",
    "Aug":
        "ago.",
    "Sep":
        "set.",
    "Oct":
        "out.",
    "Nov":
        "nov.",
    "Dec":
        "dez.",
    "{month} {day}":
        "{day} de {month}",
    "Prime sets you are missing parts of, as a message for the trading chat.":
        "Conjuntos Prime dos quais faltam peças, como mensagem para o chat de trocas.",
    "Prime parts no set of yours needs, as a message for the trading chat.":
        "Peças Prime que nenhum conjunto seu precisa, como mensagem para o chat de trocas.",
    "Sets missing at most":
        "Conjuntos com no máximo",
    "parts (0 = no limit)":
        "peças faltando (0 = sem limite)",
    "Cheapest seller asks at most":
        "Vendedor mais barato pede no máximo",
    "platinum (0 = no limit)":
        "Platina (0 = sem limite)",
    "Only sets I have not mastered":
        "Só conjuntos não dominados",
    "Vaulted only":
        "Só no cofre",
    "Include parts without a price":
        "Incluir peças sem preço",
    "Trade for":
        "Trocar por",
    "Message":
        "Mensagem",
    "Copy message":
        "Copiar mensagem",
    "Save as CSV...":
        "Salvar como CSV...",
    "Save as HTML...":
        "Salvar como HTML...",
    "Open in browser":
        "Abrir no navegador",
    "Save as CSV opens in a spreadsheet; Save as HTML makes a page to look at, print or send. Open in browser writes that page to {path}, replacing it each time.":
        "“Salvar como CSV” abre numa planilha; “Salvar como HTML” cria uma página para ver, imprimir ou enviar. “Abrir no navegador” grava essa página em {path}, substituindo-a a cada vez.",
    "Could not save the setting: {error}":
        "Não foi possível salvar a opção: {error}",
    "Stock last changed: {stock}. Mastery last imported: {mastery}. Import first if either is old.":
        "Estoque alterado pela última vez: {stock}. Maestria importada pela última vez: {mastery}. Importe antes se algum estiver velho.",
    "never recorded":
        "nunca registrado",
    "not recorded yet":
        "ainda não registrada",
    "Got one":
        "Consegui uma",
    "No part matches the filters.":
        "Nenhuma peça corresponde aos filtros.",
    "Count":
        "Qtd.",
    "Needs":
        "Precisa de",
    "Got it?":
        "Conseguiu?",
    "Nothing to copy: no part matches the filters.":
        "Nada a copiar: nenhuma peça corresponde aos filtros.",
    "Click an item to see its set, a heading to reorder, or the last column once it is booked":
        "Clique num item para ver o conjunto, num título para reordenar ou na última coluna depois de registrado",
    "{price}p · {age}":
        "{price}p · {age}",
    "Could not write {path}: {error}":
        "Não foi possível gravar {path}: {error}",
    "Save the list as CSV":
        "Salvar a lista como CSV",
    "CSV (*.csv);;All files (*)":
        "CSV (*.csv);;Todos os arquivos (*)",
    "Save the list as a web page":
        "Salvar a lista como página web",
    "Web page (*.html);;All files (*)":
        "Página web (*.html);;Todos os arquivos (*)",
    "Saved the page to {path}.":
        "Página salva em {path}.",
    "Opened {path}":
        "{path} aberto",
    "Copied ({count} characters). Paste it into the chat.":
        "Copiado ({count} caracteres). Cole no chat.",
    "Copied":
        "Copiado",
    "{date} ({age})":
        "{date} ({age})",
    "Piece":
        "Peça",
    "needs {pieces}":
        "precisa de {pieces}",
    "{need}   (+{count} spare)":
        "{need}   (+{count} sobrando)",
    "Every piece is here — this set can be built.":
        "Todas as peças estão aqui — este conjunto pode ser construído.",
    "Relics that drop the missing pieces. \"Held\" counts what is in your inventory, at the refinement it is stored at — a relic you own is a relic you can open whether or not it still drops.":
        "Relíquias que soltam as peças que faltam. “Em posse” conta o que está no seu inventário, no refinamento em que está guardado — uma relíquia sua pode ser aberta, caia ela ainda ou não.",
    "Double-click a relic to see everything it drops":
        "Clique duas vezes numa relíquia para ver tudo o que ela solta",
    "{held} of {total} pieces held":
        "{held} de {total} peças em posse",
    "built x{count}":
        "construído x{count}",
    "{count} (1 kept)":
        "{count} (1 guardado)",
    "0 (1 to keep)":
        "0 (1 a guardar)",
    ("list", "and"):
        "e",
    "Keep one {item} for myself, not for crafting {parents}":
        "Guardar 1x {item} para mim, não para construir {parents}",
    "With the box ticked the tool counts one {item} more than {parents} needs, and holds that many sets of pieces back.":
        "Com a caixa marcada, o programa conta 1x {item} a mais do que {parents} precisa e reserva o mesmo número de jogos de peças.",
    "Keep one {item} for myself, not for crafting the items built from it":
        "Guardar 1x {item} para mim, não para construir os itens feitos com ele",
    "With the box ticked the tool counts one {item} more than the items built from it needs, and holds that many sets of pieces back.":
        "Com a caixa marcada, o programa conta 1x {item} a mais do que os itens feitos com ele precisam e reserva o mesmo número de jogos de peças.",
    "No price here is newer than {age}.":
        "Nenhum preço aqui tem menos de {age}.",
    "Refreshing is paused: warframe.market refused a request less than {age} ago.":
        "Atualização pausada: o warframe.market recusou um pedido há menos de {age}.",
    "{count} request(s) at two a second — about {seconds} second(s).":
        "Pedidos: {count}, 2 por segundo — cerca de {seconds} s.",
    "Look up platinum prices ({count})":
        "Consultar preços em Platina ({count})",
    "Platinum prices are current":
        "Preços em Platina atualizados",
    "{cost} Prices fetched in the last {age} are not asked again, except {count} that an older version of the tracker stored.":
        "{cost} Preços buscados há menos de {age} não são pedidos de novo, exceto os que uma versão antiga do programa guardou ({count}).",
    "{cost} Prices fetched in the last {age} are not asked again.":
        "{cost} Preços buscados há menos de {age} não são pedidos de novo.",
    "Refresh all prices ({count})":
        "Atualizar todos os preços ({count})",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone, except {count} that an older version of the tracker stored.":
        "{cost} Pede de novo mesmo que um preço valha como atual por {age}; um verificado há menos de {recent} fica como está, exceto os que uma versão antiga do programa guardou ({count}).",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone.":
        "{cost} Pede de novo mesmo que um preço valha como atual por {age}; um verificado há menos de {recent} fica como está.",
    "Every price here was checked less than {age} ago.":
        "Todos os preços aqui foram verificados há menos de {age}.",
    "Nothing here is traded on warframe.market.":
        "Nada aqui é negociado no warframe.market.",
    "Stopped: warframe.market refused a request in the meantime.":
        "Parado: o warframe.market recusou um pedido nesse meio-tempo.",
    "Fetching the market's item list…":
        "Buscando a lista de itens do mercado…",
    "Asking warframe.market… {done} of {total}":
        "Consultando o warframe.market… {done} de {total}",
    "No refresh for {age}.":
        "Sem atualização por {age}.",
    "warframe.market has not been asked yet.":
        "O warframe.market ainda não foi consultado.",
    "Prices from warframe.market, checked {dates}.":
        "Preços do warframe.market, verificados {dates}.",
    "the index is larger than {count} bytes":
        "o índice é maior que {count} bytes",
    "warframe.market is rate-limiting this connection ({code}).":
        "o warframe.market está limitando esta conexão ({code}).",
    "warframe.market refused the request ({code}).":
        "o warframe.market recusou o pedido ({code}).",
    "warframe.market answered {code}":
        "o warframe.market respondeu {code}",
    "warframe.market sent something that is not JSON":
        "o warframe.market enviou algo que não é JSON",
    "the item list came back empty":
        "a lista de itens veio vazia",
    "nothing in warframe.market's item list matches the stored game data":
        "nada na lista de itens do warframe.market corresponde aos dados do jogo guardados",
    ("dative", "{count} days"):
        "{count} dias",
    "{count} days":
        "{count} dias",
    "the riven file did not parse: {error}":
        "o arquivo de Riven não pôde ser interpretado: {error}",
    "no sources.riven_prices_url is configured":
        "nenhum sources.riven_prices_url está configurado",
    "the riven file parsed to {count} rows where a week has ~800 — refusing to store it":
        "o arquivo de Riven resultou em {count} linhas onde uma semana tem ~800 — não será guardado",
    "the riven file is not readable text: {error}":
        "o arquivo de Riven não é um texto legível: {error}",
    "{first} to {last}":
        "{first} a {last}",
    "Companions":
        "Companheiros",
    "Companion Weapons":
        "Armas de Companheiro",
    "Arch-Gun":
        "Arch-Arma",
    "Parts (same ducat value)":
        "Peças (mesmo valor em Ducats)",
    "Platinum":
        "Platina",
    "Parts or platinum":
        "Peças ou Platina",
    "{days} d ago":
        "há {days} d",
    "needs {n}x {item}":
        "precisa de {n}x {item}",
    "{path} is not a folder of your own that only you can open":
        "{path} não é uma pasta sua que só você pode abrir",
    # -- words for a first-time user, window sizes -----------------------------
    '{parts} parts and {items} built items read from a recording, last import {when}':
        '{parts} peças e {items} itens construídos lidos de uma gravação, última importação {when}',
    'Deleted {holdings}, and {imports} import(s) from the history.\n\n{where}\n\nThe tracker starts again now.':
        'Excluído: {holdings}; importações do histórico: {imports}.\n\n{where}\n\nO programa vai reiniciar agora.',
    'Saved {holdings} and {dismissed} dismissed reading(s) to {path}.':
        'Salvo em {path}. {holdings}; leituras descartadas: {dismissed}.',
    'Recorded now: {holdings}.':
        'Registrado agora: {holdings}.',
    'In the backup: {holdings}, written {time}.':
        'No backup: {holdings}, gravado em {time}.',
    'Restored {holdings} and {dismissed} dismissed reading(s).':
        'Restaurado: {holdings}; leituras descartadas: {dismissed}.',
    'Remove everything listed as {where}?':
        'Remover tudo o que consta como {where}?',
    'Removed {holdings}.':
        'Removido: {holdings}.',
    '{total} part(s) across {rows} kind(s)':
        'Peças: {total}, tipos: {rows}',
    '{total} built item(s) across {rows} kind(s)':
        'Itens construídos: {total}, tipos: {rows}',
    '{total} relic(s) across {rows} kind(s)':
        'Relíquias: {total}, tipos: {rows}',
    '{rows} item(s) marked as mastered':
        'Itens marcados como dominados: {rows}',
    '{total} relic(s) across {rows} kind(s) — {where}':
        'Relíquias: {total}, tipos: {rows} — {where}',
    'the inventory has been deleted since':
        'o inventário foi excluído depois disso',
    'The reading failed: {detail}':
        'A leitura falhou: {detail}',
    '"Read the names" recognised no name in these regions.':
        '“Ler os nomes” não reconheceu nenhum nome nessas áreas.',
    'Nothing was recognised':
        'Nada foi reconhecido',
    'No weapon matches the filter.':
        'Nenhuma arma corresponde ao filtro.',
    'Warframe probably uses this key itself. A key the game leaves alone, such as a function key, is safer.':
        'O Warframe provavelmente usa essa tecla. Uma tecla que o jogo não usa, como uma tecla de função, é mais segura.',
    'parts with ducats':
        'peças com Ducats',
    'set pieces':
        'peças de conjunto',
    'rewards not matched':
        'recompensas não associadas',
    'look-alike names':
        'nomes parecidos',
    "names in the game's language":
        'nomes no idioma do jogo',
    'relics the page lists as dropping':
        'relíquias que caem segundo a página',
    'relic names known':
        'nomes de relíquia conhecidos',
    'names available':
        'nomes disponíveis',
    'could not reach {host}; check your internet connection':
        'não foi possível acessar {host}; verifique sua conexão com a internet',
    'could not reach the server; check your internet connection':
        'não foi possível acessar o servidor; verifique sua conexão com a internet',
    'something went wrong inside the tracker; the log file says more':
        'algo deu errado dentro do programa; o arquivo de log tem mais detalhes',
    'create a report: Settings, tab Rewards':
        'crie um relatório: Opções, aba Recompensas',
    '{key} is not a known key name':
        '{key} não é um nome de tecla conhecido',
    'does not load ({hint})':
        'não carrega ({hint})',
    'Building the item list from {count} downloaded file(s)…':
        'Montando a lista de itens a partir de {count} arquivo(s) baixado(s)…',
    'Item list built — {total} name(s) to match against. Vault status is not in it; Setup fetches that.':
        'Lista de itens montada — {total} nome(s) para comparar. O status do Cofre não está nela; a Configuração o busca.',
    'No game data yet — open Setup and press Download game data.':
        'Ainda não há dados do jogo — abra a página Configuração e clique em “Baixar dados do jogo”.',
    'Could not build the item list: {message} — open Setup and press Download game data.':
        'Não foi possível montar a lista de itens: {message} — abra a página Configuração e clique em “Baixar dados do jogo”.',
    'Remove these lines and use the measured values?':
        'Remover estas linhas e usar os valores medidos?',
    'Wrong picture?':
        'Imagem errada?',
    'The kiosk pays {ducats} ducats. You have {held} now and {after} afterwards. {fate}':
        'O quiosque paga {ducats} Ducats. Você tem {held} agora e ficará com {after}. {fate}',
    'You have {held} now and {after} afterwards. Mastery is kept.':
        'Você tem {held} agora e ficará com {after}. A maestria permanece.',
    'Every piece held and the mastery already banked. Building these earns no points, so the pieces are worth more at the kiosk than in the foundry — and the whole set is worth more to another player than to the kiosk.':
        'Todas as peças em posse e a maestria já garantida. Construir não dá pontos, então as peças valem mais no quiosque que na forja — e o conjunto inteiro vale mais para outro jogador que no quiosque.',
    'Marked as gone: {count} × {name}. You now have {after}.':
        'Marcado como saído: {count} × {name}. Agora você tem {after}.',
    'Marked as gone: 1 {name} set.':
        'Marcado como saído: 1 conjunto {name}.',
    'Mark as gone?':
        'Marcar como saído?',
    'Mark 1 built {name} as gone?':
        'Marcar 1 {name} construído como saído?',
    'Mark set as gone?':
        'Marcar conjunto como saído?',
    'Mark 1 {name} set as gone?':
        'Marcar 1 conjunto {name} como saído?',
    'The first figure is the lowest asking price; "bid" is the highest offer of a buyer.':
        'O primeiro número é o menor preço pedido; “oferta” é a maior oferta de um comprador.',
    'No open fissure matches the buttons above.':
        'Nenhuma fenda aberta corresponde aos botões acima.',
    'No relic of yours is of the era you picked.':
        'Nenhuma relíquia sua é da Era escolhida.',
    'No relics are recorded yet. Record your relics on the Import page, or add them under Collection → Add and correct.':
        'Nenhuma relíquia registrada ainda. Registre suas relíquias na página Importar, ou adicione-as em Coleção → Adicionar e corrigir.',
    'None of your relics drops a part you are missing.':
        'Nenhuma das suas relíquias solta uma peça que falta para você.',
    'The letter and the number after a part: how rare it is in this relic, and the chance to get it from one opening.':
        'A letra e o número depois de uma peça: quão rara ela é nesta relíquia e a chance de consegui-la em uma abertura.',
    'No game data yet. Every tile would match nothing and the review would come back empty — open Setup and press Download game data first. It reuses what is already downloaded.':
        'Ainda não há dados do jogo. Nenhum bloco corresponderia a nada e a revisão voltaria vazia — abra a página Configuração e clique em “Baixar dados do jogo” primeiro. O que já foi baixado é reaproveitado.',
    'Whole inventory recorded':
        'Inventário inteiro gravado',
    'This import shows the tab {tab}, which lists your whole inventory. The tool does not track most of what is on it, and the review will ask you many questions. Better record one tab at a time: the first step on this page lists them.\n\nReview it anyway?':
        'Esta importação mostra a aba {tab}, que lista todo o seu inventário. O programa não acompanha a maior parte dela, e a revisão fará muitas perguntas. É melhor gravar uma aba por vez: o primeiro passo desta página as lista.\n\nRevisar mesmo assim?',
    'Discard the scan?':
        'Descartar o escaneamento?',
    'There is nothing to match tiles against yet — open Setup and press Download game data first.':
        'Ainda não há com o que comparar os blocos — abra a página Configuração e clique em “Baixar dados do jogo” primeiro.',
    'No game data yet':
        'Ainda sem dados do jogo',
    'There is no game data yet, so no tile could match anything — open Setup, press Download game data, and scan again.':
        'Ainda não há dados do jogo, então nenhum bloco podia corresponder a nada — abra a página Configuração, clique em “Baixar dados do jogo” e escaneie de novo.',
    'No inventory was found in this recording. Record one tab of the inventory per recording or screenshot, as the guide says under "Record your inventory".':
        'Nenhum inventário foi encontrado nesta gravação. Grave uma aba do inventário por gravação ou captura de tela, como o guia explica em “Record your inventory”.',
    'Continue without them?':
        'Continuar sem elas?',
    'Mark as not mastered':
        'Marcar como não dominado',
    'Restore this backup?':
        'Restaurar este backup?',
    'Replace what is recorded with the backup?':
        'Substituir o que está registrado pelo backup?',
    '{label}: removed':
        '{label}: removido',
    'Remove this source?':
        'Remover esta origem?',
    'Mastery cannot be re-scanned, so save a backup first if you are unsure.':
        'A maestria não pode ser escaneada de novo, então salve um backup antes se tiver dúvida.',
    'No relics yet. Use the Import page.':
        'Ainda não há relíquias. Use a página Importar.',
    'No game data yet. Open Setup.':
        'Ainda não há dados do jogo. Abra a página Configuração.',
    'Drawings over the game window. Mouse clicks go through them to the game, and nothing is sent to it. While the reward overlay is up, the tool looks at the heading of the reward screen to know when to take it away, and at your left clicks if it counts your pick.':
        'Desenhos sobre a janela do jogo. Os cliques do mouse passam por eles até o jogo, e nada é enviado a ele. Enquanto o overlay de recompensas está visível, o programa observa o título da tela de recompensas para saber quando retirá-lo, e os seus cliques esquerdos, caso conte sua escolha.',
    "All back to the theme's colours":
        'Todas de volta às cores do tema',
    "Back to the theme's colour":
        'Voltar à cor do tema',
    'No piece matches the filter and the buttons above.':
        'Nenhuma peça corresponde ao filtro e aos botões acima.',
    'Every piece held and the mastery still owed. Building these is the shortest way to move the number at the top of the page.':
        'Todas as peças em posse e a maestria ainda pendente. Construir estes é o caminho mais curto para subir o número no topo da página.',
    'Marked as built: 1 {name}. The parts it took came off your inventory.':
        'Marcado como construído: 1 {name}. As peças usadas saíram do seu inventário.',
    'Mark as built?':
        'Marcar como construído?',
    'Mark 1 {name} as built?':
        'Marcar 1 {name} como construído?',
    'game window name {window_class}   ·   hotkey {hotkey}':
        'nome da janela do jogo {window_class}   ·   tecla de atalho {hotkey}',
    'not found — nothing matches {window_class}. "Detect..." (Settings, tab Capture) lists what is open.':
        'não encontrada — nada corresponde a {window_class}. “Detectar...” (Opções, aba Captura) lista o que está aberto.',
    'Press the hotkey on a reward screen and the tool switches to this page, with the four options ranked. Its window does not come to the front by itself.':
        'Aperte a tecla de atalho numa tela de recompensas e o programa muda para esta página, com as 4 opções ordenadas. A janela dele não vem para a frente sozinha.',
    'Key name, e.g. F8':
        'Nome da tecla, ex.: F8',
    'Game window name':
        'Nome da janela do jogo',
    'Move pictures to the trash after':
        'Mover imagens para a lixeira após',
    'No window name':
        'Sem nome de janela',
    'Written to {path}.\nThe hotkey and the window name are in use from now on; no restart is needed.':
        'Gravado em {path}.\nA tecla de atalho e o nome da janela já estão valendo; não é preciso reiniciar.',
    '"{key}" is not a key name the tool knows (it wants names such as F8, PAUSE or BACKSLASH). Use "Choose a key..." and press the key instead.':
        '“{key}” não é um nome de tecla que o programa conheça (ele espera nomes como F8, PAUSE ou BACKSLASH). Use “Escolher tecla...” e aperte a tecla.',
    'Game window name is empty, so nothing was saved. It is the name the desktop knows the game\'s window by, and without it no screen can be read. With Warframe running, "Detect..." lists the open windows: double-click the game\'s.':
        'O nome da janela do jogo está vazio, então nada foi salvo. É o nome pelo qual a área de trabalho conhece a janela do jogo, e sem ele nenhuma tela pode ser lida. Com o Warframe aberto, “Detectar...” lista as janelas abertas: clique duas vezes na do jogo.',
    'Delete your inventory now?':
        'Excluir seu inventário agora?',
    'Delete everything now?':
        'Excluir tudo agora?',
    'Restart now?':
        'Reiniciar agora?',
    'Something is missing: {detail}. "Create report" (Settings, tab Rewards) lists every part.':
        'Falta alguma coisa: {detail}. “Criar relatório” (Opções, aba Recompensas) lista cada parte.',
    'Choose file...':
        'Escolher arquivo...',
    'There is no X display, so the game window cannot be looked for. Warframe runs through XWayland on a Wayland desktop; if this stays, "Create report" (Settings, tab Rewards) tells more.':
        'Não há display X, então não dá para procurar a janela do jogo. O Warframe roda pelo XWayland numa área de trabalho Wayland; se isto continuar, “Criar relatório” (Opções, aba Recompensas) diz mais.',
    'No keyboard device can be read, although the "input" group is active. Is a keyboard connected? "Create report" (Settings, tab Rewards) lists what the tool sees.':
        'Nenhum teclado pode ser lido, embora o grupo “input” esteja ativo. Há um teclado conectado? “Criar relatório” (Opções, aba Recompensas) lista o que o programa vê.',
    'The message and the web page are written in English, because other players read them.':
        'A mensagem e a página da web são escritas em inglês, porque outros jogadores as leem.',
    'Booked: 1 × {name}. You now have {count}.':
        'Lançado: 1 × {name}. Agora você tem {count}.',
    'Undone. You have {count} × {name} again.':
        'Desfeito. Você tem {count} × {name} de novo.',
    'You are not missing a part of any Prime set.':
        'Não falta para você nenhuma peça de conjunto Prime.',
    'No spare Prime part: every part you hold is still needed by a set of yours.':
        'Nenhuma peça Prime sobrando: todas as suas peças ainda são necessárias para algum conjunto seu.',
    'Nothing was undone: the number of {name} has changed since.':
        'Nada foi desfeito: a quantidade de {name} mudou desde então.',
    'You have {held} now and {after} afterwards.':
        'Você tem {held} agora e ficará com {after}.',
    'Mark 1 {name} as gone?':
        'Marcar 1 {name} como saído?',
    'Adds 1 of this part to your stock; Undo above takes it back.':
        'Adiciona 1 desta peça ao seu estoque; “Desfazer” acima reverte.',
    'Undo':
        'Desfazer',
    'Takes this one booking back':
        'Desfaz só este lançamento',
    'Nothing to show yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.':
        'Nada para mostrar ainda: os dados do jogo não foram baixados. Abra a página Configuração (embaixo à esquerda) e clique em “Baixar dados do jogo”.',
    'Nothing to show yet: no inventory is recorded. Record it on the Import page, or add items by hand under Collection → Add and correct.':
        'Nada para mostrar ainda: nenhum inventário registrado. Registre-o na página Importar, ou adicione itens à mão em Coleção → Adicionar e corrigir.',
    'Take import back?':
        'Desfazer importação?',
    'Choose a key...':
        'Escolher tecla...',
    'The lookup failed: {error}':
        'A consulta falhou: {error}',
    'Next automatic run: within {minutes} minutes if pictures are missing, and after the next import':
        'Próxima execução automática: em até {minutes} minutos, se faltarem imagens, e após a próxima importação',
    'Marks everything this account has ever levelled to its rank cap, including items levelled and sold long ago. A scan cannot see those — nothing about them is on screen. With your account id in and the switch below on, the tool fetches your profile by itself, once a day.':
        'Marca tudo o que esta conta já levou ao nível máximo, inclusive itens evoluídos e vendidos há muito tempo. Um escaneamento não os vê — nada sobre eles está na tela. Com o ID da conta preenchido e a chave abaixo ligada, o programa busca seu perfil sozinho, uma vez por dia.',
    'Next automatic fetch: within {minutes} minutes':
        'Próxima busca automática: em até {minutes} minutos',
    'This relic is not in the game data.':
        'Esta relíquia não está nos dados do jogo.',
    ('riven', 'Rifle'):
        'Rifle',
    ('riven', 'Shotgun'):
        'Escopeta',
    ('riven', 'Pistol'):
        'Pistola',
    ('riven', 'Melee'):
        'Corpo a Corpo',
    ('riven', 'Archgun'):
        'Arch-Arma',
    ('riven', 'Companion Weapon'):
        'Arma do Companheiro',
    ('mission', 'Capture'):
        'Captura',
    ('mission', 'Extermination'):
        'Extermínio',
    # -- added by tests/tools/catalogue_sync.py -------------------------------
    'That is not an account id: it has 24 characters, only the digits 0 to 9 and the letters a to f.':
        'Isso não é um ID de conta: ele tem 24 caracteres, só os algarismos de 0 a 9 e as letras de a a f.',
    'yesterday':
        'ontem',
    'last update {stamp} ({age})':
        'última atualização {stamp} ({age})',
    'found, last written {when} ({age})':
        'encontrado, gravado pela última vez {when} ({age})',
    'Vault status refreshed {age}.':
        'Estado do cofre atualizado {age}.',
    'Type the name of an item first.':
        'Primeiro digite o nome de um item.',
    'Already taken back. The table still shows what the import wrote.':
        'Já foi desfeita. A tabela continua mostrando o que a importação gravou.',
    'mods':
        'mods',
    'arcanes':
        'arcanos',
    'This deletes every part, item, relic, mod and arcane you own, all mastery, the import history and the dismissed readings.\n\nSettings, the downloaded game data, prices and the riven history stay.\n\nA backup of what is deleted goes to the trash first; "Restore from a backup..." on the Collection page, tab "Add and correct", reads it.\n\nThe tracker then starts again.':
        'Isto exclui todas as peças, itens, relíquias, mods e arcanos que você tem, toda a maestria, o histórico de importações e as leituras descartadas.\n\nOpções, dados do jogo baixados, preços e o histórico de Riven ficam.\n\nPrimeiro um backup do que for excluído vai para a lixeira; “Restaurar de um backup...”, na página Coleção, aba “Adicionar e corrigir”, o lê.\n\nDepois o programa reinicia.',
    'Parts, built items, mastery, relics, mods, arcanes and the readings you have dismissed — everything you put in, and nothing that can be rebuilt from the manifests. Restoring replaces what is recorded.':
        'Peças, itens construídos, maestria, relíquias, mods, arcanos e as leituras descartadas — tudo o que você informou, e nada que possa ser reconstruído a partir dos manifestos. Restaurar substitui o que está registrado.',
    'This backup is from before mods and arcanes were kept; yours stay as they are.':
        'Este backup é de antes de os mods e arcanos serem guardados; os seus ficam como estão.',
    'From {source}.':
        'Origem: {source}.',
    ('kind', 'mod'):
        'mod',
    ('kind', 'arcane'):
        'arcano',
    'read from a file':
        'lido de um arquivo',
    '{total} mod(s) and arcane(s) across {rows} kind(s) — {where}':
        'Mods e arcanos: {total}, tipos: {rows} — {where}',
    'warframe.market sent no list of orders':
        'o warframe.market não enviou uma lista de ofertas',
    '{total} mod(s) and arcane(s) across {rows} kind(s)':
        'Mods e arcanos: {total}, tipos: {rows}',
    'Rank 0':
        'Nível 0',
    'Max rank':
        'Nível máx.',
    'Prices of mods and arcanes':
        'Preços de mods e arcanos',
    'Fetch the prices of mods and arcanes by itself':
        'Buscar sozinho os preços de mods e arcanos',
    'While the tracker is open it asks warframe.market by itself, one request for each mod or arcane, what you hold first. Prices of Prime parts still come only when you press a button or the reward hotkey.':
        'Enquanto o programa está aberto, ele consulta o warframe.market sozinho, 1 pedido para cada mod ou arcano, primeiro o que você tem. Os preços de peças Prime continuam vindo apenas quando você aperta um botão ou a tecla de atalho das recompensas.',
    'Requests a minute, at most':
        'Pedidos por minuto, no máximo',
    'Ask for a price again after':
        'Pedir um preço de novo após',
    '{current} of {total} prices are current.':
        'Preços atuais: {current} de {total}.',
    "warframe.market's item list has no mods or arcanes stored yet.":
        'A lista de itens do warframe.market ainda não tem mods nem arcanos guardados.',
    'Switched off.':
        'Desligado.',
    'Asking warframe.market now.':
        'Consultando o warframe.market agora.',
    'Paused: warframe.market refused a request less than {age} ago.':
        'Pausado: o warframe.market recusou um pedido há menos de {age}.',
    'Waiting until {time}: the last request got no answer or failed.':
        'Aguardando até {time}: o último pedido ficou sem resposta ou falhou.',
    'Waiting while a page looks up prices.':
        'Aguardando enquanto uma página consulta preços.',
    'Asking for them one after the other.':
        'Pedindo os preços um após o outro.',
    'Waiting: the requests for the rest failed; they are asked again after {age}.':
        'Aguardando: os pedidos dos restantes falharam; serão feitos de novo após {age}.',
    'Resting: no price is old enough to ask for again.':
        'Em repouso: nenhum preço é antigo o bastante para ser pedido de novo.',
    'Last fetched: {name}, {when}.':
        'Última busca: {name}, {when}.',
    'Mods':
        'Mods',
    'Arcanes':
        'Arcanos',
    'Mod':
        'Mod',
    'Arcane':
        'Arcano',
    'Copies you can give away: of each mod, everything but one at its highest rank.':
        'Cópias que você pode passar adiante: de cada mod, todas menos 1, a de nível mais alto.',
    'Arcanes you can give away: what goes beyond a full stack of the highest rank.':
        'Arcanos que você pode passar adiante: o que passa de uma pilha completa para o nível máximo.',
    'Mods you do not have and warframe.market trades.':
        'Mods que você não tem e que são negociados no warframe.market.',
    'Arcanes below a full stack of the highest rank, and how many unranked copies are still needed.':
        'Arcanos sem uma pilha completa para o nível máximo, e quantas cópias sem nível ainda faltam.',
    'warframe.market’s list of mods and arcanes is not here yet. It comes by itself while the tracker is open, or press the button above.':
        'A lista de mods e arcanos do warframe.market ainda não está aqui. Ela chega sozinha enquanto o programa está aberto, ou aperte o botão acima.',
    'No mod is missing.':
        'Nenhum mod faltando.',
    'Every arcane is at a full stack.':
        'Todos os arcanos estão com pilha completa.',
    'Nothing is recorded yet. Enter what you hold on the {page} page under Collection, or read a file in with the command “wf upgrades import FILE”.':
        'Nada registrado ainda. Informe o que você tem na página {page}, em Coleção, ou leia um arquivo com o comando “wf upgrades import FILE”.',
    'Everything spare is under {price}p.':
        'Tudo o que está sobrando vale menos de {price}p.',
    'No spare mod: of what warframe.market trades, you hold no copy you could give away.':
        'Nenhum mod sobrando: do que o warframe.market negocia, você não tem cópia que possa passar adiante.',
    'No spare arcane: nothing goes beyond a full stack.':
        'Nenhum arcano sobrando: nada passa de uma pilha completa.',
    'No price for these rows yet. Prices come by themselves while the tracker is open, or press the button below.':
        'Ainda não há preço para estas linhas. Os preços chegam sozinhos enquanto o programa está aberto, ou aperte o botão abaixo.',
    'No price for these rows yet. Press the button below to ask for them.':
        'Ainda não há preço para estas linhas. Aperte o botão abaixo para consultá-los.',
    'Together: {platinum}p. Rows with too few offers are not counted.':
        'Juntos: {platinum}p. Linhas com poucas ofertas não são contadas.',
    'Which card is gone?':
        'Qual carta saiu?',
    'Hide them':
        'Ocultar',
    'Show them':
        'Mostrar',
    'Fetch the market’s item list':
        'Buscar a lista de itens do mercado',
    'Prices fetched in the last {age} are not asked again.':
        'Preços buscados há menos de {age} não são pedidos de novo.',
    'Worth':
        'Valor',
    'Not counted in the total: too few offers for a market price.':
        'Fora do total: ofertas insuficientes para um preço de mercado.',
    'The message is written in English, because other players read it.':
        'A mensagem é escrita em inglês, porque outros jogadores vão lê-la.',
    'Save as a text file...':
        'Salvar como arquivo de texto...',
    'Save the message as a text file':
        'Salvar a mensagem como arquivo de texto',
    'Markdown (*.md);;All files (*)':
        'Markdown (*.md);;Todos os arquivos (*)',
    'Saved the message to {path}.':
        'Mensagem salva em {path}.',
    'Double-click a row to correct what you hold of it.':
        'Clique duas vezes numa linha para corrigir o que você tem desse item.',
    'A ranked arcane counts as the unranked copies it holds.':
        'Um arcano com nível conta como as cópias sem nível que ele contém.',
    ('special of a mod', 'Requiem'):
        'Réquiem',
    ('special of a mod', 'Riven'):
        'Riven',
    ('special of a mod', 'Operator'):
        'Operador',
    ('special of a mod', 'Conclave'):
        'Conclave',
    ('special of a mod', 'flawed'):
        'falho',
    ('special of a mod', 'hidden'):
        'oculto',
    ('special of a mod', 'variant'):
        'variante',
    '{owned} of {total} owned':
        '{owned} de {total} em posse',
    '{owned} of {total} collected':
        '{owned} de {total} coletados',
    'read {date}':
        'lido em {date}',
    'Nothing is recorded yet. Double-click a row to enter what you hold, or read a file in with the command “wf upgrades import FILE”.':
        'Nada registrado ainda. Clique duas vezes numa linha para informar o que você tem, ou leia um arquivo com o comando “wf upgrades import FILE”.',
    'Owned':
        'Em posse',
    'Missing':
        'Faltando',
    'Search mods...':
        'Buscar mods...',
    'Search arcanes...':
        'Buscar arcanos...',
    'Max':
        'Máx.',
    'Have':
        'Tenho',
    'Copies':
        'Cópias',
    'To max rank':
        'Até nível máx.',
    'rank not known':
        'nível desconhecido',
    '×{count} (charges)':
        '×{count} (cargas)',
    'charges':
        'cargas',
    'Rank {rank}':
        'Nível {rank}',
    '{count} more':
        'mais {count}',
    'done':
        'completo',
    'done, {count} spare':
        'completo, {count} sobrando',
    'checked {date}':
        'verificado em {date}',
    '{count} mod(s) and arcane(s)':
        'Mods e arcanos: {count}',
    ('mod type', 'Warframe'):
        'Warframe',
    ('mod type', 'Primary'):
        'Primária',
    ('mod type', 'Secondary'):
        'Secundária',
    ('mod type', 'Melee'):
        'Corpo a Corpo',
    ('mod type', 'Stance'):
        'Postura',
    ('mod type', 'Aura'):
        'Aura',
    ('mod type', 'Sentinel'):
        'Sentinela',
    ('mod type', 'Kavat'):
        'Kavat',
    ('mod type', 'Kubrow'):
        'Kubrow',
    ('mod type', 'Helminth Charger'):
        'Bandoleiro do Helminte',
    ('mod type', 'Archwing'):
        'Archwing',
    ('mod type', 'Arch-Gun'):
        'Arch-Arma',
    ('mod type', 'Arch-Melee'):
        'Arch-Arma Branca',
    ('mod type', 'Railjack'):
        'Railjack',
    ('mod type', 'Parazon'):
        'Parazon',
    ('mod type', 'Requiem'):
        'Réquiem',
    ('mod type', 'Riven'):
        'Riven',
    ('mod type', 'Operator'):
        'Operador',
    ('mod type', 'Conclave'):
        'Conclave',
    ('mod type', 'Flawed'):
        'Falho',
    ('mod type', 'Hidden'):
        'Oculto',
    ('mod type', 'Variant'):
        'Variante',
}

PLURALS: dict = {
    ("{n} day ago", "{n} days ago"): ("há {n} dia",
         "há {n} dias"),
    ("{n} relic still drops it", "{n} relics still drop it"):
        ("só {n} relíquia ainda o solta",
         "só {n} relíquias ainda o soltam"),
    ("Open next — {n} relic(s) can drop something you need",
     "Open next — {n} relic(s) can drop something you need"):
        ("Abrir a seguir — {n} relíquia pode soltar algo que você precisa",
         "Abrir a seguir — {n} relíquias podem soltar algo que você precisa"),
    ("Open next — {shown} of {n} relic(s) can drop something you need",
     "Open next — {shown} of {n} relic(s) can drop something you need"):
        ("Abrir a seguir — {shown} de {n} relíquia pode soltar algo que você precisa",
         "Abrir a seguir — {shown} de {n} relíquias podem soltar algo que você precisa"),
    ("Open now — {n} fissure(s)", "Open now — {n} fissure(s)"):
        ("Abertas agora — {n} fenda",
         "Abertas agora — {n} fendas"),
    ("Ready to build — {n} complete set(s)", "Ready to build — {n} complete set(s)"):
        ("Prontos para construir — {n} conjunto completo",
         "Prontos para construir — {n} conjuntos completos"),
    ("1 picture, {size} MB", "{n} pictures, {size} MB"):
        ("1 imagem, {size} MB",
         "{n} imagens, {size} MB"),
    ("{n} recording", "{n} recordings"):
        ("{n} gravação",
         "{n} gravações"),
    ("{n} screenshot", "{n} screenshots"):
        ("{n} captura de tela",
         "{n} capturas de tela"),
    ("{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of.", "{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of."):
        ("{n} peça foi para a forja: esta captura mostra itens prontos que a anterior não mostrava, e uma construção consome a receita. Desmarque o que você tinha sobrando.",
         "{n} peças foram para a forja: esta captura mostra itens prontos que a anterior não mostrava, e uma construção consome a receita. Desmarque o que você tinha sobrando."),
    ("{n} tiles", "{n} tiles"):
        ("{n} bloco",
         "{n} blocos"),
    ("{n} row(s) put back as they were.", "{n} row(s) put back as they were."):
        ("{n} linha voltou a como era.",
         "{n} linhas voltaram a como eram."),
    ("\"{reading}\"  —  {n} tile(s)", "\"{reading}\"  —  {n} tile(s)"):
        ("“{reading}”  —  {n} bloco",
         "“{reading}”  —  {n} blocos"),
    ("{n} tiles claim to be this relic and they cannot all be right — the pictures say which", "{n} tiles claim to be this relic and they cannot all be right — the pictures say which"):
        ("{n} bloco diz ser esta relíquia e nem todos podem estar certos — as imagens decidem",
         "{n} blocos dizem ser esta relíquia e nem todos podem estar certos — as imagens decidem"),
    ("{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake.", "{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake."):
        ("{n} destes tipos está livre porque o conjunto já está dominado, marcado abaixo. Nada volta do quiosque, então vale olhar de novo se você ainda puder querer construir um só por gosto.",
         "{n} destes tipos estão livres porque o conjunto já está dominado, marcados abaixo. Nada volta do quiosque, então vale olhar de novo se você ainda puder querer construir um só por gosto."),
    ("Mastered sets — {total} ducats from {n} set(s)", "Mastered sets — {total} ducats from {n} set(s)"):
        ("Conjuntos dominados — {total} Ducats de {n} conjunto",
         "Conjuntos dominados — {total} Ducats de {n} conjuntos"),
    ("Week of {first} – {last}, published {published} · {n} week collected", "Week of {first} – {last}, published {published} · {n} weeks collected"):
        ("Semana de {first} – {last}, publicada em {published} · {n} semana coletada",
         "Semana de {first} – {last}, publicada em {published} · {n} semanas coletadas"),
    ("{n} more set(s) miss more than {limit} parts; 0 lists them all.", "{n} more set(s) miss more than {limit} parts; 0 lists them all."):
        ("Em mais {n} conjunto faltam mais de {limit} peças; 0 mostra todos.",
         "Em mais {n} conjuntos faltam mais de {limit} peças; 0 mostra todos."),
    ("Saved {n} row(s) to {path}.", "Saved {n} row(s) to {path}."):
        ("{n} linha salva em {path}.",
         "{n} linhas salvas em {path}."),
    ("{n} price(s) here are older than {age}.", "{n} price(s) here are older than {age}."):
        ("{n} preço aqui tem mais de {age}.",
         "{n} preços aqui têm mais de {age}."),
    ("{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again.", "{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again."):
        ("{n} preço aqui foi guardado por uma versão antiga do programa; uma consulta o pede de novo.",
         "{n} preços aqui foram guardados por uma versão antiga do programa; uma consulta os pede de novo."),
    ("First fetches warframe.market's item list once: {n} part(s) are not in the stored one.", "First fetches warframe.market's item list once: {n} part(s) are not in the stored one."):
        ("Primeiro busca uma vez a lista de itens do warframe.market: {n} peça não está na guardada.",
         "Primeiro busca uma vez a lista de itens do warframe.market: {n} peças não estão na guardada."),
    ("{count} of {n} parts have no price yet; Look up platinum prices asks for them.", "{count} of {n} parts have no price yet; Look up platinum prices asks for them."):
        ("{count} de {n} peça ainda sem preço; “Consultar preços em Platina” os pede.",
         "{count} de {n} peças ainda sem preço; “Consultar preços em Platina” os pede."),
    ("{count} of {n} parts are not traded on warframe.market.", "{count} of {n} parts are not traded on warframe.market."):
        ("{count} de {n} peça não é negociada no warframe.market.",
         "{count} de {n} peças não são negociadas no warframe.market."),
    ("{count} of {n} parts had no seller on warframe.market at the last lookup.", "{count} of {n} parts had no seller on warframe.market at the last lookup."):
        ("{count} de {n} peça não tinha vendedor no warframe.market na última consulta.",
         "{count} de {n} peças não tinham vendedor no warframe.market na última consulta."),
    ("{count} hour", "{count} hours"):
        ("{count} hora",
         "{count} horas"),
    ("dative", "{count} hour", "{count} hours"):
        ("{count} hora",
         "{count} horas"),
    # -- words for a first-time user, window sizes -----------------------------
    ('{n} row(s) left alone: changed since this import.', '{n} row(s) left alone: changed since this import.'):
        ('{n} linha não foi alterada: mudou desde esta importação.',
         '{n} linhas não foram alteradas: mudaram desde esta importação.'),
    ('{n} row(s) already stood as before this import.', '{n} row(s) already stood as before this import.'):
        ('{n} linha já estava como antes desta importação.',
         '{n} linhas já estavam como antes desta importação.'),
    ('{n} mastery mark(s) kept: another import recorded them too.', '{n} mastery mark(s) kept: another import recorded them too.'):
        ('{n} marca de maestria mantida: outra importação também a registrou.',
         '{n} marcas de maestria mantidas: outra importação também as registrou.'),
    ('inventory import {n} day old', 'inventory import {n} days old'):
        ('inventário importado há {n} dia',
         'inventário importado há {n} dias'),
    ('mastery import {n} day old', 'mastery import {n} days old'):
        ('maestria importada há {n} dia',
         'maestria importada há {n} dias'),
    ('vault status {n} day old', 'vault status {n} days old'):
        ('status do Cofre de {n} dia atrás',
         'status do Cofre de {n} dias atrás'),
    ('{n} copy stays for its recipe.', '{n} copies stay for its recipe.'):
        ('{n} cópia fica para a receita.',
         '{n} cópias ficam para a receita.'),
    ('Mark {n} spare {name} as gone?', 'Mark all {n} spare {name} as gone?'):
        ('Marcar {n} {name} sobrando como saído?',
         'Marcar todos os {n} {name} sobrando como saídos?'),
    ('{n} reading was never opened and will be skipped rather than guessed at.', '{n} readings were never opened and will be skipped rather than guessed at.'):
        ('{n} leitura nunca foi aberta e será ignorada em vez de adivinhada.',
         '{n} leituras nunca foram abertas e serão ignoradas em vez de adivinhadas.'),
    ('It is your only spare copy. What its set still needs stays on the shelf.', '1 of your {n} spare copies goes. What its set still needs stays on the shelf.'):
        ('É a sua única cópia sobrando. O que o conjunto ainda precisa fica no estoque.',
         'Sai 1 das suas {n} cópias sobrando. O que o conjunto ainda precisa fica no estoque.'),
    ('{n} row(s) will be put back as they were.', '{n} row(s) will be put back as they were.'):
        ('{n} linha voltará a como era.',
         '{n} linhas voltarão a como eram.'),
    ('{n} row(s) will be left alone: changed since this import.', '{n} row(s) will be left alone: changed since this import.'):
        ('{n} linha ficará como está: foi alterada depois desta importação.',
         '{n} linhas ficarão como estão: foram alteradas depois desta importação.'),
    ('{n} row(s) already stand as before this import.', '{n} row(s) already stand as before this import.'):
        ('{n} linha já está como antes desta importação.',
         '{n} linhas já estão como antes desta importação.'),
    ('{n} mastery mark(s) will be kept: another import recorded them too.', '{n} mastery mark(s) will be kept: another import recorded them too.'):
        ('{n} marca de maestria será mantida: outra importação também a registrou.',
         '{n} marcas de maestria serão mantidas: outra importação também as registrou.'),
    ('{n} copy', '{n} copies'):
        ('{n} cópia',
         '{n} cópias'),
    ('{price}p (only {n} offer)', '{price}p (only {n} offers)'):
        ('{price}p (só {n} oferta)',
         '{price}p (só {n} ofertas)'),
    ('only {n} offer', 'only {n} offers'):
        ('só {n} oferta',
         'só {n} ofertas'),
    ('Old prices: {n} row here was checked more than {age} ago, the oldest on {date}. Do not take it for today’s price.', 'Old prices: {n} rows here were checked more than {age} ago, the oldest on {date}. Do not take them for today’s prices.'):
        ('Preços antigos: {n} linha aqui foi verificada há mais de {age}, a mais antiga em {date}. Não a tome como o preço de hoje.',
         'Preços antigos: {n} linhas aqui foram verificadas há mais de {age}, a mais antiga em {date}. Não as tome como os preços de hoje.'),
    ('{n} row here shows a price that came with the program, checked {dates}.', '{n} rows here show a price that came with the program, checked {dates}.'):
        ('{n} linha aqui mostra um preço que veio com o programa, verificado {dates}.',
         '{n} linhas aqui mostram um preço que veio com o programa, verificado {dates}.'),
    ('{n} copy under {price}p is listed as well.', '{n} copies under {price}p are listed as well.'):
        ('{n} cópia abaixo de {price}p também está na lista.',
         '{n} cópias abaixo de {price}p também estão na lista.'),
    ('{n} more copy under {price}p', '{n} more copies under {price}p'):
        ('Mais {n} cópia abaixo de {price}p',
         'Mais {n} cópias abaixo de {price}p'),
    ('{n} full stack {price}p', '{n} full stacks {price}p each'):
        ('{n} pilha completa {price}p',
         '{n} pilhas completas {price}p cada'),
}
