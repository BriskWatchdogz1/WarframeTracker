"""The Turkish texts of the interface (`wft.i18n`): the English text is the key.

The words for the game's things are the Turkish game's own (Relik, Kalıp, Void
Çatlağı, Çelik Yol, Ustalık, Atölye, takım); Prime, Forma, Riven, Void, Ducats
and Platinum stay. The reader is addressed with "sen". Names of items, relics
and missions never stand here. The names of the game's inventory tabs are not in
its text tables and stay English. A key with a second meaning is
`(context, english)`; a plural is `(one, other)`, after a number both singular.
"""

TEXTS: dict = {
    # -- the window ---------------------------------------------------------
    "Playing": "Oyun",
    "Rewards": "Ödüller",
    "Fissures": "Çatlaklar",
    "Plan": "Plan",
    "Overlays": "Overlay'ler",
    "Collection": "Koleksiyon",
    "Ducats": "Ducats",
    "Rivens": "Rivenler",
    "Import": "İçe aktar",
    "Trading": "Takas",
    "I want": "İstiyorum",
    "I offer": "Veriyorum",
    "Setup": "Kurulum",
    "Settings": "Ayarlar",
    "{page} — under construction": "{page} — yapım aşamasında",
    "relic & inventory helper": "relik ve envanter yardımcısı",
    '<b>Version {new} is available</b> (you have {current}). <a href="{page}">Release page</a> - how to install it: <b>{chapter}</b> in the guide ({guide}).':
        '<b>Sürüm {new} çıktı</b> (sendeki: {current}). <a href="{page}">Sürüm sayfası</a> - nasıl kurulacağı: rehberde <b>{chapter}</b> bölümü ({guide}).',
    "This is the portable download: take the file with <b>portable</b> in its name.":
        "Bu taşınabilir indirme: adında <b>portable</b> geçen dosyayı al.",
    "{count} part(s)": "{count} parça",
    "{count} built": "{count} üretilmiş",
    "{count} relic(s)": "{count} relik",
    "{mastered} of {total} mastered": "{total} eşyadan {mastered} tanesinde ustalaşıldı",
    "inventory import from today": "envanter bugün içe aktarıldı",
    "inventory never imported": "envanter hiç içe aktarılmadı",
    "mastery import from today": "ustalık bugün içe aktarıldı",
    "mastery import not recorded yet": "ustalık içe aktarımı henüz kayıtlı değil",
    "vault status from today": "kasa durumu bugünden",
    "vault status never fetched": "kasa durumu hiç alınmadı",

    # -- the reward screen --------------------------------------------------
    "TAKE {position} — {name}": "{position}. KARTI AL — {name}",
    "NOTHING WORTH TAKING": "ALMAYA DEĞER BİR ŞEY YOK",
    "TAKE THIS": "BUNU AL",
    "initial selection": "ilk seçim",
    "new pick: platinum price": "yeni seçim: Platinum fiyatı",
    "Could not read the reward screen": "Ödül ekranı okunamadı",
    "Open Warframe Tracker to see what happened.":
        "Ne olduğunu görmek için Warframe Tracker'ı aç.",
    "I took this   ({position})": "Bunu aldım   ({position})",
    "already mastered": "zaten ustalaşıldı",
    "not mastered yet": "henüz ustalaşılmadı",
    "{ducats} ducats": "{ducats} Ducats",
    "{owned}/{total} pieces": "{owned}/{total} parça",
    "needs {part}": "eksik: {part}",
    "needs {count} other pieces": "eksik diğer parça: {count}",
    "your relics give ~{chance:.0%}": "reliklerin ~{chance:.0%} veriyor",
    "FORMA": "FORMA",
    "NOT RECOGNISED": "TANINMADI",
    "MISSING": "EKSİK",
    "COMPLETES SET": "SETİ TAMAMLAR",
    "{owned}/{total} parts": "{owned}/{total} parça",
    "NO OTHER SOURCE": "BAŞKA KAYNAK YOK",
    "SCARCE": "KIT",
    "BUILT": "ÜRETİLDİ",
    "OWNED": "SENDE VAR",
    "OWNED ×{count}": "SENDE VAR ×{count}",
    "platinum: {price}": "Platinum: {price}",
    "{line}  ·  often sold": "{line}  ·  sık satılır",
    "{line}  ·  rarely sold": "{line}  ·  az satılır",
    "waiting": "bekleniyor",
    "no seller": "satıcı yok",
    "not tradable": "takas edilemez",
    "market unreachable": "pazara ulaşılamıyor",
    "lookups paused": "sorgular durduruldu",
    "just now": "az önce",
    "{minutes} min ago": "{minutes} dk önce",
    "{hours} h ago": "{hours} sa önce",

    # -- the reasons of a recommendation -----------------------------------
    "Forma": "Forma",
    "not recognised": "tanınmadı",
    "missing": "eksik",
    "owned {count}/{wanted}": "sende {count}/{wanted}",
    "{item} wants {count}": "{item} için gereken adet: {count}",
    "needed for {item}": "gerektiği eşya: {item}",
    "completes the set ({total} parts)": "seti tamamlar (toplam parça: {total})",
    "no relic drops it and you hold none":
        "hiçbir relik vermiyor ve sende de yok",
    "scarce — your relics give ~{chance:.0%}":
        "nadir — reliklerin ~{chance:.0%} veriyor",
    "scarce — {count} relic still drops it":
        "nadir — onu hâlâ veren relik sayısı: {count}",
    "vault status unknown": "kasa durumu bilinmiyor",
    "owned": "sende var",
    "owned x{count}": "sende x{count}",
    "{item} already built": "{item} zaten üretildi",
    "{reason}, {ducats} ducats": "{reason}, {ducats} Ducats",
    "nothing recognised": "hiçbir şey tanınmadı",
    "nothing worth taking": "almaya değer bir şey yok",
    "{name} — {reason}": "{name} — {reason}",
    "{headline}   (or {name} for {ducats} ducats)":
        "{headline}   (ya da {ducats} Ducats için {name})",

    # -- why a part is on offer (Ducats) -------------------------------------
    "spare copy": "fazla kopya",
    "set built": "set üretildi",
    "whole set": "tam set",
    "mastered": "ustalaşıldı",

    # -- the Setup page ------------------------------------------------------
    "What the tool needs before it can read a reward screen. The first three steps are required; the others only help.":
        "Programın bir ödül ekranını okuyabilmesi için gerekenler. İlk 3 adım zorunlu; diğerleri yalnızca yardımcı olur.",
    "Open the guide": "Rehberi aç",
    "{pdf} is only in the release archive; this opens its source, {source}.":
        "{pdf} yalnızca sürüm arşivinde var; bu, kaynağını açar: {source}.",
    "There is no guide in this folder. {pdf} comes with the release archive.":
        "Bu klasörde rehber yok. {pdf} sürüm arşiviyle birlikte gelir.",
    "GUIDE.pdf": "GUIDE.pdf",
    "docs/GUIDE.md": "docs/GUIDE.md",
    "How to update": "How to update",
    "The desktop did not open {name}. Open the file yourself: {path}":
        "Masaüstü bu dosyayı açmadı: {name}. Dosyayı kendin aç: {path}",
    "Game data": "Oyun verisi",
    "Keyboard access": "Klavye erişimi",
    "Hotkey": "Kısayol tuşu",
    "Game log (EE.log)": "Oyun günlüğü (EE.log)",
    "Game window": "Oyun penceresi",
    "First reward screen": "İlk ödül ekranı",
    "Your inventory": "Envanterin",
    "Program parts": "Program bileşenleri",
    "Done": "Tamam",
    "To do": "Yapılacak",
    "Note": "Not",
    "Check": "Kontrol et",
    "Done.": "Tamamlandı.",
    "Failed: {message}": "Başarısız: {message}",
    "{done} of {total} required steps done. Next: {step}.":
        "Zorunlu {total} adımdan {done} tanesi tamam. Sıradaki: {step}.",
    "All required steps are done. Start a relic mission in Warframe and press {key} on the reward screen; the result appears on the Rewards page.":
        "Zorunlu adımların hepsi tamam. Warframe'de bir relik görevi başlat ve ödül ekranında {key} tuşuna bas; sonuç Ödüller sayfasında görünür.",
    "today": "bugün",
    "Game data is loaded (last updated {stamp}, {age}).":
        "Oyun verisi yüklü (son güncelleme {stamp}, {age}).",
    "That is older than {days} days; the button fetches what is new.":
        "Bu, {days} günden eski; düğme yenilikleri indirir.",
    "Download game data": "Oyun verisini indir",
    "Update game data": "Oyun verisini güncelle",
    "The tool needs the names of Warframe's items and relics to recognise what the reward screen shows. The button downloads them from Digital Extremes, the game's maker. It needs an internet connection.":
        "Ödül ekranında görüneni tanıyabilmek için programın Warframe'deki eşya ve relik adlarına ihtiyacı var. Düğme bunları oyunun yapımcısı Digital Extremes'ten indirir. İnternet bağlantısı gerekir.",
    "The last attempt failed: {error}. Check the connection and press the button again.":
        "Son deneme başarısız oldu: {error}. Bağlantıyı kontrol et ve düğmeye tekrar bas.",
    "The bundled parts load, and the system has what they borrow from it.":
        "Birlikte gelen bileşenler yükleniyor ve sistemde bunların ihtiyaç duyduğu her şey var.",
    "The tool can read the keyboard, so it hears your hotkey while Warframe is in front.":
        "Program klavyeyi okuyabiliyor, yani Warframe öndeyken kısayol tuşunu duyar.",
    'You are in the "input" group, but this login session started before that. Log out of the desktop and log in again, once. Nothing else is needed.':
        "“input” grubundasın, ama bu oturum ondan önce başladı. Masaüstü oturumunu bir kez kapatıp yeniden aç. Başka bir şey gerekmiyor.",
    'Linux only lets a program read raw key presses if your user is in the "input" group. The tool needs that to hear the hotkey while Warframe has the focus. That is a wide permission: every program you run can then read all keystrokes. Run this command once in a terminal, then log out of the desktop and log in again:':
        "Linux, bir programın ham tuş basışlarını yalnızca kullanıcın “input” grubundaysa okumasına izin verir. Warframe odaktayken kısayol tuşunu duyabilmek için programın buna ihtiyacı var. Bu geniş bir izindir: çalıştırdığın her program tüm tuş vuruşlarını okuyabilir. Bu komutu terminalde bir kez çalıştır, sonra masaüstü oturumunu kapatıp yeniden aç:",
    "The bundled Python package evdev does not load, so the tool cannot read keys. Unpack the archive again and run ./install.sh from it.":
        "Birlikte gelen Python paketi evdev yüklenmiyor, bu yüzden program tuşları okuyamıyor. Arşivi yeniden aç ve içinden ./install.sh komutunu çalıştır.",
    "The Python package python-evdev is not installed, so the tool cannot read keys. ./install.sh installs it; so does the package manager (package name: python-evdev).":
        "python-evdev Python paketi kurulu değil, bu yüzden program tuşları okuyamıyor. ./install.sh onu kurar; paket yöneticisi de kurabilir (paket adı: python-evdev).",
    "Copy": "Kopyala",
    "The hotkey is {key}. Press it on the reward screen while Warframe is in front. You can choose another key at any time.":
        "Kısayol tuşu: {key}. Warframe öndeyken ödül ekranında bu tuşa bas. İstediğin zaman başka bir tuş seçebilirsin.",
    "Choose the key you will press on Warframe's reward screen, for example F8 or Pause. Pick one the game does not use. Press the button, then the key.":
        "Warframe'in ödül ekranında basacağın tuşu seç, örneğin F8 veya Pause. Oyunun kullanmadığı bir tuş olsun. Önce düğmeye, sonra tuşa bas.",
    '"{key}" is not a key name the tool knows. Press the button and then the key, instead of typing it.':
        "“{key}” programın tanıdığı bir tuş adı değil. Adını yazmak yerine düğmeye, sonra tuşa bas.",
    "{key} is set, but it cannot be checked without python-evdev (see Keyboard access).":
        "{key} ayarlı, ama python-evdev olmadan doğrulanamıyor (bkz. Klavye erişimi).",
    "Found, last written {when}. With it the tool knows which relics your squad opened.":
        "Bulundu, son yazım: {when}. Program bununla takımının hangi relikleri açtığını bilir.",
    "The game log is not where the settings say, but the tool found it in your Steam libraries. Use it, and the tool knows which relics your squad opened.":
        "Oyun günlüğü ayarlarda belirtilen yerde değil, ama program onu Steam kitaplıklarında buldu. Bunu kullan; program böylece takımının hangi relikleri açtığını bilir.",
    "Found elsewhere": "Başka yerde bulundu",
    "The tool did not find the game log at the path in the settings (below). Warframe writes it when it runs, so start the game once. If the game is not installed through Steam, or sits in an unusual place, choose the file yourself. Without it the tool still works, but it is less sure about the names.":
        "Program oyun günlüğünü ayarlardaki yolda (aşağıda) bulamadı. Warframe onu çalışırken yazar, o yüzden oyunu bir kez başlat. Oyun Steam üzerinden kurulu değilse veya alışılmadık bir yerdeyse dosyayı kendin seç. Günlük olmadan da program çalışır, ama adlardan daha az emin olur.",
    "Not found": "Bulunamadı",
    "Use this file": "Bu dosyayı kullan",
    "Could not save: {error}": "Kaydedilemedi: {error}",
    "Choose Warframe's EE.log": "Warframe'in EE.log dosyasını seç",
    "Log files (*.log);;All files (*)": "Günlük dosyaları (*.log);;Tüm dosyalar (*)",
    "Warframe is running and the tool finds its window ({width}x{height}).":
        "Warframe çalışıyor ve program penceresini buluyor ({width}x{height}).",
    "Start Warframe to check that the tool finds its window. This is only a check, nothing is needed here.":
        "Programın oyun penceresini bulduğunu görmek için Warframe'i başlat. Bu yalnızca bir kontrol, burada yapman gereken bir şey yok.",
    "Not running": "Çalışmıyor",
    "No display": "Ekran yok",
    "The game window could not be looked for: {detail}":
        "Oyun penceresi aranamadı: {detail}",
    "press {key}": "{key} tuşuna bas",
    "press your hotkey": "kısayol tuşuna bas",
    "Do a relic run and {press} on the reward screen. The tool reads it and shows here how many names it recognised. Nothing needs setting up for this: calibrate only if the names come out wrong, the default regions fit a 16:9 window.":
        "Bir relik görevi yap ve ödül ekranında {press}. Program ekranı okur ve kaç ad tanıdığını burada gösterir. Bunun için ayar yapman gerekmez: yalnızca adlar yanlış çıkarsa kalibre et, varsayılan bölgeler 16:9 pencereye uyar.",
    "Waiting": "Bekleniyor",
    "{recognised} of {total} names recognised ({age}). There is nothing to calibrate unless names you can read on the reward screen come out wrong.":
        "{total} addan {recognised} tanesi tanındı ({age}). Ödül ekranında okuyabildiğin adlar yanlış çıkmadıkça kalibre edilecek bir şey yok.",
    "The last reward screen could not be read":
        "Son ödül ekranı okunamadı",
    "0 of {total} names recognised on the last reward screen":
        "Son ödül ekranındaki {total} addan hiçbiri tanınmadı",
    "{what} ({age}). If it was a reward screen and you can read the names on it, the tool is probably looking in the wrong place; calibrating on this very screen takes one dragged box. If it was not a reward screen, press the hotkey on one instead.":
        "{what} ({age}). Bu bir ödül ekranıysa ve üzerindeki adları okuyabiliyorsan, program büyük olasılıkla yanlış yere bakıyordur; tam bu ekran üzerinde kalibre etmek için tek bir kutu çizmek yeter. Ödül ekranı değilse kısayol tuşuna bir ödül ekranında bas.",
    "Calibrate with this screen": "Bu ekranla kalibre et",
    "Import your inventory. Without it the tool does not know what you already have, so it cannot say which reward you still need. The Import page reads a recording or screenshots of your inventory: Choose recording... or Choose folder...":
        "Envanterini içe aktar. Bu olmadan program sende ne olduğunu bilmez, dolayısıyla hangi ödüle hâlâ ihtiyacın olduğunu söyleyemez. İçe aktar sayfası envanterinin kaydını veya ekran görüntülerini okur: Choose recording... veya Choose folder...",
    "Not yet": "Henüz yok",
    "Import your inventory": "Envanterini içe aktar",
    "{detail}. A new import replaces these numbers.":
        "{detail}. Yeni bir içe aktarma bu sayıların yerini alır.",
    "Import again": "Yeniden içe aktar",

    # -- what readiness and its helpers find (Setup, `wf doctor` in English) --
    "not found ({hint})": "bulunamadı ({hint})",
    "could not run tesseract --list-langs": "tesseract --list-langs çalıştırılamadı",
    "language data present": "dil verisi mevcut",
    "missing ({hint})": "eksik ({hint})",
    "not found ({hint}): no desktop notification":
        "bulunamadı ({hint}): masaüstü bildirimi yok",
    "not found: the game window cannot be captured":
        "bulunamadı: oyun penceresi yakalanamıyor",
    "does not load: {error}": "yüklenmiyor: {error}",
    "the window may not open on a Wayland desktop":
        "pencere Wayland masaüstünde açılmayabilir",
    "the overlays will not work": "overlay'ler çalışmayacak",
    "{file} is not there: {effect}": "{file} yerinde yok: {effect}",
    "its system libraries cannot be checked (no ldd)":
        "sistem kitaplıkları denetlenemiyor (ldd yok)",
    "system libraries missing: {libraries} - {effect}":
        "eksik sistem kitaplıkları: {libraries} - {effect}",
    "system libraries present": "sistem kitaplıkları mevcut",
    "all parts present": "tüm bileşenler mevcut",
    "{name}: {text}": "{name}: {text}",
    "part of this download: unpack the archive again":
        "bu indirmenin parçası: arşivi yeniden aç",
    "package {package}": "paket {package}",
    "'{package}' of your system, not part of this download":
        "sisteminin '{package}' paketi, bu indirmenin parçası değil",
    "download the game data": "oyun verisini indir",
    "not built yet - Setup -> Download game data":
        "henüz oluşturulmadı - Kurulum -> Oyun verisini indir",
    "built, but no update time recorded": "oluşturuldu, ama güncelleme zamanı kayıtlı değil",
    "{detail}, older than the {days}-day reminder":
        "{detail}, {days} günlük hatırlatma süresinden eski",
    "python-evdev missing": "python-evdev eksik",
    "install python-evdev": "python-evdev kur",
    "{count} readable input device(s)": "{count} okunabilir giriş aygıtı",
    "member of 'input', but not active yet - log out and back in":
        "'input' grubuna üyesin, ama henüz etkin değil - oturumu kapatıp yeniden aç",
    "log out and back in so keyboard access starts":
        "klavye erişiminin başlaması için oturumu kapatıp aç",
    "not a member of 'input'; the hotkey cannot read input devices":
        "'input' grubunun üyesi değil; kısayol tuşu giriş aygıtlarını okuyamaz",
    "give yourself keyboard access": "kendine klavye erişimi ver",
    "no readable key device": "okunabilir tuş aygıtı yok",
    "no keyboard device could be read": "hiçbir klavye aygıtı okunamadı",
    "none configured": "ayarlanmamış",
    "choose a hotkey": "bir kısayol tuşu seç",
    "{key} (not validated, python-evdev missing)":
        "{key} (doğrulanmadı, python-evdev eksik)",
    "choose the hotkey again": "kısayol tuşunu yeniden seç",
    "not found at {path}": "şurada bulunamadı: {path}",
    "no DISPLAY, cannot look": "DISPLAY yok, bakılamıyor",
    "not found - game not running?": "bulunamadı - oyun çalışmıyor mu?",
    "nothing imported yet": "henüz hiçbir şey içe aktarılmadı",
    "import your inventory": "envanterini içe aktar",
    "date unknown": "tarih bilinmiyor",
    'KDE holds notifications back while a fullscreen window has focus, so the recommendation does not appear while the game is in front. To change that: System Settings > Notifications, Do Not Disturb mode, Enable automatically: untick "While a fullscreen application is focused".':
        "KDE, tam ekran bir pencere odaktayken bildirimleri bekletir; bu yüzden oyun öndeyken öneri görünmez. Değiştirmek için: System Settings > Notifications, Do Not Disturb mode, Enable automatically: “While a fullscreen application is focused” işaretini kaldır.",
    "English": "İngilizce",
    "German": "Almanca",
    "French": "Fransızca",
    "Spanish": "İspanyolca",
    "Italian": "İtalyanca",
    "Portuguese": "Portekizce",
    "Polish": "Lehçe",
    "Turkish": "Türkçe",
    "The {language} names of the game are not downloaded yet; update the game data":
        "Oyunun {language} adları henüz indirilmedi; oyun verisini güncelle",
    "Tesseract's {language} data is missing ({hint})":
        "Tesseract'ın {language} verisi eksik ({hint})",

    # -- shared building blocks ----------------------------------------------
    "All": "Tümü",
    "click to show": "göstermek için tıkla",

    # -- the Rewards page ----------------------------------------------------
    "Open Setup": "Kurulum'u aç",
    "Best on your shelf": "Raftakilerin en iyisi",
    "Closest to finishing": "Tamamlanmaya en yakın",
    'Which did you take?  ·  press "I took this" on its card':
        "Hangisini aldın?  ·  kartında “Bunu aldım” düğmesine bas",
    "or type what you took": "ya da aldığını yaz",
    "Which relic was yours?": "Hangi relik seninkiydi?",
    "Which {relic} did you refine?": "{relic}: hangisini geliştirdin?",
    "Which {relic} was yours?": "{relic}: hangisi seninkiydi?",
    '<a href="folder">Picture kept: {name}</a>':
        '<a href="folder">Saklanan görüntü: {name}</a>',
    "Not ready  ·  {todo}": "Hazır değil  ·  {todo}",
    "Ready  ·  press {key} on the reward screen":
        "Hazır  ·  ödül ekranında {key} tuşuna bas",
    "No relic recorded here can drop a piece you still need. Import your relics, or this page will only ever be useful after the run rather than before it.":
        "Burada kayıtlı hiçbir relik, hâlâ ihtiyacın olan bir parçayı veremiyor. Reliklerini içe aktar; yoksa bu sayfa görevden önce değil, ancak sonra işe yarar.",
    "vaulted": "kasada",
    "<span style='color:{good}'>{percent}</span> chance of a part you need · <span style='color:{dim}'>{wants}</span>":
        "İhtiyacın olan bir parça için <span style='color:{good}'>{percent}</span> şans · <span style='color:{dim}'>{wants}</span>",
    "Nothing is close to finished. Import your inventory and this fills itself in.":
        "Tamamlanmaya yakın bir şey yok. Envanterini içe aktar, burası kendiliğinden dolar.",
    "no {name} is recorded as held": "kayıtlarda sende {name} görünmüyor",
    "none of the relics in play is recorded as held":
        "oyundaki reliklerin hiçbiri sende kayıtlı değil",
    "{feedback}  ·  no relic taken off the shelf — {reason}":
        "{feedback}  ·  raftan relik düşülmedi — {reason}",
    "{feedback}  ·  run as {relic}": "{feedback}  ·  {relic} olarak kullanıldı",
    "{feedback}  ·  no click seen, taken as your own card": "{feedback}  ·  tıklama görülmedi, kendi kartın sayıldı",
    "RESCAN — {hotkey}": "YENİDEN TARA — {hotkey}",
    "RESCAN": "YENİDEN TARA",
    "The last one was never recorded — nothing was added for it. ({name} was the pick.)":
        "Sonuncusu hiç kaydedilmedi — onun için bir şey eklenmedi. (Önerilen: {name}.)",
    "None of them read. If this keeps happening the capture is looking in the wrong place — Settings → Capture → Calibrate reward regions.":
        "Hiçbiri okunamadı. Bu sürekli oluyorsa yakalama yanlış yere bakıyor — Ayarlar → Yakalama → Ödül bölgelerini kalibre et.",
    "{advice}  Saw: {seen}": "{advice}  Görülen: {seen}",
    "Nothing on this screen was recognised. If you can read the names on it yourself, the regions are probably not where your screen has them: calibrating on this very screen takes one dragged box. If it was not a reward screen, ignore this.":
        "Bu ekranda hiçbir şey tanınmadı. Üzerindeki adları kendin okuyabiliyorsan bölgeler büyük olasılıkla senin ekranındaki yerlerinde değildir: tam bu ekran üzerinde kalibre etmek için tek bir kutu çizmek yeter. Ödül ekranı değilse bunu yok say.",
    "This screen could not be read. If it was a reward screen, calibrating on this very screen takes one dragged box; if not, ignore this.":
        "Bu ekran okunamadı. Ödül ekranıysa tam bu ekran üzerinde kalibre etmek için tek bir kutu çizmek yeter; değilse bunu yok say.",
    "Not recognised — type the name instead.":
        "Tanınmadı — adını yaz.",
    "Recorded: {name} (+1)": "Kaydedildi: {name} (+1)",
    "Recorded: {name}": "Kaydedildi: {name}",
    "Clicking another card moves this rather than adding to it.":
        "Başka bir karta tıklamak ekleme yapmaz, bunu o karta taşır.",
    "No part called {typed} — closest is {closest}":
        "{typed} adında parça yok — en yakını: {closest}",
    "No part called {typed}": "{typed} adında parça yok",

    # -- the capture and hotkey checks (Settings) ----------------------------
    "Relic": "Relik",
    "Relics in play": "Oyundaki relikler",
    "The Rewards page fills when the hotkey reads a reward screen. This shows what it is doing and lets you test it without waiting for a reward screen.":
        "Kısayol tuşu bir ödül ekranını okuduğunda Ödüller sayfası dolar. Burası programın ne yaptığını gösterir ve ödül ekranı beklemeden denemeni sağlar.",
    "The panel could not be created — check the log printed at startup. Nothing on this page will work until that is fixed.":
        "Panel oluşturulamadı — açılışta yazılan günlüğe bak. Bu düzelene kadar bu sayfada hiçbir şey çalışmaz.",
    "(not configured)": "(ayarlanmamış)",
    "(not set)": "(ayarlı değil)",
    "checking…": "kontrol ediliyor…",
    "Trigger test capture": "Deneme yakalaması yap",
    "Log": "Günlük",
    "found, {width}x{height}": "bulundu, {width}x{height}",
    "the log names relics this database does not know — run an update":
        "günlükte bu veritabanının bilmediği relikler geçiyor — güncelleme çalıştır",
    "none in the log yet — matching falls back to every prime part, which still works but is less certain":
        "günlükte henüz yok — eşleştirme tüm Prime parçalarına döner; yine çalışır ama daha az kesindir",
    "log unreadable: {error}": "günlük okunamadı: {error}",
    "{detail} — Setup tests that the key arrives. If it does nothing in the game, the button below bypasses it.":
        "{detail} — Kurulum, tuşun ulaşıp ulaşmadığını dener. Oyunda hiçbir şey olmuyorsa aşağıdaki düğme tuşu atlar.",
    "{detail} — choose it on the Setup page":
        "{detail} — Kurulum sayfasında seç",

    # -- one relic -----------------------------------------------------------
    "Common": "Yaygın",
    "Uncommon": "Az Bulunur",
    "Rare": "Nadir",
    "not tracked": "takip edilmiyor",
    "NEED  {held} of {need}": "GEREKLİ  {held}/{need}",
    "built": "üretildi",
    "have {held} of {need}": "sende {held}/{need}",
    "have {held}": "sende {held}",
    "vaulted — no more of these will drop": "kasada — artık yenisi düşmeyecek",
    "available — still drops": "erişilebilir — hâlâ düşüyor",
    "{count} held": "{count} adet var",
    "none held": "hiç yok",
    "odds shown for {refinement}": "gösterilen olasılıklar: {refinement}",
    "On the shelf: {spread}": "Rafta: {spread}",
    "Reward": "Ödül",
    "Belongs to": "Ait olduğu",
    "Rarity": "Nadirlik",
    "Chance": "Şans",
    "You": "Sende",
    "(unresolved)": "(çözümlenemedi)",

    # -- choosing the key ----------------------------------------------------
    "Test the key": "Tuşu dene",
    "Cancelled.": "İptal edildi.",
    "Cancel": "İptal",
    "Stop testing": "Denemeyi durdur",
    "Press the key you want to use, now. {key} cancels.":
        "Kullanmak istediğin tuşa şimdi bas. İptal tuşu: {key}.",
    "Choose a key first.": "Önce bir tuş seç.",
    "Press {key} now to check that it arrives.":
        "Ulaştığını görmek için şimdi {key} tuşuna bas.",
    "Received {name}. This key arrives.": "Alındı: {name}. Bu tuş ulaşıyor.",
    "That was {name}; the hotkey is {key}. Press {key}.":
        "Bu {name} tuşuydu; kısayol tuşu {key}. {key} tuşuna bas.",
    "Could not save the key: {error}": "Tuş kaydedilemedi: {error}",
    "{name} is saved. Press it now to check that it arrives.":
        "{name} kaydedildi. Ulaştığını görmek için şimdi ona bas.",
    '{problem} Setup, "Keyboard access", says what to do.':
        "{problem} Ne yapılacağını Kurulum sayfasındaki “Klavye erişimi” söyler.",
    "No key was pressed. Try again.":
        "Hiçbir tuşa basılmadı. Tekrar dene.",
    'No key was pressed. Press "Test the key" to try again.':
        "Hiçbir tuşa basılmadı. Tekrar denemek için “Tuşu dene” düğmesine bas.",
    "python-evdev is not installed, so keys cannot be read":
        "python-evdev kurulu değil, bu yüzden tuşlar okunamıyor",
    "cannot list input devices ({error})":
        "giriş aygıtları listelenemiyor ({error})",
    "no readable input device — is this account in the 'input' group?":
        "okunabilir giriş aygıtı yok — bu hesap 'input' grubunda mı?",
    "Game window not found (class {name}).":
        "Oyun penceresi bulunamadı (sınıf {name}).",

    # -- the overlay ---------------------------------------------------------
    "The overlay could not open its socket: {error}":
        "Overlay soketini açamadı: {error}",
    "The overlay reported: {message}": "Overlay bildirdi: {message}",
    "The overlay helper could not be started ({program}): {error}":
        "Overlay yardımcısı başlatılamadı ({program}): {error}",
    "The overlay helper did not answer within {seconds} seconds.":
        "Overlay yardımcısı {seconds} saniye içinde yanıt vermedi.",
    "The overlay helper stopped: {reason}": "Overlay yardımcısı durdu: {reason}",
    "The overlay helper stopped (exit code {code}).":
        "Overlay yardımcısı durdu (çıkış kodu {code}).",
    "The overlay helper ended before it connected.":
        "Overlay yardımcısı bağlanmadan kapandı.",
    "The overlay helper did not confirm in time.":
        "Overlay yardımcısı zamanında onay vermedi.",

    # -- calibrating ---------------------------------------------------------
    "Click the picture, then fit with the keyboard: arrow keys move by 1 pixel (with Ctrl by 10), Shift + arrows change the size, Alt + Left/Right change the gap between the cards, Tab switches between the red card and the green name band (Ctrl + Tab leaves the picture). The three small windows below the picture show the card's corner, the gap and the band's corner at 4x.":
        "Görüntüye tıkla, sonra klavyeyle ayarla: ok tuşları 1 piksel kaydırır (Ctrl ile 10), Shift + oklar boyutu değiştirir, Alt + Sol/Sağ kartlar arasındaki boşluğu değiştirir, Tab kırmızı kart ile yeşil ad şeridi arasında geçer (Ctrl + Tab görüntüden çıkar). Görüntünün altındaki üç küçük pencere kartın köşesini, boşluğu ve şeridin köşesini 4x büyütmeyle gösterir.",
    "Calibrate the reward regions": "Ödül bölgelerini kalibre et",
    "Use the measured values": "Ölçülen değerleri kullan",
    "Remove your own reward-row values from config.toml, so the values measured for the program apply again.":
        "Kendi ödül sırası değerlerini config.toml dosyasından siler; böylece program için ölçülen değerler yeniden geçerli olur.",
    "Adjusting:": "Ayarlanan:",
    "the red card": "kırmızı kart",
    "the green name band": "yeşil ad şeridi",
    "Gap between cards:": "Kartlar arası boşluk:",
    "Cards on this screen:": "Bu ekrandaki kart sayısı:",
    "Capture the game window": "Oyun penceresini yakala",
    "Load a screenshot...": "Ekran görüntüsü yükle...",
    "Start from the current regions": "Mevcut bölgelerden başla",
    "Put the red card, the gap and the green band where the regions in effect now lie, to fit them from there.":
        "Kırmızı kartı, boşluğu ve yeşil şeridi şu an geçerli bölgelerin yerine koyar; ayarı oradan yaparsın.",
    "Read the names": "Adları oku",
    "Crop the name regions out of this picture and read them, so the regions can be checked here rather than mid-mission.":
        "Ad bölgelerini bu görüntüden kesip okur; böylece bölgeleri görev ortasında değil burada kontrol edersin.",
    "Mark again": "Yeniden işaretle",
    "Save": "Kaydet",
    "Close": "Kapat",
    "No picture yet.": "Henüz görüntü yok.",
    'A picture comes from a relic run: do one, press {key} on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "Görüntü bir relik görevinden gelir: bir görev yap, ödül ekranında {key} tuşuna bas ve buraya dön. Bu pencere o ekranı “Son ödül ekranını kullan” olarak sunar.",
    'A picture comes from a relic run: do one, press your hotkey (see Setup) on the reward screen, and come back here. This dialog then offers that screen as "Use the last reward screen".':
        "Görüntü bir relik görevinden gelir: bir görev yap, ödül ekranında kısayol tuşuna bas (bkz. Kurulum) ve buraya dön. Bu pencere o ekranı “Son ödül ekranını kullan” olarak sunar.",
    'Or, with Warframe open on a reward screen, "Capture the game window"; or "Load a screenshot..." of the game window alone.':
        "Ya da Warframe bir ödül ekranında açıkken “Oyun penceresini yakala”; veya yalnızca oyun penceresinin görüntüsü için “Ekran görüntüsü yükle...”.",
    "Calibrating is only needed when the names come out wrong. The default regions are measured for a 16:9 window.":
        "Kalibrasyon yalnızca adlar yanlış çıktığında gerekir. Varsayılan bölgeler 16:9 pencere için ölçülmüştür.",
    "Use the last reward screen ({age})": "Son ödül ekranını kullan ({age})",
    "it could not be read at all": "hiç okunamadı",
    "{recognised} of {total} names were recognised":
        "{total} addan {recognised} tanesi tanındı",
    "The last reward screen the hotkey read ({age}; {how}). It is the whole game window, kept in memory only.":
        "Kısayol tuşunun okuduğu son ödül ekranı ({age}; {how}). Oyun penceresinin tamamıdır, yalnızca bellekte tutulur.",
    "Game not found": "Oyun bulunamadı",
    "No window of class {name} is open.\n\nOpen Warframe on a reward screen, or load a screenshot instead.":
        "{name} sınıfında açık pencere yok.\n\nWarframe'i bir ödül ekranında aç veya bunun yerine bir ekran görüntüsü yükle.",
    "Capture failed": "Yakalama başarısız",
    "The game window, captured just now.": "Oyun penceresi, az önce yakalandı.",
    "A screenshot of a reward screen": "Bir ödül ekranının ekran görüntüsü",
    "Images (*.png *.jpg *.jpeg *.bmp);;All files (*)":
        "Görüntüler (*.png *.jpg *.jpeg *.bmp);;Tüm dosyalar (*)",
    "Image too large": "Görüntü çok büyük",
    "Not an image": "Görüntü değil",
    "Could not read {path}.": "{path} okunamadı.",
    "Loaded from {path}.": "Yüklendiği yer: {path}.",
    "The game window is {window} and this picture is {picture}.":
        "Oyun penceresi {window}, bu görüntü ise {picture}.",
    "This picture is {picture}, which is not the shape of a game window (the game is not running, so it cannot be compared with it).":
        "Bu görüntü {picture}; bu bir oyun penceresinin biçimi değil (oyun çalışmıyor, bu yüzden onunla karşılaştırılamıyor).",
    "{problem} The regions are measured as fractions of the game window, so the picture must show the game and nothing else — not the whole desktop, not a second monitor, not a window frame. Take the screenshot of the game window alone, or use the last reward screen instead.":
        "{problem} Bölgeler oyun penceresinin oranları olarak ölçülür; bu yüzden görüntüde oyundan başka bir şey olmamalı — masaüstünün tamamı, ikinci monitör veya pencere çerçevesi olmamalı. Yalnızca oyun penceresinin ekran görüntüsünü al ya da bunun yerine son ödül ekranını kullan.",
    "Mark the leftmost reward card": "En soldaki ödül kartını işaretle",
    "Drag a box around the whole first reward on the left - artwork and name, without the coloured bar below it. The name band (green) and the other cards (orange) appear at once; then fit them with the keys.":
        "Soldaki ilk ödülün tamamını - görseli ve adı, altındaki renkli şerit olmadan - bir kutuyla çevir. Ad şeridi (yeşil) ve diğer kartlar (turuncu) hemen görünür; sonra tuşlarla ayarla.",
    "Fit it, then save": "Ayarla, sonra kaydet",
    "{key}: yours {value}, measured {builtin}":
        "{key}: seninki {value}, ölçülen {builtin}",
    "The tool is using your own calibration from config.toml, not the measured values:\n{lines}":
        "Program ölçülen değerleri değil, config.toml dosyasındaki kendi kalibrasyonunu kullanıyor:\n{lines}",
    "Use the measured values?": "Ölçülen değerler kullanılsın mı?",
    "These lines are removed from [regions.reward] in\n{path}:\n\n{lines}":
        "Bu satırlar şu dosyada [regions.reward] bölümünden silinir:\n{path}\n\n{lines}",
    "A tile width of {value} of the window is unusual. Four tiles should span roughly half the screen.":
        "Kutucuk genişliğinin pencerenin {value} kadarı olması alışılmadık. Dört kutucuk ekranın kabaca yarısını kaplamalı.",
    "The row would be centred at {value}, which is a long way off centre. Did the first box land on the leftmost tile?":
        "Sıranın ortası {value} konumunda olurdu; bu merkezden çok uzak. İlk kutuyu en soldaki kutucuğa mı çizdin?",
    'The red frame is the first card, the orange ones the rest of the row, the green band is where the names are read (both lines of a wrapped name). Check the numbers below, then "Read the names" and save.':
        "Kırmızı çerçeve ilk kart, turuncular sıranın geri kalanı, yeşil şerit adların okunduğu yer (iki satıra bölünen adın her iki satırı). Aşağıdaki sayıları kontrol et, sonra “Adları oku” ve kaydet.",
    "card x {x}, y {y}, {w} x {h} px  ·  gap {gap} px  ·  name band y {band_y}, {band_height} px high  (picture {width} x {height})":
        "kart x {x}, y {y}, {w} x {h} px  ·  boşluk {gap} px  ·  ad şeridi y {band_y}, yükseklik {band_height} px  (görüntü {width} x {height})",
    "Reading...": "Okunuyor...",
    "Could not read: {error}": "Okunamadı: {error}",
    "(nothing)": "(hiçbir şey)",
    "{problem}\n\nSave these regions anyway?":
        "{problem}\n\nBu bölgeler yine de kaydedilsin mi?",
    "Saved": "Kaydedildi",
    "The reward regions are written to config.toml and are in effect now. Press the hotkey on a reward screen to check them.":
        "Ödül bölgeleri config.toml dosyasına yazıldı ve artık geçerli. Kontrol etmek için bir ödül ekranında kısayol tuşuna bas.",

    # -- the Fissures page ---------------------------------------------------
    "What is open right now, and which relic on your shelf is worth taking into it.":
        "Şu an neler açık ve rafındaki hangi relik buna değer.",
    "{hours} h {minutes}": "{hours} sa {minutes}",
    "{minutes} min": "{minutes} dk",
    "Every era": "Tüm çağlar",
    "All boards": "Tüm panolar",
    "Open now": "Şu an açık",
    "Open now — unavailable": "Şu an açık — erişilemiyor",
    "Open now — nothing current": "Şu an açık — güncel bir şey yok",
    "The fissure board could not be read: {error}\n\nIt will be asked again in a couple of minutes. Everything else on this page comes from your own database and is unaffected.":
        "Çatlak panosu okunamadı: {error}\n\nBirkaç dakika sonra tekrar sorulacak. Bu sayfadaki diğer her şey kendi veritabanından gelir ve etkilenmez.",
    "Reading the board…": "Pano okunuyor…",
    "No fissure is open right now.": "Şu an açık çatlak yok.",
    "Era": "Çağ",
    "Node": "Düğüm",
    "Mission": "Görev",
    "Board": "Pano",
    "Ends in": "Kalan süre",
    "Normal": "Normal",
    "Steel Path": "Çelik Yol",
    "Void Storms": "Void Fırtınaları",
    "Takes a relic of any era": "Her çağdan relik kabul eder",
    "Short run — ten reactant and out": "Kısa görev — on reaktan ve bitti",
    "Refresh the board": "Panoyu yenile",
    "The service caches for two minutes, so asking faster than that returns the same answer.":
        "Servis iki dakikalık önbellek tutar; daha sık sormak aynı yanıtı döndürür.",
    "Chance: how likely one opening gives you a part you still need. At Radiant: the same chance if the relic were refined to Radiant. Refining raises the chance of the rare part and lowers the common ones, so it helps only when what you need is the rare part.":
        "Şans: tek bir açılışın hâlâ ihtiyacın olan bir parça verme olasılığı. Göz Alıcı'da: relik Göz Alıcı seviyesine geliştirilirse aynı olasılık. Geliştirme nadir parçanın şansını artırır, yaygınlarınkini düşürür; yani yalnızca ihtiyacın olan nadir parçaysa işe yarar.",
    "Held": "Sende",
    "Refinement": "Geliştirme",
    "At Radiant": "Göz Alıcı'da",
    "What you want from it": "Ondan istediğin",
    "Vaulted — no more of these will drop": "Kasada — artık yenisi düşmeyecek",
    "How likely one opening gives a part you still need.":
        "Tek bir açılışın hâlâ ihtiyacın olan bir parça verme olasılığı.",
    "The chance of a part you still need if this relic were refined to Radiant.":
        "Bu relik Göz Alıcı seviyesine geliştirilirse hâlâ ihtiyacın olan bir parçanın çıkma olasılığı.",
    "The rare part you want goes from {now} to {after}.":
        "İstediğin nadir parçanın şansı: {now} → {after}.",
    "+{count} more": "+{count} tane daha",
    "Click a relic to see everything it drops":
        "Verdiği her şeyi görmek için bir reliğe tıkla",
    "no sources.fissures_url is configured": "sources.fissures_url ayarlanmamış",
    "{host} answered {code}": "{host} şu yanıtı verdi: {code}",
    "{host} did not answer with JSON": "{host} JSON ile yanıt vermedi",
    "the fissure list came back empty": "çatlak listesi boş döndü",
    "warframestat.us is behind - its board still lists a fissure that ended {minutes} minutes ago, so the fissures opened since are missing from it":
        "warframestat.us geride - panosunda hâlâ {minutes} dakika önce biten bir çatlak var, yani o zamandan beri açılan çatlaklar eksik",
    "warframestat.us is serving an expired board — its newest fissure ended {minutes} minutes ago":
        "warframestat.us süresi dolmuş bir pano sunuyor — en yeni çatlağı {minutes} dakika önce bitti",

    # -- the Plan page -------------------------------------------------------
    "Ranked by vault status, then how close a set is, then ducats.":
        "Sıralama: önce kasa durumu, sonra setin tamamlanmaya yakınlığı, sonra Ducats.",
    "Click an item to see what it needs and what drops it":
        "Neye ihtiyacı olduğunu ve neyin verdiğini görmek için bir eşyaya tıkla",
    "Nothing to plan yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.":
        "Henüz planlanacak bir şey yok: oyun verisi indirilmedi. Kurulum'u (sol altta) aç ve “Oyun verisini indir” düğmesine bas.",
    "Nothing to plan yet. Record your inventory on the Import page, or add items by hand under Collection → Add and correct.":
        "Henüz planlanacak bir şey yok. Envanterini İçe aktar sayfasında kaydet veya eşyaları Koleksiyon → Ekle ve düzelt altından elle ekle.",
    "Mastered — {mastered} of {total} tracked items":
        "Ustalaşılan — takip edilen {total} eşyadan {mastered} tanesi",
    "Mastery is kept when an item is sold, so this counts what has been levelled rather than what is held. The farming sections below leave mastered sets out; the missing-pieces list keeps them, dimmed.":
        "Eşya satılınca ustalık korunur, bu yüzden burada elindekiler değil, seviye atlatılanlar sayılır. Aşağıdaki toplama bölümleri ustalaşılmış setleri dışarıda bırakır; eksik parçalar listesi onları soluk olarak tutar.",
    "Pieces you still need — {count}": "Hâlâ ihtiyacın olan parçalar — {count}",
    "Pieces you still need — {shown} of {count}": "Hâlâ ihtiyacın olan parçalar — {shown}/{count}",
    'Every part missing from a set you have started. Sorted by how close the set is, so the top of the list is what finishes something. Sets whose mastery is already banked are dimmed and sort last at equal distance. Filters combine — two chips means both, so "Vaulted" plus "Finishes a set" is the short list worth acting on.':
        "Başladığın setlerde eksik olan her parça. Setin tamamlanmaya yakınlığına göre sıralı; listenin başındakiler bir şeyi bitirir. Ustalığı alınmış setler soluktur ve eşit uzaklıkta sona sıralanır. Filtreler birleşir — iki etiket ikisi birden demek; yani “Kasada” artı “Seti bitirir” harekete geçmeye değer kısa listedir.",
    "Every set you have started is complete.": "Başladığın her set tamam.",
    "Filter by item or part name": "Eşya veya parça adına göre filtrele",
    "Finishes a set": "Seti bitirir",
    "Mastery still open": "Ustalık açık",
    "Vaulted": "Kasada",
    "Mastery already banked": "Ustalık alınmış",
    "Everything": "Her şey",
    "Part": "Parça",
    "Set": "Set",
    "Need": "Gerekli",
    "Vault": "Kasa",
    "Relics held": "Eldeki relik",
    "available": "erişilebilir",
    "Category": "Kategori",
    "Pieces": "Parçalar",
    "Built it?": "Ürettin mi?",
    "Built it": "Ürettim",
    "Take the pieces off the shelf and put a copy in the arsenal.":
        "Parçaları raftan alır ve cephaneliğe bir kopya koyar.",
    "Click a set to see its pieces, or a heading to reorder them":
        "Parçalarını görmek için bir sete, sıralamak için bir başlığa tıkla",
    "No pieces of this set are recorded, so there is nothing for the foundry to take.":
        "Bu setin hiçbir parçası kayıtlı değil, atölyenin alacağı bir şey yok.",
    "The foundry takes these:\n\n{listing}\n\n{name} goes into the arsenal. Mastery comes later — a fresh build is rank 0 and the profile import notices when it reaches 30.":
        "Atölye bunları alır:\n\n{listing}\n\n{name} cephaneliğe girer. Ustalık sonra gelir — yeni üretilen eşya 0. seviyededir ve 30'a ulaştığında profil içe aktarması bunu fark eder.",

    # -- kept pictures and the grid measurement ------------------------------
    "No pictures yet": "Henüz görüntü yok",
    "{pictures}, {day}": "{pictures}, {day}",
    "{pictures}, {first} to {last}": "{pictures}, {first} – {last}",
    "{missing} of {columns} columns carried no readable text in the sampled row":
        "örneklenen satırda {columns} sütundan {missing} tanesinde okunabilir metin yoktu",
    "column pitch varied by {spread:.0f}px across frames — the recording may be scaled inconsistently":
        "sütun aralığı kareler arasında {spread:.0f}px değişti — kayıt tutarsız ölçeklenmiş olabilir",

    # -- settings, overlays, updates, profile and pictures ------------------
    "All files (*)": "Tüm dosyalar (*)",
    "Dark": "Koyu",
    "Light": "Açık",
    "Reward overlay": "Ödül overlay'i",
    "After you press the hotkey on the reward screen, the recommendation is drawn over the game itself: a frame and TAKE THIS on the card to take, and a few lines under the player names of every card (platinum price, ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick shows on it. It goes away with the reward screen, after 15 seconds at the latest. While it is shown, the desktop notification is not sent. The Rewards page stays as it is. The preview in this card shows the overlay in the chosen colours.":
        "Ödül ekranında kısayol tuşuna bastıktan sonra öneri doğrudan oyunun üzerine çizilir: alınacak kartta bir çerçeve ve BUNU AL, her kartın oyuncu adlarının altında da kendi arka planında birkaç satır (Platinum fiyatı, Ducats, ustalık, eksikler). Oyunda aldığın karta tıkla, üzerinde bir onay işareti belirir. Ödül ekranıyla birlikte, en geç 15 saniye sonra kaybolur. Gösterildiği sürece masaüstü bildirimi gönderilmez. Ödüller sayfası olduğu gibi kalır. Bu karttaki önizleme overlay'i seçilen renklerle gösterir.",
    "Show the recommendation over the game": "Öneriyi oyunun üzerinde göster",
    "Count the card I click as my pick": "Tıkladığım kartı seçimim say",
    "Count your own card (the leftmost) when you click none":
        "Hiçbirine tıklamazsan kendi kartını (en soldakini) say",
    "If the reward screen closes and you clicked no card, you get the reward of your own relic, the leftmost card, and it is recorded (undo on the Rewards page). Switch this off if you choose with the keyboard or a controller: the tool sees no click then.":
        "Ödül ekranı kapanır ve hiçbir karta tıklamamışsan kendi kalıntının ödülünü, yani en soldaki kartı alırsın ve bu kaydedilir (Ödüller sayfasında geri alınabilir). Klavye veya oyun kumandasıyla seçiyorsan bunu kapat: araç o zaman tıklama görmez.",
    "While the overlay is up, left clicks in the game are read to see which card you click. A tick shows on it, the last card you click counts, and it is recorded when the overlay goes away (undo on the Rewards page). Nothing is sent to the game and nothing is stored but the card.":
        "Overlay açıkken hangi karta tıkladığını görmek için oyundaki sol tıklar okunur. Üzerinde bir onay işareti belirir, son tıkladığın kart sayılır ve overlay kaybolunca kaydedilir (Ödüller sayfasında geri alınabilir). Oyuna hiçbir şey gönderilmez ve karttan başka hiçbir şey saklanmaz.",
    "Colours": "Renkler",
    "Red frame, green text": "Kırmızı çerçeve, yeşil yazı",
    "Orange frame, blue text (colour-blind safe)":
        "Turuncu çerçeve, mavi yazı (renk körlüğüne uygun)",
    "Theme {name}": "Tema {name}",
    "Custom colours": "Özel renkler",
    "The colours of the overlay, as the preview shows them. With Custom colours every part has a field of its own. Applies the next time the overlay is drawn. The colour for the best value of a line is also used on the Rewards page.":
        "Önizlemede görüldüğü gibi overlay renkleri. Özel renkler seçiliyken her bölümün kendi alanı olur. Overlay bir sonraki çizilişinde uygulanır. Bir satırın en iyi değer rengi Ödüller sayfasında da kullanılır.",
    "Frame of the card to take": "Alınacak kartın çerçevesi",
    "Best value of a line": "Satırın en iyi değeri",
    "Best value of a line (also on the Rewards page)":
        "Satırın en iyi değeri (Ödüller sayfasında da)",
    "Also the colour of the best values on the Rewards page.":
        "Ödüller sayfasındaki en iyi değerlerin de rengi.",
    "Other lines": "Diğer satırlar",
    "Background of the lines": "Satırların arka planı",
    "Tick on your pick": "Seçimindeki onay işareti",
    "Preview with made-up cards, on a bright picture (left) and a dark one (right).":
        "Uydurma kartlarla önizleme; açık görüntü (solda) ve koyu görüntü (sağda).",
    "Example Prime Blueprint": "Örnek Prime Kalıbı",
    "Sample Prime Barrel": "Numune Prime Namlusu",
    "Practice Prime Systems": "Deneme Prime Sistemleri",
    "Test Prime Receiver": "Test Prime Sürgüsü",
    "Pick the colour in a dialog": "Rengi bir pencereden seç",
    "Show over the last reward screen": "Son ödül ekranının üzerinde göster",
    "Draws the last reading over the game window for 5 seconds, without checking that the reward screen is still up":
        "Ödül ekranının hâlâ açık olup olmadığına bakmadan son okumayı 5 saniyeliğine oyun penceresinin üzerine çizer",
    "Palette grid": "Palet ızgarası",
    "Lays a grid with the letters A to E and the numbers 1 to 18 over the colour palette in the Arsenal, so you can name a cell (for example B7) instead of counting. Put the palette on screen, press Start, then align the grid once; it stays where you lock it.":
        "Cephanelikteki renk paletinin üzerine A'dan E'ye harfli ve 1'den 18'e sayılı bir ızgara koyar; böylece saymak yerine bir hücreyi (örneğin B7) söyleyebilirsin. Paleti ekrana getir, Başlat'a bas, sonra ızgarayı bir kez hizala; kilitlediğin yerde kalır.",
    "While aligning: drag the grid with the left mouse button. Drag the yellow square at the bottom right, or hold Shift while dragging, to change its size. The arrow keys move it by 1 pixel, with Shift they change the size; hold Ctrl for 10 pixels. Enter or a double click locks it where it is, Esc takes back what you changed.":
        "Hizalarken: ızgarayı farenin sol düğmesiyle sürükle. Boyutunu değiştirmek için sağ alttaki sarı kareyi sürükle veya sürüklerken Shift'i basılı tut. Ok tuşları 1 piksel kaydırır, Shift ile boyutu değiştirir; 10 piksel için Ctrl'yi basılı tut. Enter veya çift tıklama olduğu yerde kilitler, Esc değişikliğini geri alır.",
    "Start": "Başlat",
    "Stop": "Durdur",
    "Unlock": "Kilidi aç",
    "Align the grid again": "Izgarayı yeniden hizala",
    "Lock": "Kilitle",
    "Keep the grid where it is; clicks go through again":
        "Izgarayı yerinde tutar; tıklamalar yine içinden geçer",
    "Reset position": "Konumu sıfırla",
    "Forget the stored position and align the grid anew":
        "Kayıtlı konumu unutur ve ızgarayı yeniden hizalar",
    "Cell names": "Hücre adları",
    "Write each cell's name into the cell": "Her hücrenin adını hücreye yazar",
    "Font size": "Yazı boyutu",
    " pt": " pt",
    "Line opacity": "Çizgi opaklığı",
    "Could not save": "Kaydedilemedi",
    "Use a colour like {example}.": "{example} gibi bir renk kullan.",
    "Hard to read on a light picture.": "Açık bir görüntüde okunması zor.",
    "Hard to read on the background of the lines.":
        "Satırların arka planında okunması zor.",
    "Close to the colour of the other lines: the best value will not stand out.":
        "Diğer satırların rengine yakın: en iyi değer öne çıkmaz.",
    "Hard to read on the cards of the Rewards page.":
        "Ödüller sayfasındaki kartlarda okunması zor.",
    "Best values in this colour are hard to read on the cards of the Rewards page.":
        "Bu renkteki en iyi değerler Ödüller sayfasındaki kartlarda zor okunur.",
    "The reward screen is gone.": "Ödül ekranı kapandı.",
    "Time is up.": "Süre doldu.",
    "Hidden.": "Gizlendi.",
    "Stopped.": "Durduruldu.",
    "Not shown.": "Gösterilmedi.",
    "The overlay could not be shown.": "Overlay gösterilemedi.",
    "No reward screen has been read yet. Press the hotkey on one first.":
        "Henüz hiçbir ödül ekranı okunmadı. Önce birinde kısayol tuşuna bas.",
    "Not shown": "Gösterilmedi",
    "The last reading found nothing to show.":
        "Son okumada gösterilecek bir şey bulunmadı.",
    "The game window was not found.": "Oyun penceresi bulunamadı.",
    "Showing for 5 seconds.": "5 saniyeliğine gösteriliyor.",
    "Aligning at {where}": "Hizalanıyor: {where}",
    "The position could not be stored: {error}":
        "Konum kaydedilemedi: {error}",
    "Shown, locked at {where}": "Gösteriliyor, kilitli: {where}",
    "Shown over the game.": "Oyunun üzerinde gösteriliyor.",
    "Rewards page": "Ödüller sayfası",
    "unavailable: {error}": "kullanılamıyor: {error}",
    "Log files: {folder} (one per week, the last {weeks} are kept)":
        "Günlük dosyaları: {folder} (haftada bir tane, son {weeks} tanesi saklanır)",
    "Create report": "Rapor oluştur",
    "Open reports folder": "Rapor klasörünü aç",
    "Diagnostic reports: {folder} ({count} saved, the last {keep} are kept). One text file to pass on when something is wrong; nothing is sent.":
        "Tanılama raporları: {folder} ({count} kayıtlı, son {keep} tanesi saklanır). Bir sorun olduğunda iletilecek tek bir metin dosyası; hiçbir şey gönderilmez.",
    "Written: {name}": "Yazıldı: {name}",
    "The report could not be written:\n{message}":
        "Rapor yazılamadı:\n{message}",
    "Cannot create {folder}:\n{error}": "{folder} oluşturulamıyor:\n{error}",
    "Reward regions: measured values": "Ödül bölgeleri: ölçülen değerler",
    "Reward regions: your own calibration in config.toml ({count} values)":
        "Ödül bölgeleri: config.toml dosyasındaki kendi kalibrasyonun ({count} değer)",
    "Detection failed": "Algılama başarısız",
    "Could not query X11 windows:\n{error}":
        "X11 pencereleri sorgulanamadı:\n{error}",
    "No viewable windows found.": "Görüntülenebilir pencere bulunamadı.",
    "Not a key name": "Tuş adı değil",
    "A piece your collection still needs": "Koleksiyonunun hâlâ ihtiyaç duyduğu parça",
    "Missing from a set you have not mastered yet, against a duplicate or a piece of a set you already mastered. Lines above this one weigh every reward, lines below it tell the two kinds apart as before.":
        "Henüz ustalaşmadığın bir sette eksik olan parça; kopyaya veya zaten ustalaştığın bir setin parçasına karşı. Bunun üstündeki satırlar her ödülü tartar, altındakiler iki türü eskisi gibi ayırır.",
    "Hard to get any other way": "Başka yolla elde etmesi zor",
    "Few or no relics left that drop it, and you hold few or none.":
        "Onu veren relik az veya hiç kalmadı ve sende çok az veya hiç yok.",
    "Taking it leaves the set with nothing missing.":
        "Alırsan sette eksik kalmaz.",
    "How far the set already is": "Setin ne kadar ilerlediği",
    "More pieces of its set in hand beats fewer.":
        "Setin parçalarından elinde ne kadar çok varsa o kadar iyi.",
    "Item type": "Eşya türü",
    "Warframe, weapon and so on, by the numbers below.":
        "Warframe, silah vb.; aşağıdaki sayılara göre.",
    "Smaller set": "Küçük set",
    "Fewer pieces to collect for the same progress.":
        "Aynı ilerleme için daha az parça toplamak gerekir.",
    "Fewer relics drop it": "Daha az relik veriyor",
    "Harder to come back for later.": "Sonradan geri dönmek daha zor.",
    "Rarer drop": "Daha nadir düşüş",
    "Rare before uncommon before common.": "Nadir, az bulunurdan; az bulunur, yaygından önce gelir.",
    "More ducats": "Daha çok Ducats",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set (duplicates, pieces of a mastered set); above it for every reward.":
        "“Koleksiyonunun hâlâ ihtiyaç duyduğu parça” satırının altındaysa yalnızca sete bir şey katmayan ödüller için geçerli (kopyalar, ustalaşılmış setin parçaları); üstündeyse her ödül için.",
    "More platinum": "Daha çok Platinum",
    "Below \"A piece your collection still needs\" only for rewards that add nothing to a set; above it for every reward. A price counts once it is known, so the recommendation can still change a moment after the reading. Needs \"Look up platinum prices for the reward screen\".":
        "“Koleksiyonunun hâlâ ihtiyaç duyduğu parça” satırının altındaysa yalnızca sete bir şey katmayan ödüller için; üstündeyse her ödül için. Fiyat öğrenildiğinde hesaba katılır, bu yüzden öneri okumadan biraz sonra değişebilir. “Ödül ekranı için Platinum fiyatlarına bak” açık olmalı.",
    "Platinum prices": "Platinum fiyatları",
    "Look up platinum prices for the reward screen":
        "Ödül ekranı için Platinum fiyatlarına bak",
    "Order of the recommendation": "Öneri sıralaması",
    "When the Rewards page compares two options, the first line of this list that tells them apart decides. Line 1 matters most. Forma is always last.":
        "Ödüller sayfası iki seçeneği karşılaştırırken onları ayıran listedeki ilk satır belirler. En önemlisi 1. satır. Forma her zaman sondadır.",
    "Matters more": "Daha önemli",
    "Matters less": "Daha az önemli",
    "Item type: 1 comes first. The same number means the same weight. A type that is not listed counts as Anything else.":
        "Eşya türü: 1 önce gelir. Aynı sayı aynı ağırlık demektir. Listede olmayan tür “Diğer her şey” sayılır.",
    "Anything else": "Diğer her şey",
    "Reset to default": "Varsayılana sıfırla",
    "Quick missions": "Hızlı görevler",
    "The Fissures page marks these mission types in green: short runs, ten reactant and out. Void Storms never count as quick.":
        "Çatlaklar sayfası bu görev türlerini yeşil işaretler: kısa görevler, on reaktan ve bitti. Void Fırtınaları hiçbir zaman hızlı sayılmaz.",
    "Delete my inventory...": "Envanterimi sil...",
    "Delete everything...": "Her şeyi sil...",
    "Delete your inventory?": "Envanterin silinsin mi?",
    "Delete my inventory": "Envanterimi sil",
    "Nothing deleted": "Hiçbir şey silinmedi",
    "The inventory could not be deleted:\n{error}":
        "Envanter silinemedi:\n{error}",
    "There was nothing to back up.": "Yedeklenecek bir şey yoktu.",
    "The backup is in the trash as {name}. To use it, drag it out of the trash into your home folder first.":
        "Yedek çöp kutusunda, adı: {name}. Kullanmak için önce çöp kutusundan ana klasörüne sürükle.",
    "The trash was not available; the backup is at\n{path}":
        "Çöp kutusu kullanılamadı; yedek şurada:\n{path}",
    "Inventory deleted": "Envanter silindi",
    "Update running": "Güncelleme sürüyor",
    "The game data is being updated. Wait until it has finished, then delete.":
        "Oyun verisi güncelleniyor. Bitene kadar bekle, sonra sil.",
    "Delete everything?": "Her şey silinsin mi?",
    "Delete everything": "Her şeyi sil",
    "Not everything was deleted": "Her şey silinemedi",
    "{error}\n\nThe tracker starts again now with what is left.":
        "{error}\n\nProgram kalanlarla şimdi yeniden başlıyor.",
    "How the tracker looks, the game data behind the recommendations, how a reward screen is captured and what counts as a quick fissure. First-time steps are on the Setup page.":
        "Programın görünümü, önerilerin dayandığı oyun verisi, ödül ekranının nasıl yakalandığı ve neyin hızlı çatlak sayıldığı. İlk adımlar Kurulum sayfasında.",
    "{source}   ·   Version {number}   ·   {build}   ·   {time}":
        "{source}   ·   Sürüm {number}   ·   {build}   ·   {time}",
    "What's new": "Yenilikler",
    "Appearance": "Görünüm",
    "Capture": "Yakalama",
    "Reset": "Sıfırla",
    "Theme": "Tema",
    "Text size": "Metin boyutu",
    "{size} pt": "{size} pt",
    "Dismissed readings": "Yok sayılan okumalar",
    "Forget all": "Hepsini unut",
    "Ask about these readings again on the next import.":
        "Bir sonraki içe aktarmada bu okumaları yeniden sor.",
    "The database could not be read — use Update now below to rebuild it.":
        "Veritabanı okunamadı — yeniden oluşturmak için aşağıdaki Şimdi güncelle düğmesini kullan.",
    "{count} reading(s) dismissed during past imports":
        "Önceki içe aktarmalarda yok sayılan okuma: {count}",
    "none yet": "henüz yok",
    "Dismissals cleared": "Yok saymalar temizlendi",
    "Forgot {count} dismissed reading(s). The next import will ask about them again.":
        "Yok sayılan {count} okuma unutuldu. Bir sonraki içe aktarma bunları yeniden soracak.",
    "config: {path}": "config: {path}",
    "Reference data": "Referans verisi",
    "Checking...": "Kontrol ediliyor...",
    "Update the reference data by itself, once a day":
        "Referans verisini günde bir kez kendiliğinden güncelle",
    "Update now": "Şimdi güncelle",
    "Force re-download": "Yeniden indirmeye zorla",
    "Manifests unchanged ({count} in index) — nothing to download.":
        "Oyun dosyaları değişmedi (dizinde {count}) — indirilecek bir şey yok.",
    "Automatic (from the game's log)": "Otomatik (oyun günlüğünden)",
    "{language} (not tried on a real game)": "{language} (gerçek bir oyunda denenmedi)",
    "Game language": "Oyun dili",
    "The game is set to": "Oyunun ayarlı olduğu dil",
    "This decides how the reward screen is read and how its rewards are named, not the language of the tracker's own texts. It applies to the next reading. The names of another language come with the next game data update.":
        "Bu, ödül ekranının nasıl okunduğunu ve ödüllerin nasıl adlandırıldığını belirler; programın kendi metinlerinin dilini değil. Bir sonraki okumada geçerli olur. Başka bir dilin adları bir sonraki oyun verisi güncellemesiyle gelir.",
    "Interface language": "Arayüz dili",
    "The tracker is in": "Programın dili",
    "Automatic (the system's language)": "Otomatik (sistemin dili)",
    "{language} (translated by machine, not proofread)":
        "{language} (makine çevirisi, düzeltme okuması yapılmadı)",
    "This decides the language of the tracker's own window, overlay and messages; the names of things in the game follow the game language below. It is read when the tracker starts.":
        "Bu, programın kendi penceresinin, overlay'inin ve mesajlarının dilini belirler; oyundaki şeylerin adları aşağıdaki oyun dilini izler. Program başlarken okunur.",
    "Restart now": "Şimdi yeniden başlat",
    "After a restart the tracker is in {language}.":
        "Yeniden başlatınca programın dili: {language}.",
    "The game data is being updated. Wait until it has finished, then restart.":
        "Oyun verisi güncelleniyor. Bitene kadar bekle, sonra yeniden başlat.",
    "Restart the tracker?": "Program yeniden başlatılsın mı?",
    "What the Import page has read and not yet written is lost.":
        "İçe aktar sayfasında okunup henüz yazılmamış olanlar kaybolur.",
    "Restart": "Yeniden başlat",
    "the answer is larger than {limit} bytes":
        "yanıt {limit} bayttan büyük",
    "set by the variable {name}, which wins over the setting":
        "{name} değişkeniyle ayarlanmış; o, ayardan önceliklidir",
    "chosen in Settings": "Ayarlar'da seçildi",
    "the system's language": "sistemin dili",
    "default, the system's language is none the tracker has":
        "varsayılan; sistemin dili programda olanlardan biri değil",
    "Downloading {count} manifest(s)...":
        "Oyun dosyaları indiriliyor (adet: {count})...",
    "In use: {language}.": "Kullanılan: {language}.",
    "Program updates": "Program güncellemeleri",
    "Look for a new version of the tool by itself, once a day":
        "Programın yeni sürümüne günde bir kez kendiliğinden bak",
    "This asks GitHub, where the tool is published, for the number of the newest release - one request, nothing is sent about you, nothing is downloaded or installed. When there is a newer one, a notice with a link appears at the top of the window.":
        "Bu, programın yayımlandığı GitHub'a en yeni sürümün numarasını sorar - tek bir istek; seninle ilgili hiçbir şey gönderilmez, hiçbir şey indirilmez veya kurulmaz. Daha yenisi varsa pencerenin üstünde bağlantılı bir bildirim görünür.",
    "Check for updates": "Güncellemeleri denetle",
    "Could not start a check.": "Denetim başlatılamadı.",
    "Version {version} is available (you have {current}). See the notice at the top of the window.":
        "Sürüm {version} çıktı (sendeki: {current}). Pencerenin üstündeki bildirime bak.",
    "You are up to date: {version}.": "Güncelsin: {version}.",
    "Could not check: {message}.": "Denetlenemedi: {message}.",
    "Detect...": "Algıla...",
    "{language} NAMES NOT UPDATED: {error}":
        "{language} ADLARI GÜNCELLENEMEDİ: {error}",
    "Calibrate reward regions...": "Ödül bölgelerini kalibre et...",
    "One dragged box on a screenshot of a reward screen, and the Rewards page knows where to look — with a test that reads the names back before you trust it.":
        "Bir ödül ekranı görüntüsüne çizilen tek bir kutuyla Ödüller sayfası nereye bakacağını bilir — güvenmeden önce adları geri okuyan bir denemeyle.",
    "Show the recommendation as a desktop notification":
        "Öneriyi masaüstü bildirimi olarak göster",
    "Save capture settings": "Yakalama ayarlarını kaydet",
    "Building database...": "Veritabanı oluşturuluyor...",
    "Reward pictures": "Ödül görüntüleri",
    "Keep a picture of every reward screen":
        "Her ödül ekranının görüntüsünü sakla",
    "Folder": "Klasör",
    "Choose folder...": "Klasör seç...",
    "Open folder": "Klasörü aç",
    "never": "asla",
    " days": " gün",
    "Applying vault status from DE's drop tables...":
        "DE'nin düşüş tablolarından kasa durumu uygulanıyor...",
    "One picture per reading, one folder per day, about 1.3 MB each at 4K. The pictures show the whole game window, so your squad's names are on them. Use them to look back at what was on the screen, or to measure the reading regions. Old day folders are moved to the trash when the program starts, but only those that hold nothing except these pictures.":
        "Her okuma için bir görüntü, her gün için bir klasör; 4K'da tanesi yaklaşık 1,3 MB. Görüntüler oyun penceresinin tamamını gösterir, yani takımındakilerin adları da üzerindedir. Ekranda ne olduğuna sonradan bakmak veya okuma bölgelerini ölçmek için kullan. Eski gün klasörleri program açılırken çöp kutusuna taşınır, ama yalnızca içinde bu görüntülerden başka bir şey olmayanlar.",
    "No folder chosen": "Klasör seçilmedi",
    "Folder for the reward pictures": "Ödül görüntüleri klasörü",
    "Could not open": "Açılamadı",
    "VAULT STATUS NOT UPDATED: {error}": "KASA DURUMU GÜNCELLENEMEDİ: {error}",
    "No reference data yet, or it could not be read. Update now will fetch and rebuild it.":
        "Henüz referans verisi yok veya okunamadı. Şimdi güncelle onu indirip yeniden oluşturur.",
    "Reference data has never been downloaded. Click \"Update now\" to fetch the game's item and relic data before using the tool.":
        "Referans verisi hiç indirilmedi. Programı kullanmadan önce oyunun eşya ve relik verisini almak için “Şimdi güncelle” düğmesine tıkla.",
    "Last updated {stamp} — {age}. That is older than the configured {days}-day reminder; consider updating.":
        "Son güncelleme {stamp} — {age}. Bu, ayarlanan {days} günlük hatırlatma süresinden eski; güncellemeyi düşün.",
    "  note: {note}": "  not: {note}",
    "The line turns into a reminder after {days} days.":
        "{days} gün sonra bu satır bir hatırlatmaya dönüşür.",
    "The tool updates it by itself once a day.":
        "Program onu günde bir kez kendiliğinden günceller.",
    "Last updated {stamp} — {age}.": "Son güncelleme {stamp} — {age}.",
    "No database built yet.": "Henüz veritabanı oluşturulmadı.",
    "automatic": "otomatik",
    "button": "düğme",
    "forced re-download": "zorla yeniden indirme",
    "Updates itself once a day, but only after the first download: that one is the button's.":
        "Günde bir kez kendiliğinden güncellenir, ama yalnızca ilk indirmeden sonra: ilki düğmeyle yapılır.",
    "Updates itself once a day; the next check is due now.":
        "Günde bir kez kendiliğinden güncellenir; sıradaki denetimin zamanı geldi.",
    "Updates itself once a day; the next check comes after {time}.":
        "Günde bir kez kendiliğinden güncellenir; sıradaki denetim {time} sonrasında.",
    "Updating by itself is off.": "Kendiliğinden güncelleme kapalı.",
    "Last run {time} ({how}): {detail}": "Son çalışma {time} ({how}): {detail}",
    "The automatic update of {time} failed: {detail}.":
        "{time} tarihli otomatik güncelleme başarısız oldu: {detail}.",
    "It tries again after {time}.": "{time} sonrasında tekrar dener.",
    "new": "yeni",
    "OK": "Tamam",
    "Uncheck all": "İşaretleri kaldır",
    "Check all": "Tümünü seç",
    "Mark as mastered": "Ustalaşıldı işaretle",
    "Mastery from your profile": "Profilinden ustalık",
    "{added} new — {total} mastered in total":
        "{added} yeni — toplam ustalaşılan: {total}",
    "Warframe’s profile records the affinity earned on every item the account has levelled, whether or not it is still owned — which is why this finds what a scan of the inventory cannot. The profile lists {total} item(s) at their rank cap. {already} of those are already marked here, so {added} would be added. {short} more have not reached their cap yet and are left alone.\n\nMastery cannot be un-set by a later scan, so it is worth a look before writing.":
        "Warframe profili, hesabın seviye atlattığı her eşyada kazanılan yakınlığı, eşya hâlâ sende olsun olmasın kaydeder — envanter taramasının bulamadığını bu yüzden bulur. Profil, rütbe sınırındaki {total} eşya listeliyor. Bunların {already} tanesi burada zaten işaretli, yani {added} tanesi eklenecek. {short} tanesi daha henüz sınıra ulaşmamış; onlara dokunulmaz.\n\nUstalık sonraki bir taramayla geri alınamaz, bu yüzden yazmadan önce bir göz atmaya değer.",
    "Item": "Eşya",
    "Affinity earned": "Kazanılan yakınlık",
    "{held} stored, {missing} still to fetch. They come from Warframe's own content host, one every tenth of a second, and only for things you hold — about {minutes} minute(s).":
        "{held} kayıtlı, {missing} daha indirilecek. Warframe'in kendi içerik sunucusundan, saniyenin onda birinde bir tane olmak üzere ve yalnızca sende olan şeyler için indirilir — yaklaşık {minutes} dakika.",
    "{held} stored, nothing missing. Pictures are fetched only for things you did not hold before.":
        "{held} kayıtlı, eksik yok. Görseller yalnızca daha önce sende olmayan şeyler için indirilir.",
    "No pictures yet. Import an inventory first — pictures are fetched for what you hold, not for the whole game.":
        "Henüz görsel yok. Önce bir envanter içe aktar — görseller tüm oyun için değil, sende olanlar için indirilir.",
    "Automatic fetching is off.": "Otomatik indirme kapalı.",
    "Next automatic run: after {time}, and after the next import":
        "Sıradaki otomatik çalışma: {time} sonrasında ve sonraki içe aktarmadan sonra",
    "Fetching pictures...": "Görseller indiriliyor...",
    "Last run just now: {message}.": "Son çalışma az önce: {message}.",
    "Open the Inventory to see them.": "Görmek için Envanter'i aç.",
    "after an import": "içe aktarma sonrası",
    "reload": "yenile",
    "Item pictures": "Eşya görselleri",
    "Fetch missing pictures by themselves": "Eksik görselleri kendiliğinden indir",
    "Fetch missing pictures now": "Eksik görselleri şimdi indir",
    "Review...": "Kontrol et...",
    "Find your id once: log in at warframe.com, press F12, open Storage (Firefox) or Application (Chrome), then Cookies, https://www.warframe.com, select the cookie \"user-info\" and copy \"user_id\" from its parsed value into the field above. If the server ever refuses the tool, copy the address, open it in your browser, save the page as a file and load it here.":
        "Kimliğini bir kez bul: warframe.com'da oturum aç, F12'ye bas, Storage (Firefox) veya Application (Chrome) bölümünü, sonra Cookies, https://www.warframe.com kısmını aç, “user-info” çerezini seç ve ayrıştırılmış değerindeki “user_id” alanını yukarıdaki kutuya kopyala. Sunucu programı reddederse adresi kopyala, tarayıcında aç, sayfayı dosya olarak kaydet ve buraya yükle.",
    "Not fetched yet.": "Henüz alınmadı.",
    "no answer": "yanıt yok",
    "Last fetch {time} ({how}): {code} — {detail}":
        "Son alma {time} ({how}): {code} — {detail}",
    "Kept copy: {path}": "Saklanan kopya: {path}",
    "Enter your account id to fetch automatically.":
        "Otomatik almak için hesap kimliğini gir.",
    "Next automatic fetch: after {time}": "Sıradaki otomatik alma: {time} sonrasında",
    "{count} requests in the last 24 hours. Many requests in a short time have already made Warframe's server lock an address out of the game's login. Wait before fetching again.":
        "Son 24 saatteki istek sayısı: {count}. Kısa sürede çok istek, Warframe sunucusunun bir adresi oyun girişinden engellemesine daha önce yol açtı. Yeniden almadan önce bekle.",
    "Fetching your profile...": "Profilin alınıyor...",
    "Enter a valid account id first (24 hex characters).":
        "Önce geçerli bir hesap kimliği gir (24 onaltılık karakter).",
    "Enter your account id first.": "Önce hesap kimliğini gir.",
    "Address copied. Open it in a browser, save what it shows as a file, then load that file here.":
        "Adres kopyalandı. Tarayıcıda aç, gösterdiğini dosya olarak kaydet, sonra o dosyayı buraya yükle.",
    "The profile page you saved": "Kaydettiğin profil sayfası",
    "Profile data (*.json *.txt *.html);;All files (*)":
        "Profil verisi (*.json *.txt *.html);;Tüm dosyalar (*)",
    "{count} item(s) in the profile, nothing new — {already} already marked, {short} not yet at their rank cap.":
        "Profildeki eşya sayısı: {count}; yeni bir şey yok — {already} zaten işaretli, {short} henüz rütbe sınırında değil.",
    "{done} of {total} tracked items are marked as mastered.":
        "Takip edilen {total} eşyadan {done} tanesi ustalaşıldı olarak işaretli.",
    "Mastery from your Warframe profile": "Warframe profilinden ustalık",
    "Account id — 24 hex characters": "Hesap kimliği — 24 onaltılık karakter",
    "Copy address": "Adresi kopyala",
    "Load saved profile...": "Kayıtlı profili yükle...",
    "Fetch my profile once a day": "Profilimi günde bir al",
    "Fetch my profile now": "Profilimi şimdi al",
    "the result could not be recorded: {error}":
        "sonuç kaydedilemedi: {error}",
    "the answer could not be recorded: {error}":
        "yanıt kaydedilemedi: {error}",
    "XTranslateCoordinates failed for window 0x{window}":
        "0x{window} penceresi için XTranslateCoordinates başarısız",
    "XQueryPointer failed": "XQueryPointer başarısız",
    "cannot open X display (is DISPLAY set?)":
        "X ekranı açılamıyor (DISPLAY ayarlı mı?)",
    "XGetImage failed for window 0x{window} at {x},{y} {width}x{height} (window is {full_width}x{full_height})":
        "0x{window} penceresi için XGetImage {x},{y} {width}x{height} konumunda başarısız (pencere {full_width}x{full_height})",
    "That backup is damaged: entry {position} of '{key}' is incomplete or has a value of the wrong kind.":
        "Bu yedek hasarlı: '{key}' içindeki {position} numaralı kayıt eksik veya yanlış türde bir değer içeriyor.",
    "That backup is damaged: '{key}' holds something that is not a name.":
        "Bu yedek hasarlı: '{key}' ad olmayan bir şey içeriyor.",
    "Could not read that file: {error}": "Bu dosya okunamadı: {error}",
    "That file is not a backup written by this tool.":
        "Bu dosya bu programın yazdığı bir yedek değil.",
    "That file is larger than {size} MB, which no backup of this tool is.":
        "Bu dosya {size} MB'tan büyük; bu programın hiçbir yedeği bu kadar büyük olmaz.",
    "The database did not take the backup: {error}":
        "Veritabanı yedeği kabul etmedi: {error}",
    "That backup is damaged: '{key}' is not a list.":
        "Bu yedek hasarlı: '{key}' bir liste değil.",
    "That JSON is not an inventory backup.": "Bu JSON bir envanter yedeği değil.",
    "That backup is damaged: its format is not a number.":
        "Bu yedek hasarlı: biçimi bir sayı değil.",
    "That backup is format {version} and this build reads {format}. Update the tool rather than restoring it half-read.":
        "Bu yedeğin biçimi {version}, bu sürüm ise {format} biçimini okuyor. Yarım okuyarak geri yüklemek yerine programı güncelle.",
    "{filename} not available — its names cannot be dismissed":
        "{filename} yok — içindeki adlar yok sayılamaz",
    "items": "eşyalar",
    "parts": "parçalar",
    "relics": "relikler",
    "rewards": "ödüller",
    "textures": "dokular",
    "{count} component blueprints registered as aliases of their component":
        "bileşen kalıbı, bileşeninin takma adı olarak kaydedildi: {count}",
    "{count} items built from a single blueprint got that blueprint registered as their one part":
        "tek kalıptan üretilen {count} eşyada o kalıp tek parçaları olarak kaydedildi",
    "{count} recipes produced an item with no resolvable name (e.g. {examples})":
        "adı çözümlenemeyen eşya üreten tarif sayısı: {count} (örn. {examples})",
    "{count} non-set relic rewards added (Forma and friends — Forma alone drops from 2180 relics)":
        "set olmayan relik ödülü eklendi: {count} (Forma ve benzerleri — yalnızca Forma 2180 relikten düşüyor)",
    "{count} reward targets did not resolve to a known part; most common: {examples}":
        "bilinen bir parçaya çözümlenemeyen ödül hedefi: {count}; en sık olanlar: {examples}",
    "{language} names: manifests unchanged.":
        "{language} adları: oyun dosyaları değişmedi.",
    "{language} names: downloading {count} manifest(s)...":
        "{language} adları: oyun dosyaları indiriliyor (adet: {count})...",
    "{count} fetched": "{count} tane indirildi",
    "{count} missing on the server": "{count} tanesi sunucuda yok",
    "{count} could not be read": "{count} tanesi okunamadı",
    "{line}; stopped: {reason}": "{line}; durdu: {reason}",
    "{line}; stopped by you": "{line}; sen durdurdun",
    "updated": "güncellendi",
    "manifests unchanged": "oyun dosyaları değişmedi",
    "{count} manifest downloaded": "{count} oyun dosyası indirildi",
    "{count} manifests downloaded": "{count} oyun dosyası indirildi",
    "{head}, vault status refreshed": "{head}, kasa durumu yenilendi",
    "the page has no section {missing} - it is not the drop-table page this reads (sections found: {found})":
        "sayfada {missing} bölümü yok - bu, okunan düşüş tablosu sayfası değil (bulunan bölümler: {found})",
    "none": "yok",
    "the {section} section lists no relic - its table layout has changed":
        "{section} bölümü hiçbir relik listelemiyor - tablo düzeni değişmiş",
    "no reward table names a single relic - the table layout has changed or the page is incomplete":
        "hiçbir ödül tablosu tek bir relik adlandırmıyor - tablo düzeni değişmiş veya sayfa eksik",
    "the database holds no relics yet - run a full update first":
        "veritabanında henüz relik yok - önce tam bir güncelleme çalıştır",
    "none of the {count} relics the page drops is in the database (e.g. {examples})":
        "sayfada düşen {count} relikten hiçbiri veritabanında yok (örn. {examples})",
    "every one of the {count} relic names in the database would be available - that is not a drop table, refusing to write it":
        "veritabanındaki {count} relik adının hepsi erişilebilir çıkardı - bu bir düşüş tablosu değil, yazılmıyor",
    "{count} relic(s) drop according to the page but are not in the database yet - a full update loads them: {names}":
        "sayfaya göre düşen ama henüz veritabanında olmayan relik sayısı: {count} - tam güncelleme bunları yükler: {names}",
    "{count} dropping relic(s) have no contents table on the page: {names}":
        "sayfada içerik tablosu olmayan düşen relik sayısı: {count}: {names}",
    "{count} relic name(s) in the database appear nowhere on the page and count as vaulted":
        "veritabanındaki {count} relik adı sayfanın hiçbir yerinde geçmiyor ve kasada sayılıyor",
    "the page carries no 'Last Update' line; its date is unknown":
        "sayfada 'Last Update' satırı yok; tarihi bilinmiyor",
    "vault status left as it was (last refreshed {time} UTC)":
        "kasa durumu olduğu gibi bırakıldı (son yenileme {time} UTC)",
    "vault status left as it was (never refreshed)":
        "kasa durumu olduğu gibi bırakıldı (hiç yenilenmedi)",
    "sources.droptables_url is not set in {path}":
        "{path} dosyasında sources.droptables_url ayarlı değil",
    "there is no database at {path} yet - run a full update":
        "{path} konumunda henüz veritabanı yok - tam güncelleme çalıştır",
    "download of {url} failed: {error}":
        "{url} indirilemedi: {error}",
    "the refused page is kept as {path}": "reddedilen sayfa burada saklandı: {path}",
    "the refused page ({size} bytes) is too large to be kept":
        "reddedilen sayfa ({size} bayt) saklanamayacak kadar büyük",
    "drop tables kept at {path} (page dated {date})":
        "düşüş tabloları burada saklandı: {path} (sayfa tarihi {date})",
    "drop tables kept at {path}": "düşüş tabloları burada saklandı: {path}",
    "the system's language, {why}": "sistemin dili, {why}",
    "default, {why}": "varsayılan, {why}",
    "set in Settings": "Ayarlar'da belirlendi",
    "the game log cannot be read": "oyun günlüğü okunamıyor",
    "the game log names no language": "oyun günlüğü bir dil belirtmiyor",
    "default, the game log names {code}, which the tracker does not know":
        "varsayılan; oyun günlüğü programın bilmediği {code} kodunu veriyor",
    "from the game log": "oyun günlüğünden",
    "ENGLISH": "İNGİLİZCE",
    "GERMAN": "ALMANCA",
    "FRENCH": "FRANSIZCA",
    "SPANISH": "İSPANYOLCA",
    "ITALIAN": "İTALYANCA",
    "PORTUGUESE": "PORTEKİZCE",
    "POLISH": "LEHÇE",
    "TURKISH": "TÜRKÇE",
    "no OCR backend: 'tesseract' is missing ({hint})":
        "OCR altyapısı yok: 'tesseract' eksik ({hint})",
    "no OCR backend: install 'tesseract' and 'tesseract-data-eng', optionally 'tesserocr' for the faster in-process API":
        "OCR altyapısı yok: 'tesseract' ve 'tesseract-data-eng' kur; istersen daha hızlı süreç içi API için 'tesserocr' da kur",
    "no answer recorded": "yanıt kaydedilmedi",
    "the server's copy is no newer than the one kept (from {time} UTC)":
        "sunucudaki kopya saklanandan daha yeni değil (tarihi {time} UTC)",
    "HTTP 200, but {reason}": "HTTP 200, ama {reason}",
    "HTTP 200, but could not save it: {error}":
        "HTTP 200, ama kaydedilemedi: {error}",
    "nothing new — {already} already marked, {short} not yet at their rank cap":
        "yeni bir şey yok — {already} zaten işaretli, {short} henüz rütbe sınırında değil",
    "{count} item(s) reached their rank cap — review them before they are marked":
        "rütbe sınırına ulaşan eşya sayısı: {count} — işaretlenmeden önce kontrol et",
    "{count} newly mastered: {names}": "yeni ustalaşılan {count}: {names}",
    "{names} (+{more} more)": "{names} (+{more} tane daha)",
    "{message}; server copy from {time} UTC":
        "{message}; sunucu kopyasının tarihi {time} UTC",
    "That file is larger than {size} MB, which a profile is not.":
        "Bu dosya {size} MB'tan büyük; bir profil bu kadar büyük olmaz.",
    "That file is not the profile JSON.": "Bu dosya profil JSON'u değil.",
    "That file": "Bu dosya",
    "The answer": "Yanıt",
    "{source} is empty. The profile address answers with nothing when given a player name instead of an account id — check the id.":
        "{source} boş. Profil adresi, hesap kimliği yerine oyuncu adı verildiğinde boş yanıt döndürür — kimliği kontrol et.",
    "{source} is not the profile JSON. Open the address in a browser and save the page it shows, not a screenshot of it.":
        "{source} profil JSON'u değil. Adresi tarayıcıda aç ve ekran görüntüsünü değil, gösterdiği sayfayı kaydet.",
    "{source} has no XPInfo section. It may be a different Warframe endpoint, or the profile may be private.":
        "{source} içinde XPInfo bölümü yok. Farklı bir Warframe uç noktası olabilir veya profil gizli olabilir.",
    "The profile carries no levelling history.":
        "Profilde seviye atlama geçmişi yok.",
    "no release is published yet": "henüz yayımlanmış bir sürüm yok",
    "version {version} is available": "sürüm {version} çıktı",
    "up to date (latest release {version})":
        "güncel (en yeni sürüm {version})",
    "the answer is not JSON": "yanıt JSON değil",
    "the answer is not a release": "yanıt bir sürüm değil",
    "the release has no version number as its tag":
        "sürümün etiketinde sürüm numarası yok",
    "the release has no web address of this project":
        "sürümün bu projeye ait bir web adresi yok",
    "unknown": "bilinmiyor",
    "Your parts, items, relics, mods, arcanes and mastery, with the import history and the dismissed readings. Settings, game data, prices and the riven history stay. A backup goes to the trash first, then the tracker starts again.":
        "Parçaların, eşyaların, reliklerin, modların, Arcane'lerin ve ustalığın; içe aktarma geçmişi ve yok sayılan okumalarla birlikte. Ayarlar, oyun verisi, fiyatlar ve Riven geçmişi kalır. Önce çöp kutusuna bir yedek gider, sonra program yeniden başlar.",
    "The inventory as above, the settings, the downloaded game data, the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the tracker starts again as on its first launch.":
        "Yukarıdaki envanter, ayarlar, indirilen oyun verisi, kayıtlı profil, günlük dosyaları, tanılama raporları, fiyatlar ve Riven geçmişi. Dosyalar çöp kutusuna gider ve program ilk açılıştaki gibi yeniden başlar.",
    "This deletes your inventory and mastery, the import history, all settings (hotkey, reward regions, theme), the downloaded game data, the saved profile, the log files, the diagnostic reports, the prices and the riven history. The riven history cannot be downloaded again: the source only offers the current week.\n\nThe files go to the trash. Recordings and screenshots in your own folders stay, and so does the program itself.\n\nThe tracker then starts again as on its first launch.":
        "Bu, envanterini ve ustalığını, içe aktarma geçmişini, tüm ayarları (kısayol tuşu, ödül bölgeleri, tema), indirilen oyun verisini, kayıtlı profili, günlük dosyalarını, tanılama raporlarını, fiyatları ve Riven geçmişini siler. Riven geçmişi yeniden indirilemez: kaynak yalnızca içinde bulunulan haftayı verir.\n\nDosyalar çöp kutusuna gider. Kendi klasörlerindeki kayıtlar ve ekran görüntüleri, bir de programın kendisi kalır.\n\nSonra program ilk açılıştaki gibi yeniden başlar.",
    "Warframes": "Warframeler",
    "Primary": "Birincil",
    "Secondary": "İkincil",
    "Melee": "Yakın Dövüş",
    "Archwing": "Archwing",
    "Archgun": "Archgun",
    "Archmelee": "Archmelee",
    "Necramech": "Necramech",
    "Companion": "Yoldaş",
    "Companion Weapon": "Yoldaş Silahı",
    "Beast": "Canavar",
    # Import and inventory
    "accepted by the scan at {score} — Enter confirms, pick another only if the reading says otherwise":
        "tarama {score} puanla kabul etti — Enter onaylar; yalnızca okuma başka bir şey söylüyorsa başkasını seç",
    "{name} is already recognised on another tile — a second one is usually a skin named after it":
        "{name} başka bir kutucukta zaten tanındı — ikincisi çoğunlukla onun adını taşıyan bir görünümdür",
    "several names fit this reading equally well":
        "bu okumaya birkaç ad eşit derecede uyuyor",
    "the reading is too damaged to be sure":
        "okuma emin olunamayacak kadar bozuk",
    "Record":
        "Kaydet",
    "Record one inventory tab at a time, scrolling slowly from top to bottom, or take a screenshot of each screen (on KDE Spectacle does both; the guide has the keys). The tabs to record are Warframes, Weapons, Companions (tick ONLY SELLABLE there), Prime Parts, Vehicles, Archwing Weapons, Necramechs and Relics. Leave out the tab that shows everything: most of it is not tracked, and what resembles a tracked name there becomes a question in the review. Put the files of one import in a folder of their own. A tile seen several times is read several times, and the repetition corrects the reading.":
        "Envanter sekmelerini birer birer, yukarıdan aşağıya yavaşça kaydırarak kaydet veya her ekranın görüntüsünü al (KDE'de Spectacle ikisini de yapar; tuşlar rehberde). Kaydedilecek sekmeler: Warframes, Weapons, Companions (orada ONLY SELLABLE işaretle), Prime Parts, Vehicles, Archwing Weapons, Necramechs ve Relics. Her şeyi gösteren sekmeyi atla: çoğu takip edilmez ve orada takip edilen bir ada benzeyen şeyler kontrolde soruya dönüşür. Bir içe aktarmanın dosyalarını ayrı bir klasöre koy. Birkaç kez görülen kutucuk birkaç kez okunur ve tekrar okumayı düzeltir.",
    "Scan":
        "Tara",
    "Reading a 4K recording takes a few minutes. Progress and a time estimate are shown throughout, and it can be cancelled without losing what was already read.":
        "4K bir kaydı okumak birkaç dakika sürer. İlerleme ve süre tahmini boyunca gösterilir; o ana kadar okunanlar kaybolmadan iptal edilebilir.",
    "Review":
        "Kontrol",
    "Uncertain readings are shown beside a picture of the tile they came from, grouped so each distinct reading is one decision rather than one per tile.":
        "Emin olunmayan okumalar, geldikleri kutucuğun görüntüsünün yanında gösterilir ve her farklı okuma kutucuk başına değil tek bir karar olacak şekilde gruplanır.",
    "Nothing reaches the database until this step. The final table lists every change against what is currently recorded, and each row can be unticked.":
        "Bu adıma kadar veritabanına hiçbir şey yazılmaz. Son tablo, şu an kayıtlı olana göre her değişikliği listeler; her satırın işareti kaldırılabilir.",
    "Choose recording...":
        "Kayıt seç...",
    "Every recording and screenshot in the folder, read as one import. One capture per category keeps cosmetics out of the scan, and cosmetics read as the Warframe they belong to are most of what ends up in the review queue.":
        "Klasördeki her kayıt ve ekran görüntüsü tek bir içe aktarma olarak okunur. Her kategori için ayrı yakalama, kozmetikleri taramanın dışında tutar; ait oldukları Warframe olarak okunan kozmetikler kontrol kuyruğuna düşenlerin çoğunu oluşturur.",
    "No file selected.":
        "Dosya seçilmedi.",
    "Start scan":
        "Taramayı başlat",
    "No recording has been applied yet — the inventory is empty or hand-entered.":
        "Henüz hiçbir kayıt uygulanmadı — envanter boş veya elle girilmiş.",
    "Currently recorded from a recording: {parts} part(s) across {kinds} kind(s), {items} built item(s). Applying a new scan replaces these — a recording is a photo of the current state, not an addition to it.":
        "Kayıttan şu an kayıtlı olan: {parts} parça ({kinds} çeşit), {items} üretilmiş eşya. Yeni bir tarama uygulamak bunların yerini alır — kayıt mevcut durumun fotoğrafıdır, ona ekleme değil.",
    "These were read by an older version of the reader (revision {stored}, now {current}). Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Bunlar okuyucunun eski bir sürümüyle okundu (revizyon {stored}, şimdi {current}). Özellikle yığın sayıları güncel sürümden önce yanlış çıktığı kadar doğru çıkıyordu. Yeniden taramak bunların yerini alır.",
    "These were read by an older version of the reader. Stack counts in particular were wrong about as often as they were right before the current one. Scanning again replaces them.":
        "Bunlar okuyucunun eski bir sürümüyle okundu. Özellikle yığın sayıları güncel sürümden önce yanlış çıktığı kadar doğru çıkıyordu. Yeniden taramak bunların yerini alır.",
    "Choose inventory recording":
        "Envanter kaydını seç",
    "Video files (*.mp4 *.mkv *.webm *.mov *.avi);;All files (*)":
        "Video dosyaları (*.mp4 *.mkv *.webm *.mov *.avi);;Tüm dosyalar (*)",
    "Choose a folder of captures":
        "Yakalama klasörü seç",
    "Nothing to read":
        "Okunacak bir şey yok",
    "That folder holds no recordings or screenshots.\n\nLooked for: {suffixes}":
        "Bu klasörde kayıt veya ekran görüntüsü yok.\n\nAranan uzantılar: {suffixes}",
    "Scanning...":
        "Taranıyor...",
    "estimating…":
        "süre hesaplanıyor…",
    "Cancel scan":
        "Taramayı iptal et",
    "There are no item names to match tiles against, so this scan would read every tile and recognise none of them.\n\nOpen Setup, press Download game data, then scan.":
        "Kutucukları eşleştirecek eşya adı yok; bu tarama her kutucuğu okur ve hiçbirini tanımaz.\n\nKurulum'u aç, “Oyun verisini indir” düğmesine bas, sonra tara.",
    "This game language cannot be read yet":
        "Bu oyun dili henüz okunamıyor",
    "The game is set to {language}, and a recording of it cannot be read here yet:\n\n{problem}.":
        "Oyunun dili {language} olarak ayarlı ve bu dilde bir kayıt burada henüz okunamıyor:\n\n{problem}.",
    "Scanning {path}":
        "{path} taranıyor",
    "{stage} — estimating…":
        "{stage} — süre hesaplanıyor…",
    "{stage} — about {minutes} min left":
        "{stage} — yaklaşık {minutes} dk kaldı",
    "{stage} — about {seconds} s left":
        "{stage} — yaklaşık {seconds} sn kaldı",
    "Cancelling…":
        "İptal ediliyor…",
    "stopping — the frame being read has to finish first":
        "durduruluyor — önce okunan karenin bitmesi gerekiyor",
    "Scan failed":
        "Tarama başarısız",
    "Could not open the review":
        "Kontrol açılamadı",
    "The scan finished but preparing the review failed:\n\n{error}\n\nThe scan itself is not lost — nothing has been written, and running it again after the fault is fixed will not cost anything else.":
        "Tarama bitti ama kontrolü hazırlamak başarısız oldu:\n\n{error}\n\nTaramanın kendisi kaybolmadı — hiçbir şey yazılmadı; hata giderildikten sonra yeniden çalıştırmak başka bir şeye mal olmaz.",
    "No grid found":
        "Izgara bulunamadı",
    "Needs review":
        "Kontrol gerekli",
    "Accepted":
        "Kabul edildi",
    "Search a reading or a name":
        "Okuma veya ad ara",
    "Narrow the list to rows whose reading, answer or reason contains this text. The filter above still applies.":
        "Listeyi okuması, yanıtı veya gerekçesi bu metni içeren satırlarla sınırlar. Yukarıdaki filtre yine geçerlidir.",
    "↑↓ move  ·  Shift+↑↓ next/previous question  ·  Num 1-6 pick  ·  Num 0 ignore  ·  Num +/- or Ctrl+↑↓ count  ·  Enter next  ·  Esc back  ·  M type a name  ·  Space keep/drop  ·  click a tile to see where it came from":
        "↑↓ hareket  ·  Shift+↑↓ sonraki/önceki soru  ·  Num 1-6 seç  ·  Num 0 yok say  ·  Num +/- veya Ctrl+↑↓ adet  ·  Enter sonraki  ·  Esc geri  ·  M ad yaz  ·  Boşluk tut/at  ·  nereden geldiğini görmek için kutucuğa tıkla",
    "Discard import":
        "İçe aktarmayı at",
    "Throw this scan away. Nothing has been written yet.":
        "Bu taramayı atar. Henüz hiçbir şey yazılmadı.",
    "Next question  (Enter)":
        "Sonraki soru  (Enter)",
    "Finish review":
        "Kontrolü bitir",
    "No tile in the recording could be read. Check that the capture shows the inventory screen and that the names are legible in it.":
        "Kayıttaki hiçbir kutucuk okunamadı. Yakalamanın envanter ekranını gösterdiğinden ve adların okunabilir olduğundan emin ol.",
    "Nothing was recognised. {reason}":
        "Hiçbir şey tanınmadı. {reason}",
    "{sure} tile(s) read without a question, {asked} across {readings} reading(s) to answer. Every tile is in this list.":
        "{sure} kutucuk sorusuz okundu; yanıtlanacak {readings} okumada {asked} kutucuk var. Her kutucuk bu listede.",
    "ignored":
        "yok sayıldı",
    "{left} question(s) left  ·  {rows} row(s) shown":
        "kalan soru: {left}  ·  gösterilen satır: {rows}",
    "Every question answered  ·  {rows} row(s) shown":
        "Tüm sorular yanıtlandı  ·  gösterilen satır: {rows}",
    "Choose again":
        "Yeniden seç",
    "Review anyway":
        "Yine de kontrol et",
    "Discard this import?":
        "Bu içe aktarma atılsın mı?",
    "The scan and every decision made in the review will be thrown away. Nothing has been written to the database.":
        "Tarama ve kontrolde verilen tüm kararlar atılacak. Veritabanına hiçbir şey yazılmadı.",
    "Unreviewed readings":
        "Kontrol edilmemiş okumalar",
    "This capture showed the following counts. Applying replaces the recorded count for each checked row with what was seen.":
        "Bu yakalama aşağıdaki sayıları gösterdi. Uygulamak, işaretli her satırda kayıtlı sayıyı görülenle değiştirir.",
    "Apply":
        "Uygula",
    "Kind":
        "Tür",
    "Name":
        "Ad",
    "Currently recorded":
        "Şu an kayıtlı",
    "Write this":
        "Bunu yaz",
    "Write to database":
        "Veritabanına yaz",
    "Some typed names matched nothing":
        "Yazılan bazı adlar hiçbir şeyle eşleşmedi",
    "These were typed by hand but do not match anything in the database, so they cannot be written:\n\n  {names}\n\nGo back and correct them, or leave them — everything else on this page is unaffected.":
        "Bunlar elle yazıldı ama veritabanındaki hiçbir şeyle eşleşmiyor, bu yüzden yazılamaz:\n\n  {names}\n\nGeri dönüp düzelt veya öylece bırak — bu sayfadaki diğer her şey etkilenmez.",
    "{kind}, gone?{source}":
        "{kind}, yok mu?{source}",
    "{kind}, built":
        "{kind}, üretilmiş",
    "not mastered":
        "ustalaşılmadı",
    "rank 30 seen":
        "rütbe 30 görüldü",
    "Type a different number if the scan miscounted.":
        "Tarama yanlış saydıysa farklı bir sayı yaz.",
    "{lowered} row(s) at the top would write 0 or less than is recorded ({gone} gone?, {built} built). Look at those first.":
        "üstteki {lowered} satır 0 veya kayıtlıdan az yazacak ({gone} tanesi yok mu?, {built} tanesi üretilmiş). Önce onlara bak.",
    "Rows marked \"gone?\" were recorded before and are absent from this capture. They are proposed as 0 and left unchecked: absence is weaker evidence than presence, since a category you did not capture looks exactly like one you sold. A part being built in the foundry is missing from every capture too: if you know it is there, leave the row unchecked. Rows from your own hand entries or relic picks are marked.":
        "“yok mu?” işaretli satırlar daha önce kaydedilmişti ve bu yakalamada yok. 0 olarak önerilir ve işaretsiz bırakılır: yokluk, varlıktan zayıf bir kanıttır, çünkü yakalamadığın bir kategori sattığın bir kategoriyle aynı görünür. Atölyede üretimde olan bir parça da her yakalamada eksiktir: orada olduğunu biliyorsan satırı işaretsiz bırak. Elle girdiklerinden veya relik seçimlerinden gelen satırlar işaretlidir.",
    " (by hand)":
        " (elle)",
    " (picked)":
        " (seçim)",
    " (test)":
        " (deneme)",
    " (profile)":
        " (profil)",
    "{category} parts":
        "{category} parçaları",
    "built {category} items":
        "üretilmiş {category} eşyaları",
    "Too few tiles to judge: {groups}. Nothing there is proposed as gone.":
        "Karar vermek için çok az kutucuk: {groups}. Oradaki hiçbir şey yok diye önerilmez.",
    "{missing} of {total} recorded {group} are absent from this capture. If the recording did not reach the end of the tab, leave them unticked.":
        "Kayıtlı {total} {group} arasından {missing} tanesi bu yakalamada yok. Kayıt sekmenin sonuna ulaşmadıysa işaretlerini koyma.",
    "{missing} of {total} recorded {group} ({share}) are absent from this capture — too many to be sales, so they are left alone. Capture that tab again if they really are gone.":
        "Kayıtlı {total} {group} arasından {missing} tanesi ({share}) bu yakalamada yok — satış olamayacak kadar çok, bu yüzden onlara dokunulmaz. Gerçekten gittilerse o sekmeyi yeniden yakala.",
    "Import applied":
        "İçe aktarma uygulandı",
    "Wrote {written} record(s), {moved} of them a change.\n\nRecorded as import #{journal}. The Import page lists it with what it moved, and can take it back.":
        "{written} kayıt yazıldı, {moved} tanesi değişiklik.\n\nİçe aktarma #{journal} olarak kaydedildi. İçe aktar sayfası onu neyi değiştirdiğiyle birlikte listeler ve geri alabilir.",
    "set mastered":
        "set ustalaşıldı",
    "Its recipe asks for {needed}, but the set is built and nothing else is built from it":
        "Tarifi {needed} tane ister, ama set üretilmiş ve ondan başka bir şey üretilmiyor",
    "Its recipe asks for {needed}, but the set is mastered and nothing else is built from it":
        "Tarifi {needed} tane ister, ama set ustalaşılmış ve ondan başka bir şey üretilmiyor",
    "Its recipe asks for {needed}":
        "Tarifi {needed} tane ister",
    "Inventory":
        "Envanter",
    "Progress":
        "İlerleme",
    "Duplicates":
        "Kopyalar",
    "Add and correct":
        "Ekle ve düzelt",
    "Nothing tracked has parts or a finished copy recorded yet. Use Collection → Add and correct, or import a recording on the Import page.":
        "Takip edilen hiçbir şeyde henüz kayıtlı parça veya bitmiş kopya yok. Koleksiyon → Ekle ve düzelt kullan veya İçe aktar sayfasında bir kayıt aktar.",
    "Parts held":
        "Eldeki parçalar",
    "Built":
        "Üretilmiş",
    "Double-click a row to see what the set still needs, or click a heading to reorder the list.":
        "Setin neye ihtiyacı olduğunu görmek için satıra çift tıkla veya sıralamak için bir başlığa tıkla.",
    "These numbers were read by an older version":
        "Bu sayılar eski bir sürümle okundu",
    "Stack counts in particular: a fixed piece of tile artwork used to be read as a count on things that do not stack, so a Warframe can appear here four times over. Re-import the recording to replace them — nothing else needs doing.":
        "Özellikle yığın sayıları: sabit bir kutucuk süslemesi eskiden yığılmayan şeylerde sayı olarak okunuyordu, bu yüzden bir Warframe burada dört kat görünebilir. Bunları değiştirmek için kaydı yeniden içe aktar — başka bir şey yapman gerekmez.",
    "sets complete":
        "tam set",
    "sets partial":
        "eksik set",
    "copies built":
        "üretilmiş kopya",
    "items touched":
        "dokunulan eşya",
    "Nothing recorded yet":
        "Henüz kayıt yok",
    "The inventory only knows what you tell it. The game shows what is in your pockets and never what you have already built, so a part you spent looks the same as one you never had. There are two ways to fill it in:\n\n1. Add entries by hand under Collection → Add and correct — quick for a handful of items you already know you have or have built.\n\n2. Record a screen capture of your inventory and read it in on the Import page — the way to capture everything at once, including duplicates and quantities.\n\nAn empty list here is not a bug: it means nothing has been recorded, not that you own nothing.":
        "Envanter yalnızca ona söylediklerini bilir. Oyun cebinde olanı gösterir, daha önce ürettiklerini asla; bu yüzden harcadığın bir parça hiç sahip olmadığın biriyle aynı görünür. Doldurmanın iki yolu var:\n\n1. Koleksiyon → Ekle ve düzelt altından elle kayıt ekle — sende olduğunu veya ürettiğini bildiğin birkaç eşya için hızlıdır.\n\n2. Envanterinin ekran kaydını al ve İçe aktar sayfasında okut — kopyalar ve adetler dahil her şeyi bir kerede yakalamanın yolu budur.\n\nBurada boş liste hata değildir: hiçbir şey kaydedilmediği anlamına gelir, hiçbir şeyin olmadığı anlamına değil.",
    "Parts free to trade — extras worth ducats":
        "Takas edilebilecek parçalar — Ducats değerindeki fazlalar",
    "Duplicate built items — check before you sell":
        "Kopya üretilmiş eşyalar — satmadan önce kontrol et",
    "No part is held beyond what its set needs.":
        "Hiçbir parça setinin ihtiyacından fazla değil.",
    "You have":
        "Sende olan",
    "Kept back":
        "Saklanan",
    "Spare":
        "Fazla",
    "Why":
        "Neden",
    "Ducats each":
        "Tanesi Ducats",
    "Sellable value":
        "Satılabilir değer",
    "No duplicate built items recorded yet.":
        "Henüz kayıtlı kopya üretilmiş eşya yok.",
    "{name} (needs {needed}x)":
        "{name} ({needed}x gerekli)",
    "still needed for {names} — do not sell blindly":
        "hâlâ şunlar için gerekli: {names} — bakmadan satma",
    "not needed elsewhere — safe ducat fodder":
        "başka yerde gerekmiyor — güvenle Ducats'a çevrilir",
    "Verdict":
        "Karar",
    "Add or update an entry":
        "Kayıt ekle veya güncelle",
    "Name, e.g. {part} or {relic}": "Ad, örn. {part} veya {relic}",
    "How many you hold in total, not how many to add":
        "Toplamda sende kaç tane olduğu; eklenecek sayı değil",
    "How many you hold at this rank, not how many to add":
        "Bu seviyede sende kaç tane olduğu; eklenecek sayı değil",
    "Save as:":
        "Farklı kaydet:",
    "Choose...":
        "Seç...",
    "Built item":
        "Üretilmiş eşya",
    "Type a part, a finished item or a relic; the form works out which. The number is the new total, not an addition: found a third Lith Q3 and holding two, enter 3. A count of 0 removes the entry. Built items are worth entering: the game cannot show you what you have already spent parts on. A relic without a refinement in brackets is taken as {intact} — write it as it reads on the tile, e.g. {relic}.":
        "Bir parça, bitmiş eşya veya relik yaz; form hangisi olduğunu anlar. Sayı yeni toplamdır, ekleme değil: üçüncü bir Lith Q3 bulduysan ve iki tane vardıysa 3 gir. 0 sayısı kaydı siler. Üretilmiş eşyaları girmeye değer: oyun, parçalarını harcadığın şeyleri sana gösteremez. Parantez içinde geliştirme olmayan relik {intact} sayılır — kutucukta yazdığı gibi yaz, örn. {relic}.",
    "Mastery":
        "Ustalık",
    "Item, e.g. Rhino Prime":
        "Eşya, örn. Rhino Prime",
    "Mastery is kept when an item is sold, so an import can set this but never take it back. Anything levelled and sold before the first scan has to be entered here.":
        "Eşya satılınca ustalık korunur, bu yüzden içe aktarma onu ekleyebilir ama asla geri alamaz. İlk taramadan önce seviye atlatılıp satılan her şey burada girilmelidir.",
    "Mastery for items you levelled and sold is imported from your Warframe profile — on the Import page.":
        "Seviye atlatıp sattığın eşyaların ustalığı Warframe profilinden içe aktarılır — İçe aktar sayfasında.",
    "Recorded by source":
        "Kaynağa göre kayıtlılar",
    "Remove everything from this source":
        "Bu kaynaktaki her şeyi kaldır",
    "Backup":
        "Yedek",
    "Save a backup...":
        "Yedek kaydet...",
    "Restore from a backup...":
        "Yedekten geri yükle...",
    "Save the inventory":
        "Envanteri kaydet",
    "Backup (*.json);;All files (*)":
        "Yedek (*.json);;Tüm dosyalar (*)",
    "Could not write it: {error}":
        "Yazılamadı: {error}",
    "A backup written by this tool":
        "Bu programın yazdığı bir yedek",
    "at an unknown time":
        "bilinmeyen bir zamanda",
    "Nothing was restored. {reason}":
        "Hiçbir şey geri yüklenmedi. {reason}",
    "No item called {name}.":
        "{name} adında eşya yok.",
    "{name} is now mastered.":
        "{name} artık ustalaşıldı olarak işaretli.",
    "{name} is now not mastered.":
        "{name} artık ustalaşılmadı olarak işaretli.",
    "{done} of {total} tracked items.":
        "Takip edilen {total} eşyadan {done} tanesi.",
    ("kind", "part"):
        "parça",
    ("kind", "built item"):
        "üretilmiş eşya",
    ("kind", "relic"):
        "relik",
    "{name} is not counted: Forma, Kuva and the like are not inventory.":
        "{name} sayılmaz: Forma, Kuva ve benzerleri envanter değildir.",
    "Did you mean: {names}?":
        "Bunu mu demek istedin: {names}?",
    "Enter a name first.":
        "Önce bir ad yaz.",
    "{name} is both a part and a built item. Choose which one under Save as.":
        "{name} hem parça hem üretilmiş eşya. Farklı kaydet altından birini seç.",
    "Nothing called {name}.":
        "{name} adında bir şey yok.",
    "{label}: built x{count}":
        "{label}: üretilmiş x{count}",
    "On record: {label} ({kind}) — {held}. Save writes the number on the right, so use the arrow to add one.":
        "Kayıtlı: {label} ({kind}) — {held}. Kaydet sağdaki sayıyı yazar; bir eklemek için oku kullan.",
    "Removed":
        "Kaldırıldı",
    "Nothing recorded yet.":
        "Henüz kayıt yok.",
    "read from a recording":
        "bir kayıttan okundu",
    "from your Warframe profile":
        "Warframe profilinden",
    "recorded after a relic run":
        "relik görevinden sonra kaydedildi",
    "entered by hand":
        "elle girildi",
    "restored by an undo":
        "geri almayla eski haline döndü",
    "written by the self-test":
        "kendi kendine test tarafından yazıldı",
    "Spare parts — {total} ducats from {copies} part(s) of {kinds} kind(s)":
        "Fazla parçalar — {total} Ducats ({copies} parça, {kinds} çeşit)",
    "{total} part(s) across {rows} kind(s) — {where}":
        "{total} parça, {rows} çeşit — {where}",
    "{total} built item(s) across {rows} kind(s) — {where}":
        "{total} üretilmiş eşya, {rows} çeşit — {where}",
    "{rows} item(s) marked as mastered, none held — {where}":
        "ustalaşıldı işaretli {rows} eşya, hiçbiri sende değil — {where}",
    "Unticked readings are not written":
        "İşareti kaldırılan okumalar yazılmaz",
    "How many of these you actually have":
        "Bunlardan gerçekte kaç tane var",
    "Wrong?":
        "Yanlış mı?",
    "Show the alternatives for this reading":
        "Bu okuma için diğer seçenekleri göster",
    "read \"{reading}\"":
        "okunan: “{reading}”",
    "What past imports wrote":
        "Geçmiş içe aktarmaların yazdıkları",
    "Take this import back":
        "Bu içe aktarmayı geri al",
    "Read as":
        "Okunan",
    "Was":
        "Önceki",
    "Now":
        "Şimdiki",
    "Change":
        "Fark",
    "#{id}  ·  {time}  ·  {changed} change(s) of {rows}":
        "#{id}  ·  {time}  ·  {rows} satırda {changed} değişiklik",
    "(taken back)":
        "(geri alındı)",
    "{tiles} tile(s) read, {questions} needed review. From {source}.":
        "{tiles} kutucuk okundu, {questions} tanesi kontrol gerektirdi. Kaynak: {source}.",
    "Take import #{id} back?":
        "İçe aktarma #{id} geri alınsın mı?",
    "Import taken back":
        "İçe aktarma geri alındı",
    "read as \"{reading}\"":
        "okunan: “{reading}”",
    "\"{reading}\"":
        "“{reading}”",
    "Ignore — this tile is not a second one":
        "Yok say — bu kutucuk ikinci bir tane değil",
    "Ignore — not a tracked item":
        "Yok say — takip edilen bir eşya değil",
    "Manual:":
        "Elle:",
    "a name — a relic may carry its refinement, e.g. {relic}":
        "bir ad — relik geliştirme seviyesini de içerebilir, örn. {relic}",
    "How many:":
        "Kaç tane:",
    "How many of this you actually have":
        "Bundan gerçekte kaç tane var",
    "matches a known item":
        "bilinen bir eşyayla eşleşiyor",
    "will be written as “{name}”":
        "“{name}” olarak yazılacak",
    "no such name — did you mean “{name}”?":
        "böyle bir ad yok — “{name}” mi demek istedin?",
    "no such name — this will not be written":
        "böyle bir ad yok — bu yazılmayacak",
    "Click to see where this came from":
        "Nereden geldiğini görmek için tıkla",
    "Click to see this tile full size":
        "Bu kutucuğu tam boyutta görmek için tıkla",
    "Where this came from":
        "Nereden geldiği",
    "Close  (Esc)":
        "Kapat  (Esc)",
    ("kind", "item"):
        "eşya",
    ("kind", "mastery"):
        "ustalık",
    ("category", "warframe"):
        'Warframe',
    ("category", "primary"):
        'Birincil',
    ("category", "secondary"):
        'İkincil',
    ("category", "melee"):
        'Yakın Dövüş',
    ("category", "archwing"):
        'Archwing',
    ("category", "archgun"):
        'Archgun',
    ("category", "archmelee"):
        'Archmelee',
    ("category", "necramech"):
        'Necramech',
    ("category", "companion"):
        'Yoldaş',
    ("category", "companion_weapon"):
        'Yoldaş Silahı',
    ("category", "beast"):
        'Canavar',
    ("category", "amp"):
        'Amp',
    ("category", "weapon"):
        'Silah',
    ("category", "special"):
        'Özel',
    ("category", "other"):
        'Diğer',
    ("category", "component_only"):
        "yalnızca bileşen",
    ("category", "reward_other"):
        "diğer ödül",
    ("category", "unknown"):
        "bilinmiyor",
    "the {language} names of the game are not downloaded yet: update the game data, then read the recording again":
        "oyunun {language} adları henüz indirilmedi: oyun verisini güncelle, sonra kaydı yeniden oku",
    "the {language} names of the things that are not tracked are missing: update the game data, or they may be read as tracked ones":
        "takip edilmeyen şeylerin {language} adları eksik: oyun verisini güncelle, yoksa takip edilenler gibi okunabilirler",
    "{file} is {width}x{height} pixels, more than the limit of {limit} ([inventory] max_image_pixels in the config).":
        "{file} {width}x{height} piksel; {limit} sınırını aşıyor (config dosyasında [inventory] max_image_pixels).",
    "{file} is too large: {error}":
        "{file} çok büyük: {error}",
    "column fit too weak (score {score}) — is this an inventory recording?":
        "sütun uyumu çok zayıf (puan {score}) — bu bir envanter kaydı mı?",
    "too few populated rows to estimate the row pitch":
        "satır aralığını tahmin etmek için çok az dolu satır var",
    "row fit weak (score {score})":
        "satır uyumu zayıf (puan {score})",
    ("scan stage", "re-reading names"):
        "adlar yeniden okunuyor",
    ("scan stage", "checking repeats"):
        "tekrarlar kontrol ediliyor",
    ("scan stage", "reading stack counts"):
        "yığın sayıları okunuyor",
    ("scan stage", "reading"):
        "okunuyor",
    "cancelled":
        "iptal edildi",
    "{stage} {done}, estimating...":
        "{stage} {done}, süre hesaplanıyor...",
    "{minutes}:{seconds} left":
        "{minutes}:{seconds} kaldı",
    "{seconds}s left":
        "{seconds} sn kaldı",
    "{stage} {percent}  ({done}/{total}, {words} words, {left})":
        "{stage} {percent}  ({done}/{total}, {words} sözcük, {left})",
    "this tile's own name reads \"{own}\", which is longer than \"{page}\" — the picture says which":
        "bu kutucuğun kendi adı “{own}” diye okunuyor; bu, “{page}” adından uzun — hangisi olduğunu görüntü gösterir",
    "the tile reads as the blueprint of {name}, not the built item — the picture says which":
        "kutucuk üretilmiş eşya olarak değil, {name} kalıbı olarak okunuyor — hangisi olduğunu görüntü gösterir",
    "no rank was read under the name, so this may be the blueprint of {name} — the picture says which":
        "adın altında rütbe okunmadı, bu yüzden bu {name} kalıbı olabilir — hangisi olduğunu görüntü gösterir",
    "this tile's own name reads \"{own}\", the page pass read \"{page}\" — the picture says which":
        "bu kutucuğun kendi adı “{own}”, sayfa okuması ise “{page}” diye okudu — hangisi olduğunu görüntü gösterir",
    "the stack count read differently in different frames ({counts}) — {value} is what most of them said":
        "yığın sayısı farklı karelerde farklı okundu ({counts}) — çoğu {value} dedi",
    "{name} has a Prime version, and a reading that lost the word would look exactly like this":
        "{name} eşyasının bir Prime sürümü var ve o sözcüğü kaybeden bir okuma tam böyle görünürdü",
    "the reading does not clearly carry the word {word}":
        "okuma şu sözcüğü net olarak taşımıyor: {word}",
    "folder: {videos} recording(s) and {pictures} screenshot(s)":
        "klasör: {videos} kayıt ve {pictures} ekran görüntüsü",
    ("scan stage", "sampling"):
        "örnekleme",
    "cancelled after {frames} frames — the partial result is still usable":
        "{frames} kareden sonra iptal edildi — kısmi sonuç yine kullanılabilir",
    "this import shows the tab {tab}, which lists the whole inventory: record one tab at a time instead":
        "bu içe aktarma, envanterin tamamını listeleyen {tab} sekmesini gösteriyor: bunun yerine sekmeleri birer birer kaydet",
    "tile grid remembered from an earlier scan: {rows}px rows, {columns}px columns":
        "kutucuk ızgarası önceki bir taramadan hatırlandı: satır {rows}px, sütun {columns}px",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s) (spread {spread}px)":
        "kutucuk ızgarası görüntüden ölçüldü: satır {rows}px, sütun {columns}px, {frames} kareden (sapma {spread}px)",
    "tile grid measured off the picture: {rows}px rows, {columns}px columns, from {frames} frame(s)":
        "kutucuk ızgarası görüntüden ölçüldü: satır {rows}px, sütun {columns}px, {frames} kareden",
    ("scan stage", "sweeping the grid"):
        "ızgara taranıyor",

    # -- collection, ducats, rivens, trading, item window, market -----------
    "Everything recorded: what is held, what each set needs, and what drops it.":
        "Kayıtlı her şey: elde ne var, her setin neye ihtiyacı var ve onu ne veriyor.",
    "Items":
        "Eşyalar",
    "Relics":
        "Relikler",
    "Everything you can hand to the kiosk without costing a set a piece. Checked against every recipe first.":
        "Hiçbir setten parça eksiltmeden büfeye verebileceğin her şey. Önce her tarife karşı kontrol edilir.",
    "{item} (needs {count}x)":
        "{item} ({count}x gerekli)",
    "{ducats} in spare parts":
        "fazla parçalarda {ducats}",
    "{ducats} in mastered sets":
        "ustalaşılmış setlerde {ducats}",
    "Nothing spare on the shelf.":
        "Rafta fazla bir şey yok.",
    "{ducats} of those ducats sit in pieces that also form whole mastered sets below. Trade the parts or sell the set — not both, so they count once here.":
        "Bu Ducats'ın {ducats} kadarı, aşağıdaki ustalaşılmış tam setleri de oluşturan parçalarda. Ya parçaları takas et ya da seti sat — ikisini birden değil; bu yüzden burada bir kez sayılır.",
    "Copies a set no longer has a claim on. A recipe holds its count back while the set is still worth building; once its mastery is banked, the whole holding is surplus — unless the item is itself a piece of something not yet mastered, which keeps its own pieces on the shelf.":
        "Artık hiçbir setin hak iddia etmediği kopyalar. Set hâlâ üretmeye değerken tarif kendi sayısını saklar; ustalığı alınınca elindekinin tamamı fazladır — eşyanın kendisi henüz ustalaşılmamış bir şeyin parçası değilse; o zaman kendi parçaları rafta kalır.",
    "Spare part":
        "Fazla parça",
    "Each":
        "Tanesi",
    "Total":
        "Toplam",
    "Click a part to see its set, a heading to reorder, or the last column once it has left the shelf":
        "Setini görmek için bir parçaya, sıralamak için bir başlığa veya raftan çıkınca son sütuna tıkla",
    "{held} held, {kept} kept back for the recipe":
        "{held} tane var, {kept} tanesi tarif için saklanıyor",
    "The set is complete and mastered — it is offered whole further down as well, and it is worth more to a player than to the kiosk":
        "Set tam ve ustalaşılmış — aşağıda bütün olarak da sunuluyor ve bir oyuncuya büfeden daha çok değer eder",
    "Its set is built, and a built item is not traded, so nothing is kept back. Mastery comes from levelling the one you built.":
        "Seti üretilmiş ve üretilmiş eşya takas edilmiyor, bu yüzden hiçbir şey saklanmıyor. Ustalık ürettiğini seviye atlatmaktan gelir.",
    "Its set is mastered, so nothing is kept back. Check you will not want to build one for its own sake.":
        "Seti ustalaşılmış, bu yüzden hiçbir şey saklanmıyor. Sırf kendisi için bir tane üretmek istemeyeceğinden emin ol.",
    "No mastered set is sitting complete on the shelf.":
        "Rafta tam duran ustalaşılmış set yok.",
    "Click a set to see it, a heading to reorder, or the last column once it has left the shelf":
        "Görmek için bir sete, sıralamak için bir başlığa veya raftan çıkınca son sütuna tıkla",
    "Built more than once — {count}":
        "Birden çok kez üretilen — {count}",
    "Finished items you hold several of. Whether one is spare depends on what else eats it, which is the column on the right.":
        "Birkaç tanesine sahip olduğun bitmiş eşyalar. Birinin fazla olup olmadığı, onu başka neyin tükettiğine bağlı; o da sağdaki sütunda.",
    "Click an item to see it, a heading to reorder, or the last column once one has left the shelf":
        "Görmek için bir eşyaya, sıralamak için bir başlığa veya biri raftan çıkınca son sütuna tıkla",
    "Nothing is kept back: its set is already built, and a built item is not traded. Building another would earn no mastery.":
        "Hiçbir şey saklanmıyor: seti zaten üretilmiş ve üretilmiş eşya takas edilmiyor. Bir tane daha üretmek ustalık kazandırmaz.",
    "Nothing is kept back: its set is already mastered, so the recipe has no further claim. Building one again would mean farming the pieces afresh.":
        "Hiçbir şey saklanmıyor: seti zaten ustalaşılmış, yani tarifin artık bir hakkı yok. Yeniden üretmek parçaları baştan toplamak demek olur.",
    "Nothing is kept back — this is the whole holding.":
        "Hiçbir şey saklanmıyor — elindekinin tamamı bu.",
    "It’s gone":
        "Gitti",
    "Gone?":
        "Yok mu?",
    "Careful: {names} is built out of this. Selling one may cost you that set.":
        "Dikkat: {names} bundan üretiliyor. Birini satmak o sete mal olabilir.",
    "Mastery is kept.":
        "Ustalık korunur.",
    "No pieces of this set are recorded, so there is nothing to take off the shelf.":
        "Bu setin hiçbir parçası kayıtlı değil, raftan alınacak bir şey yok.",
    "These come off the shelf:\n\n{listing}\n\nMastery is kept — the points were banked at rank 30.":
        "Bunlar raftan çıkar:\n\n{listing}\n\nUstalık korunur — puanlar 30. rütbede alındı.",
    "(bid {price}p)":
        "(teklif {price}p)",
    "Search items...":
        "Eşya ara...",
    "Mastered":
        "Ustalaşıldı",
    "Not mastered":
        "Ustalaşılmadı",
    "Select an item to see its set composition, ducat values and which relics drop each piece.":
        "Set bileşimini, Ducats değerlerini ve her parçayı hangi reliklerin verdiğini görmek için bir eşya seç.",
    "{name}   built":
        "{name}   üretilmiş",
    "No matches.":
        "Eşleşme yok.",
    "No set pieces recorded for this item — it may be built from a blueprint and raw materials only.":
        "Bu eşya için kayıtlı set parçası yok — yalnızca bir kalıp ve ham maddelerden üretiliyor olabilir.",
    "Needed":
        "Gereken",
    "{held}  (need {count} more)":
        "{held}  ({count} tane daha gerekli)",
    "Relics dropping {name}":
        "{name} veren relikler",
    "No relic data.":
        "Relik verisi yok.",
    "{relic}   ·   you hold {held}":
        "{relic}   ·   sende {held}",
    "{relic}   ·   none held":
        "{relic}   ·   hiç yok",
    "Search relics, e.g. Axi H3...":
        "Relik ara, örn. Axi H3...",
    "Select a relic to see what it drops and whether it is vaulted.":
        "Ne verdiğini ve kasada olup olmadığını görmek için bir relik seç.",
    "(vaulted)":
        "(kasada)",
    "({count} different relics share this name)":
        "({count} farklı relik bu adı paylaşıyor)",
    "VAULTED":
        "KASADA",
    "{share} of sources vaulted":
        "kaynakların {share} kadarı kasada",
    "Library":
        "Kütüphane",
    "What rivens for a weapon actually trade for — DE's weekly numbers for PC, real trades rather than listings. The roll dominates any single price; these are ballpark figures.":
        "Bir silahın Riven'ları gerçekte kaça takas ediliyor — DE'nin PC için haftalık sayıları; ilanlar değil gerçek takaslar. Her bir fiyatı en çok Riven'ın özellikleri belirler; bunlar yaklaşık rakamlardır.",
    "This week could not be fetched: {error}":
        "Bu hafta alınamadı: {error}",
    "The week's riven prices could not be fetched: {error}\n\nThe next attempt happens on the next program start. The data changes once a week, so nothing is missed by waiting.":
        "Haftanın Riven fiyatları alınamadı: {error}\n\nSonraki deneme program bir sonraki açılışında yapılır. Veri haftada bir değişir, beklemekle bir şey kaçmaz.",
    "Reading the week…":
        "Hafta okunuyor…",
    "No data yet — the first successful weekly fetch fills this page.":
        "Henüz veri yok — ilk başarılı haftalık indirme bu sayfayı doldurur.",
    "Weapons":
        "Silahlar",
    "The stored weeks hold no weapon rows.":
        "Saklanan haftalarda silah satırı yok.",
    "Filter by weapon name":
        "Silah adına göre filtrele",
    "Every type":
        "Tüm türler",
    "Weapon":
        "Silah",
    "Type":
        "Tür",
    "Median unrolled":
        "Ortanca (çevrilmemiş)",
    "Median rolled":
        "Ortanca (çevrilmiş)",
    "Max rolled":
        "Maks (çevrilmiş)",
    "Trades":
        "Takaslar",
    "Click a weapon for its week-by-week history, or a heading to reorder the list":
        "Haftalık geçmişi için bir silaha veya sıralamak için bir başlığa tıkla",
    "Faint rows have two trades or fewer on record — a rumour, not a price. Trades reads week / all stored weeks.":
        "Soluk satırlarda kayıtlı takas iki veya daha az — fiyat değil, söylenti. Takaslar: bu hafta / tüm kayıtlı haftalar.",
    "Weapons — {shown} of {total}":
        "Silahlar — {shown}/{total}",
    "Weapons — {total}":
        "Silahlar — {total}",
    "Veiled":
        "Kapalı",
    "What an unopened riven of each type went for this week — the baseline under every unveiled number above.":
        "Her türden açılmamış bir Riven'ın bu hafta kaça gittiği — yukarıdaki her açılmış sayının taban çizgisi.",
    "Avg":
        "Ort",
    "Median":
        "Ortanca",
    "Min–Max":
        "Min–Maks",
    "{type} riven  ·  history grows locally — a week the tool never saw stays a gap":
        "{type} Riven  ·  geçmiş yerel olarak büyür — programın hiç görmediği hafta boşluk olarak kalır",
    "Week":
        "Hafta",
    "Trades unrolled":
        "Takas (çevrilmemiş)",
    "Avg rolled":
        "Ort (çevrilmiş)",
    "Min–Max rolled":
        "Min–Maks (çevrilmiş)",
    "Stddev rolled":
        "Std sapma (çevrilmiş)",
    "Trades rolled":
        "Takas (çevrilmiş)",
    "Jan":
        "Oca",
    "Feb":
        "Şub",
    "Mar":
        "Mar",
    "Apr":
        "Nis",
    ("month", "May"):
        "May",
    "Jun":
        "Haz",
    "Jul":
        "Tem",
    "Aug":
        "Ağu",
    "Sep":
        "Eyl",
    "Oct":
        "Eki",
    "Nov":
        "Kas",
    "Dec":
        "Ara",
    "{month} {day}":
        "{day} {month}",
    "Prime sets you are missing parts of, as a message for the trading chat.":
        "Parçaları eksik olan Prime setlerin, takas sohbeti için mesaj olarak.",
    "Prime parts no set of yours needs, as a message for the trading chat.":
        "Hiçbir setinin ihtiyaç duymadığı Prime parçalar, takas sohbeti için mesaj olarak.",
    "Sets missing at most":
        "En çok",
    "parts (0 = no limit)":
        "parçası eksik (0 = sınır yok)",
    "Cheapest seller asks at most":
        "En ucuz satıcı en çok",
    "platinum (0 = no limit)":
        "Platinum istesin (0 = sınır yok)",
    "Only sets I have not mastered":
        "Yalnızca ustalaşmadığım setler",
    "Vaulted only":
        "Yalnızca kasadakiler",
    "Include parts without a price":
        "Fiyatı olmayan parçaları dahil et",
    "Trade for":
        "Takas karşılığı",
    "Message":
        "Mesaj",
    "Copy message":
        "Mesajı kopyala",
    "Save as CSV...":
        "CSV olarak kaydet...",
    "Save as HTML...":
        "HTML olarak kaydet...",
    "Open in browser":
        "Tarayıcıda aç",
    "Save as CSV opens in a spreadsheet; Save as HTML makes a page to look at, print or send. Open in browser writes that page to {path}, replacing it each time.":
        "CSV olarak kaydet bir hesap tablosunda açılır; HTML olarak kaydet bakılacak, yazdırılacak veya gönderilecek bir sayfa oluşturur. Tarayıcıda aç bu sayfayı {path} dosyasına yazar ve her seferinde üzerine yazar.",
    "Could not save the setting: {error}":
        "Ayar kaydedilemedi: {error}",
    "Stock last changed: {stock}. Mastery last imported: {mastery}. Import first if either is old.":
        "Stok son değişiklik: {stock}. Ustalık son içe aktarma: {mastery}. Biri eskiyse önce içe aktar.",
    "never recorded":
        "hiç kaydedilmedi",
    "not recorded yet":
        "henüz kayıtlı değil",
    "Got one":
        "Bir tane aldım",
    "No part matches the filters.":
        "Filtrelere uyan parça yok.",
    "Count":
        "Adet",
    "Needs":
        "Gereken",
    "Got it?":
        "Aldın mı?",
    "Nothing to copy: no part matches the filters.":
        "Kopyalanacak bir şey yok: filtrelere uyan parça yok.",
    "Click an item to see its set, a heading to reorder, or the last column once it is booked":
        "Setini görmek için bir eşyaya, sıralamak için bir başlığa veya işlendikten sonra son sütuna tıkla",
    "{price}p · {age}":
        "{price}p · {age}",
    "Could not write {path}: {error}":
        "{path} yazılamadı: {error}",
    "Save the list as CSV":
        "Listeyi CSV olarak kaydet",
    "CSV (*.csv);;All files (*)":
        "CSV (*.csv);;Tüm dosyalar (*)",
    "Save the list as a web page":
        "Listeyi web sayfası olarak kaydet",
    "Web page (*.html);;All files (*)":
        "Web sayfası (*.html);;Tüm dosyalar (*)",
    "Saved the page to {path}.":
        "Sayfa şuraya kaydedildi: {path}.",
    "Opened {path}":
        "Açıldı: {path}",
    "Copied ({count} characters). Paste it into the chat.":
        "Kopyalandı ({count} karakter). Sohbete yapıştır.",
    "Copied":
        "Kopyalandı",
    "{date} ({age})":
        "{date} ({age})",
    "Piece":
        "Parça",
    "needs {pieces}":
        "gereken: {pieces}",
    "{need}   (+{count} spare)":
        "{need}   (+{count} fazla)",
    "Every piece is here — this set can be built.":
        "Tüm parçalar burada — bu set üretilebilir.",
    "Relics that drop the missing pieces. \"Held\" counts what is in your inventory, at the refinement it is stored at — a relic you own is a relic you can open whether or not it still drops.":
        "Eksik parçaları veren relikler. “Sende” sütunu envanterinde olanı, kayıtlı geliştirme seviyesinde sayar — sahip olduğun bir relik, hâlâ düşüyor olsun olmasın açabileceğin bir reliktir.",
    "Double-click a relic to see everything it drops":
        "Verdiği her şeyi görmek için bir reliğe çift tıkla",
    "{held} of {total} pieces held":
        "{total} parçadan {held} tanesi sende",
    "built x{count}":
        "üretilmiş x{count}",
    "{count} (1 kept)":
        "{count} (1 saklanır)",
    "0 (1 to keep)":
        "0 (1 saklanacak)",
    ("list", "and"):
        "ve",
    "Keep one {item} for myself, not for crafting {parents}":
        "Kendime bir {item} sakla, {parents} üretiminde kullanma",
    "With the box ticked the tool counts one {item} more than {parents} needs, and holds that many sets of pieces back.":
        "Kutu işaretliyken program {parents} için gerekenden bir {item} fazla sayar ve o kadar set parçayı saklar.",
    "Keep one {item} for myself, not for crafting the items built from it":
        "Kendime bir {item} sakla, ondan üretilen eşyalarda kullanma",
    "With the box ticked the tool counts one {item} more than the items built from it needs, and holds that many sets of pieces back.":
        "Kutu işaretliyken program ondan üretilen eşyaların gerektirdiğinden bir {item} fazla sayar ve o kadar set parçayı saklar.",
    "No price here is newer than {age}.":
        "Buradaki hiçbir fiyat {age} süresinden daha yeni değil.",
    "Refreshing is paused: warframe.market refused a request less than {age} ago.":
        "Yenileme duraklatıldı: warframe.market {age} süresinden kısa bir zaman önce bir isteği reddetti.",
    "{count} request(s) at two a second — about {seconds} second(s).":
        "Saniyede iki istekle {count} istek — yaklaşık {seconds} saniye.",
    "Look up platinum prices ({count})":
        "Platinum fiyatlarına bak ({count})",
    "Platinum prices are current":
        "Platinum fiyatları güncel",
    "{cost} Prices fetched in the last {age} are not asked again, except {count} that an older version of the tracker stored.":
        "{cost} Son {age} içinde alınan fiyatlar yeniden sorulmaz; programın eski bir sürümünün kaydettiği {count} tanesi hariç.",
    "{cost} Prices fetched in the last {age} are not asked again.":
        "{cost} Son {age} içinde alınan fiyatlar yeniden sorulmaz.",
    "Refresh all prices ({count})":
        "Tüm fiyatları yenile ({count})",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone, except {count} that an older version of the tracker stored.":
        "{cost} Bir fiyat {age} boyunca güncel sayılsa da yeniden sorar; {recent} süresinden kısa zaman önce bakılan dokunulmadan kalır, programın eski bir sürümünün kaydettiği {count} tanesi hariç.",
    "{cost} Asks again although a price counts as current for {age}; one checked less than {recent} ago is left alone.":
        "{cost} Bir fiyat {age} boyunca güncel sayılsa da yeniden sorar; {recent} süresinden kısa zaman önce bakılan dokunulmadan kalır.",
    "Every price here was checked less than {age} ago.":
        "Buradaki her fiyata {age} süresinden kısa zaman önce bakıldı.",
    "Nothing here is traded on warframe.market.":
        "Buradaki hiçbir şey warframe.market'te takas edilmiyor.",
    "Stopped: warframe.market refused a request in the meantime.":
        "Durduruldu: warframe.market bu sırada bir isteği reddetti.",
    "Fetching the market's item list…":
        "Pazarın eşya listesi alınıyor…",
    "Asking warframe.market… {done} of {total}":
        "warframe.market'e soruluyor… {done}/{total}",
    "No refresh for {age}.":
        "{age} boyunca yenileme yok.",
    "warframe.market has not been asked yet.":
        "warframe.market'e henüz sorulmadı.",
    "Prices from warframe.market, checked {dates}.":
        "Fiyatlar warframe.market'ten, bakılma tarihi: {dates}.",
    "the index is larger than {count} bytes":
        "dizin {count} bayttan büyük",
    "warframe.market is rate-limiting this connection ({code}).":
        "warframe.market bu bağlantıya hız sınırı uyguluyor ({code}).",
    "warframe.market refused the request ({code}).":
        "warframe.market isteği reddetti ({code}).",
    "warframe.market answered {code}":
        "warframe.market şu yanıtı verdi: {code}",
    "warframe.market sent something that is not JSON":
        "warframe.market JSON olmayan bir şey gönderdi",
    "the item list came back empty":
        "eşya listesi boş döndü",
    "nothing in warframe.market's item list matches the stored game data":
        "warframe.market'in eşya listesindeki hiçbir şey kayıtlı oyun verisiyle eşleşmiyor",
    ("dative", "{count} days"):
        "{count} gün",
    "{count} days":
        "{count} gün",
    "the riven file did not parse: {error}":
        "Riven dosyası ayrıştırılamadı: {error}",
    "no sources.riven_prices_url is configured":
        "sources.riven_prices_url ayarlanmamış",
    "the riven file parsed to {count} rows where a week has ~800 — refusing to store it":
        "Riven dosyası {count} satıra ayrıştırıldı; bir haftada yaklaşık 800 olur — saklanmıyor",
    "the riven file is not readable text: {error}":
        "Riven dosyası okunabilir bir metin değil: {error}",
    "{first} to {last}":
        "{first} – {last}",
    "Companions":
        "Yoldaşlar",
    "Companion Weapons":
        "Yoldaş Silahları",
    "Arch-Gun":
        'Archgun',
    "Parts (same ducat value)":
        "Parçalar (aynı Ducats değeri)",
    "Platinum":
        "Platinum",
    "Parts or platinum":
        "Parça veya Platinum",
    "{days} d ago":
        "{days} gün önce",
    "needs {n}x {item}":
        "gereken: {n}x {item}",
    "{path} is not a folder of your own that only you can open":
        "{path} yalnızca senin açabildiğin, sana ait bir klasör değil",
    # -- words for a first-time user, window sizes -----------------------------
    '{parts} parts and {items} built items read from a recording, last import {when}':
        'Bir kayıttan okundu: {parts} parça ve {items} üretilmiş eşya, son içe aktarma {when}',
    'Deleted {holdings}, and {imports} import(s) from the history.\n\n{where}\n\nThe tracker starts again now.':
        'Silindi: {holdings}; ayrıca geçmişten {imports} içe aktarma.\n\n{where}\n\nProgram şimdi yeniden başlıyor.',
    'Saved {holdings} and {dismissed} dismissed reading(s) to {path}.':
        '{path} konumuna kaydedildi: {holdings}; yok sayılan okuma: {dismissed}.',
    'Recorded now: {holdings}.':
        'Şu an kayıtlı: {holdings}.',
    'In the backup: {holdings}, written {time}.':
        'Yedekte: {holdings}; yazılma zamanı {time}.',
    'Restored {holdings} and {dismissed} dismissed reading(s).':
        'Geri yüklendi: {holdings}; yok sayılan okuma: {dismissed}.',
    'Remove everything listed as {where}?':
        '{where} olarak listelenen her şey kaldırılsın mı?',
    'Removed {holdings}.':
        'Kaldırıldı: {holdings}.',
    '{total} part(s) across {rows} kind(s)':
        '{total} parça, {rows} çeşit',
    '{total} built item(s) across {rows} kind(s)':
        '{total} üretilmiş eşya, {rows} çeşit',
    '{total} relic(s) across {rows} kind(s)':
        '{total} relik, {rows} çeşit',
    '{rows} item(s) marked as mastered':
        'Ustalaşıldı olarak işaretli eşya: {rows}',
    '{total} relic(s) across {rows} kind(s) — {where}':
        '{total} relik, {rows} çeşit — {where}',
    'the inventory has been deleted since':
        'envanter o zamandan beri silindi',
    'The reading failed: {detail}':
        'Okuma başarısız oldu: {detail}',
    '"Read the names" recognised no name in these regions.':
        '“Adları oku” bu bölgelerde hiçbir ad tanıyamadı.',
    'Nothing was recognised':
        'Hiçbir şey tanınmadı',
    'No weapon matches the filter.':
        'Filtreyle eşleşen silah yok.',
    'Warframe probably uses this key itself. A key the game leaves alone, such as a function key, is safer.':
        'Warframe bu tuşu büyük olasılıkla kendisi kullanıyor. Oyunun dokunmadığı bir tuş, örneğin bir işlev tuşu, daha güvenlidir.',
    'parts with ducats':
        'Ducats değeri olan parçalar',
    'set pieces':
        'set parçaları',
    'rewards not matched':
        'eşleştirilemeyen ödüller',
    'look-alike names':
        'birbirine benzeyen adlar',
    "names in the game's language":
        'oyun dilindeki adlar',
    'relics the page lists as dropping':
        'sayfada düştüğü listelenen relikler',
    'relic names known':
        'bilinen relik adları',
    'names available':
        'erişilebilir adlar',
    'could not reach {host}; check your internet connection':
        '{host} adresine ulaşılamadı; internet bağlantını kontrol et',
    'could not reach the server; check your internet connection':
        'sunucuya ulaşılamadı; internet bağlantını kontrol et',
    'something went wrong inside the tracker; the log file says more':
        'programın içinde bir şeyler ters gitti; ayrıntılar günlük dosyasında',
    'create a report: Settings, tab Rewards':
        'rapor oluştur: Ayarlar, Ödüller sekmesi',
    '{key} is not a known key name':
        '{key} bilinen bir tuş adı değil',
    'does not load ({hint})':
        'yüklenmiyor ({hint})',
    'Building the item list from {count} downloaded file(s)…':
        'İndirilen dosyalardan eşya listesi oluşturuluyor (adet: {count})…',
    'Item list built — {total} name(s) to match against. Vault status is not in it; Setup fetches that.':
        'Eşya listesi oluşturuldu — eşleştirilecek {total} ad. Kasa durumu içinde yok; onu Kurulum getirir.',
    'No game data yet — open Setup and press Download game data.':
        'Henüz oyun verisi yok — Kurulum sayfasını aç ve “Oyun verisini indir” düğmesine bas.',
    'Could not build the item list: {message} — open Setup and press Download game data.':
        'Eşya listesi oluşturulamadı: {message} — Kurulum sayfasını aç ve “Oyun verisini indir” düğmesine bas.',
    'Remove these lines and use the measured values?':
        'Bu satırlar kaldırılıp ölçülen değerler kullanılsın mı?',
    'Wrong picture?':
        'Yanlış görüntü mü?',
    'The kiosk pays {ducats} ducats. You have {held} now and {after} afterwards. {fate}':
        'Büfe {ducats} Ducats öder. Şu an {held} tane var, sonra {after} kalır. {fate}',
    'You have {held} now and {after} afterwards. Mastery is kept.':
        'Şu an {held} tane var, sonra {after} kalır. Ustalık korunur.',
    'Every piece held and the mastery already banked. Building these earns no points, so the pieces are worth more at the kiosk than in the foundry — and the whole set is worth more to another player than to the kiosk.':
        'Tüm parçalar sende ve ustalığı zaten alınmış. Bunları üretmek puan kazandırmaz, bu yüzden parçalar atölyeden çok büfede değer eder — tam set de başka bir oyuncuya büfeden daha çok değer eder.',
    'Marked as gone: {count} × {name}. You now have {after}.':
        'Gitti olarak işaretlendi: {count} × {name}. Şimdi sende {after} tane var.',
    'Marked as gone: 1 {name} set.':
        'Gitti olarak işaretlendi: 1 {name} seti.',
    'Mark as gone?':
        'Gitti olarak işaretlensin mi?',
    'Mark 1 built {name} as gone?':
        'Üretilmiş 1 {name} gitti olarak işaretlensin mi?',
    'Mark set as gone?':
        'Set gitti olarak işaretlensin mi?',
    'Mark 1 {name} set as gone?':
        '1 {name} seti gitti olarak işaretlensin mi?',
    'The first figure is the lowest asking price; "bid" is the highest offer of a buyer.':
        'İlk sayı istenen en düşük fiyat; “teklif” ise bir alıcının en yüksek teklifi.',
    'No open fissure matches the buttons above.':
        'Yukarıdaki düğmelerle eşleşen açık çatlak yok.',
    'No relic of yours is of the era you picked.':
        'Seçtiğin çağa ait reliğin yok.',
    'No relics are recorded yet. Record your relics on the Import page, or add them under Collection → Add and correct.':
        'Henüz kayıtlı relik yok. Reliklerini İçe aktar sayfasında kaydet veya Koleksiyon → Ekle ve düzelt altından ekle.',
    'None of your relics drops a part you are missing.':
        'Reliklerinin hiçbiri eksik bir parçanı düşürmüyor.',
    'The letter and the number after a part: how rare it is in this relic, and the chance to get it from one opening.':
        'Bir parçadan sonraki harf ve sayı: bu relikte ne kadar nadir olduğu ve tek bir açılışta çıkma olasılığı.',
    'No game data yet. Every tile would match nothing and the review would come back empty — open Setup and press Download game data first. It reuses what is already downloaded.':
        "Henüz oyun verisi yok. Hiçbir kutucuk eşleşmez ve kontrol boş döner — önce Kurulum'u açıp “Oyun verisini indir” düğmesine bas. Zaten indirilmiş olanlar yeniden kullanılır.",
    'Whole inventory recorded':
        'Envanterin tamamı kaydedilmiş',
    'This import shows the tab {tab}, which lists your whole inventory. The tool does not track most of what is on it, and the review will ask you many questions. Better record one tab at a time: the first step on this page lists them.\n\nReview it anyway?':
        'Bu içe aktarma, envanterinin tamamını listeleyen {tab} sekmesini gösteriyor. Program oradaki şeylerin çoğunu takip etmez ve kontrol sana çok soru soracak. Sekmeleri birer birer kaydetmek daha iyi: bu sayfadaki ilk adım onları listeler.\n\nYine de kontrol edilsin mi?',
    'Discard the scan?':
        'Tarama atılsın mı?',
    'There is nothing to match tiles against yet — open Setup and press Download game data first.':
        "Kutucukları eşleştirecek henüz bir şey yok — önce Kurulum'u açıp “Oyun verisini indir” düğmesine bas.",
    'No game data yet':
        'Henüz oyun verisi yok',
    'There is no game data yet, so no tile could match anything — open Setup, press Download game data, and scan again.':
        "Henüz oyun verisi yok, bu yüzden hiçbir kutucuk eşleşemez — Kurulum'u aç, “Oyun verisini indir” düğmesine bas ve yeniden tara.",
    'No inventory was found in this recording. Record one tab of the inventory per recording or screenshot, as the guide says under "Record your inventory".':
        'Bu kayıtta envanter bulunamadı. Rehberde “Record your inventory” başlığı altında anlatıldığı gibi, her kayıtta veya ekran görüntüsünde envanterin bir sekmesini kaydet.',
    'Continue without them?':
        'Onlar olmadan devam edilsin mi?',
    'Mark as not mastered':
        'Ustalaşılmadı işaretle',
    'Restore this backup?':
        'Bu yedek geri yüklensin mi?',
    'Replace what is recorded with the backup?':
        'Kayıtlı olanların yerine yedek konsun mu?',
    '{label}: removed':
        '{label}: kaldırıldı',
    'Remove this source?':
        'Bu kaynak kaldırılsın mı?',
    'Mastery cannot be re-scanned, so save a backup first if you are unsure.':
        'Ustalık yeniden taranamaz; emin değilsen önce bir yedek kaydet.',
    'No relics yet. Use the Import page.':
        'Henüz relik yok. İçe aktar sayfasını kullan.',
    'No game data yet. Open Setup.':
        "Henüz oyun verisi yok. Kurulum'u aç.",
    'Drawings over the game window. Mouse clicks go through them to the game, and nothing is sent to it. While the reward overlay is up, the tool looks at the heading of the reward screen to know when to take it away, and at your left clicks if it counts your pick.':
        "Oyun penceresinin üzerine yapılan çizimler. Fare tıklamaları içlerinden geçip oyuna gider ve oyuna hiçbir şey gönderilmez. Ödül overlay'i ekrandayken program, onu ne zaman kaldıracağını bilmek için ödül ekranının başlığına, seçimini sayıyorsa da sol tıklamalarına bakar.",
    "All back to the theme's colours":
        'Tümünü tema renklerine döndür',
    "Back to the theme's colour":
        'Tema rengine dön',
    'No piece matches the filter and the buttons above.':
        'Filtreyle ve yukarıdaki düğmelerle eşleşen parça yok.',
    'Every piece held and the mastery still owed. Building these is the shortest way to move the number at the top of the page.':
        'Tüm parçalar sende ve ustalığı hâlâ alınmamış. Bunları üretmek sayfanın üstündeki sayıyı artırmanın en kısa yolu.',
    'Marked as built: 1 {name}. The parts it took came off your inventory.':
        'Üretildi olarak işaretlendi: 1 {name}. Kullanılan parçalar envanterinden düşüldü.',
    'Mark as built?':
        'Üretildi olarak işaretlensin mi?',
    'Mark 1 {name} as built?':
        '1 {name} üretildi olarak işaretlensin mi?',
    'game window name {window_class}   ·   hotkey {hotkey}':
        'oyun penceresi adı {window_class}   ·   kısayol tuşu {hotkey}',
    'not found — nothing matches {window_class}. "Detect..." (Settings, tab Capture) lists what is open.':
        'bulunamadı — {window_class} ile eşleşen pencere yok. “Algıla...” (Ayarlar, Yakalama sekmesi) açık pencereleri listeler.',
    'Press the hotkey on a reward screen and the tool switches to this page, with the four options ranked. Its window does not come to the front by itself.':
        'Ödül ekranında kısayol tuşuna bas; program bu sayfaya geçer ve dört seçeneği sıralar. Penceresi kendiliğinden öne gelmez.',
    'Key name, e.g. F8':
        'Tuş adı, ör. F8',
    'Game window name':
        'Oyun penceresi adı',
    'Move pictures to the trash after':
        'Görüntüleri çöpe taşıma süresi:',
    'No window name':
        'Pencere adı yok',
    'Written to {path}.\nThe hotkey and the window name are in use from now on; no restart is needed.':
        '{path} dosyasına yazıldı.\nKısayol tuşu ve pencere adı artık kullanılıyor; yeniden başlatma gerekmez.',
    '"{key}" is not a key name the tool knows (it wants names such as F8, PAUSE or BACKSLASH). Use "Choose a key..." and press the key instead.':
        '“{key}” programın tanıdığı bir tuş adı değil (F8, PAUSE veya BACKSLASH gibi adlar bekler). Bunun yerine “Tuş seç...” kullan ve tuşa bas.',
    'Game window name is empty, so nothing was saved. It is the name the desktop knows the game\'s window by, and without it no screen can be read. With Warframe running, "Detect..." lists the open windows: double-click the game\'s.':
        'Oyun penceresi adı boş olduğu için hiçbir şey kaydedilmedi. Bu, masaüstünün oyun penceresini tanıdığı addır; o olmadan hiçbir ekran okunamaz. Warframe çalışırken “Algıla...” açık pencereleri listeler: oyununkine çift tıkla.',
    'Delete your inventory now?':
        'Envanterin şimdi silinsin mi?',
    'Delete everything now?':
        'Her şey şimdi silinsin mi?',
    'Restart now?':
        'Şimdi yeniden başlatılsın mı?',
    'Something is missing: {detail}. "Create report" (Settings, tab Rewards) lists every part.':
        'Eksik bir şey var: {detail}. “Rapor oluştur” (Ayarlar, Ödüller sekmesi) her bileşeni listeler.',
    'Choose file...':
        'Dosya seç...',
    'There is no X display, so the game window cannot be looked for. Warframe runs through XWayland on a Wayland desktop; if this stays, "Create report" (Settings, tab Rewards) tells more.':
        'X ekranı yok, bu yüzden oyun penceresi aranamıyor. Warframe, Wayland masaüstünde XWayland üzerinden çalışır; bu durum sürerse “Rapor oluştur” (Ayarlar, Ödüller sekmesi) daha fazlasını söyler.',
    'No keyboard device can be read, although the "input" group is active. Is a keyboard connected? "Create report" (Settings, tab Rewards) lists what the tool sees.':
        '“input” grubu etkin olduğu halde hiçbir klavye aygıtı okunamıyor. Klavye bağlı mı? “Rapor oluştur” (Ayarlar, Ödüller sekmesi) programın neler gördüğünü listeler.',
    'The message and the web page are written in English, because other players read them.':
        'Mesaj ve web sayfası İngilizce yazılır, çünkü onları başka oyuncular okur.',
    'Booked: 1 × {name}. You now have {count}.':
        'İşlendi: 1 × {name}. Şimdi sende {count} tane var.',
    'Undone. You have {count} × {name} again.':
        'Geri alındı. Sende yine {count} × {name} var.',
    'You are not missing a part of any Prime set.':
        'Hiçbir Prime setinde eksik parçan yok.',
    'No spare Prime part: every part you hold is still needed by a set of yours.':
        'Fazla Prime parça yok: elindeki her parçaya setlerinden biri hâlâ ihtiyaç duyuyor.',
    'Nothing was undone: the number of {name} has changed since.':
        'Hiçbir şey geri alınmadı: {name} sayısı o zamandan beri değişti.',
    'You have {held} now and {after} afterwards.':
        'Şu an {held} tane var, sonra {after} kalır.',
    'Mark 1 {name} as gone?':
        '1 {name} gitti olarak işaretlensin mi?',
    'Adds 1 of this part to your stock; Undo above takes it back.':
        'Stoğuna bu parçadan 1 tane ekler; yukarıdaki “Geri al” onu geri alır.',
    'Undo':
        'Geri al',
    'Takes this one booking back':
        'Yalnızca bu işlemi geri alır',
    'Nothing to show yet: the game data is not downloaded. Open Setup (bottom left) and press Download game data.':
        "Henüz gösterilecek bir şey yok: oyun verisi indirilmemiş. Kurulum'u aç (sol altta) ve “Oyun verisini indir” düğmesine bas.",
    'Nothing to show yet: no inventory is recorded. Record it on the Import page, or add items by hand under Collection → Add and correct.':
        'Henüz gösterilecek bir şey yok: kayıtlı envanter yok. İçe aktar sayfasında kaydet veya eşyaları Koleksiyon → Ekle ve düzelt altından elle ekle.',
    'Take import back?':
        'İçe aktarma geri alınsın mı?',
    'Choose a key...':
        'Tuş seç...',
    'The lookup failed: {error}':
        'Sorgu başarısız: {error}',
    'Next automatic run: within {minutes} minutes if pictures are missing, and after the next import':
        'Sıradaki otomatik çalışma: görsel eksikse {minutes} dakika içinde ve sonraki içe aktarmadan sonra',
    'Marks everything this account has ever levelled to its rank cap, including items levelled and sold long ago. A scan cannot see those — nothing about them is on screen. With your account id in and the switch below on, the tool fetches your profile by itself, once a day.':
        'Bu hesabın rütbe sınırına kadar seviye atlattığı her şeyi işaretler; uzun zaman önce seviye atlatılıp satılanlar dahil. Tarama bunları göremez — ekranda onlarla ilgili hiçbir şey yoktur. Hesap kimliğin girilmiş ve aşağıdaki anahtar açıksa program profilini günde bir kez kendiliğinden alır.',
    'Next automatic fetch: within {minutes} minutes':
        'Sıradaki otomatik alma: {minutes} dakika içinde',
    'This relic is not in the game data.':
        'Bu relik oyun verisinde yok.',
    ('riven', 'Rifle'):
        'Tüfek',
    ('riven', 'Shotgun'):
        'Pompalı Tüfek',
    ('riven', 'Pistol'):
        'Tabanca',
    ('riven', 'Melee'):
        'Yakın Dövüş',
    ('riven', 'Archgun'):
        'Archgun',
    ('riven', 'Companion Weapon'):
        'Yoldaş Silahı',
    ('mission', 'Capture'):
        'Ele Geçirme',
    ('mission', 'Extermination'):
        'Yok Etme',
    # -- added by tests/tools/catalogue_sync.py -------------------------------
    'That is not an account id: it has 24 characters, only the digits 0 to 9 and the letters a to f.':
        'Bu bir hesap kimliği değil: 24 karakterdir, yalnızca 0-9 arası rakamlar ve a-f arası harfler.',
    'yesterday':
        'dün',
    'last update {stamp} ({age})':
        'son güncelleme {stamp} ({age})',
    'found, last written {when} ({age})':
        'bulundu, son yazılma {when} ({age})',
    'Vault status refreshed {age}.':
        'Kasa durumu yenilendi: {age}.',
    'Type the name of an item first.':
        'Önce bir eşya adı yaz.',
    'Already taken back. The table still shows what the import wrote.':
        'Zaten geri alındı. Tablo, içe aktarmanın yazdıklarını göstermeye devam eder.',
    'mods':
        'mod',
    'arcanes':
        'arcane',
    'This deletes every part, item, relic, mod and arcane you own, all mastery, the import history and the dismissed readings.\n\nSettings, the downloaded game data, prices and the riven history stay.\n\nA backup of what is deleted goes to the trash first; "Restore from a backup..." on the Collection page, tab "Add and correct", reads it.\n\nThe tracker then starts again.':
        "Bu, sahip olduğun her parçayı, eşyayı, reliği, modu ve Arcane'i, tüm ustalığı, içe aktarma geçmişini ve yok sayılan okumaları siler.\n\nAyarlar, indirilen oyun verisi, fiyatlar ve Riven geçmişi kalır.\n\nSilinenlerin yedeği önce çöp kutusuna gider; Koleksiyon sayfasında “Ekle ve düzelt” sekmesindeki “Yedekten geri yükle...” onu okur.\n\nSonra program yeniden başlar.",
    'Parts, built items, mastery, relics, mods, arcanes and the readings you have dismissed — everything you put in, and nothing that can be rebuilt from the manifests. Restoring replaces what is recorded.':
        "Parçalar, üretilmiş eşyalar, ustalık, relikler, modlar, Arcane'ler ve yok saydığın okumalar — senin girdiğin her şey; oyun dosyalarından yeniden oluşturulabilen hiçbir şey yok. Geri yüklemek kayıtlı olanların yerini alır.",
    'This backup is from before mods and arcanes were kept; yours stay as they are.':
        "Bu yedek, modlar ve Arcane'ler tutulmaya başlanmadan önceye ait; seninkiler olduğu gibi kalır.",
    'From {source}.':
        'Kaynak: {source}.',
    ('kind', 'mod'):
        'mod',
    ('kind', 'arcane'):
        'arcane',
    'read from a file':
        'dosyadan okundu',
    '{total} mod(s) and arcane(s) across {rows} kind(s) — {where}':
        '{total} mod ve arcane, {rows} çeşit — {where}',
    'warframe.market sent no list of orders':
        'warframe.market ilan listesi göndermedi',
    '{total} mod(s) and arcane(s) across {rows} kind(s)':
        '{total} mod ve arcane, {rows} çeşit',
    'Rank 0':
        'Seviye 0',
    'Max rank':
        'Maks. seviye',
    'Prices of mods and arcanes':
        'Mod ve Arcane fiyatları',
    'Fetch the prices of mods and arcanes by itself':
        'Mod ve Arcane fiyatlarını kendiliğinden al',
    'While the tracker is open it asks warframe.market by itself, one request for each mod or arcane, what you hold first. Prices of Prime parts still come only when you press a button or the reward hotkey.':
        "Program açıkken warframe.market'e kendiliğinden sorar; her mod veya Arcane için bir istek, önce sende olanlar. Prime parçaların fiyatları yine yalnızca bir düğmeye veya ödül kısayol tuşuna bastığında gelir.",
    'Requests a minute, at most':
        'Dakikada en fazla istek',
    'Ask for a price again after':
        'Fiyatı yeniden sorma süresi',
    '{current} of {total} prices are current.':
        '{total} fiyattan {current} tanesi güncel.',
    "warframe.market's item list has no mods or arcanes stored yet.":
        "warframe.market'in eşya listesinde henüz kayıtlı mod veya arcane yok.",
    'Switched off.':
        'Kapalı.',
    'Asking warframe.market now.':
        "Şu anda warframe.market'e soruluyor.",
    'Paused: warframe.market refused a request less than {age} ago.':
        'Duraklatıldı: warframe.market {age} süresinden kısa bir zaman önce bir isteği reddetti.',
    'Waiting until {time}: the last request got no answer or failed.':
        'Saat {time} olana kadar bekleniyor: son istek yanıtsız kaldı veya başarısız oldu.',
    'Waiting while a page looks up prices.':
        'Bir sayfa fiyatlara bakarken bekleniyor.',
    'Asking for them one after the other.':
        'Fiyatlar birer birer soruluyor.',
    'Waiting: the requests for the rest failed; they are asked again after {age}.':
        'Bekleniyor: kalanlar için istekler başarısız oldu; {age} sonra yeniden sorulacak.',
    'Resting: no price is old enough to ask for again.':
        'Beklemede: hiçbir fiyat yeniden sorulacak kadar eski değil.',
    'Last fetched: {name}, {when}.':
        'Son alınan: {name}, {when}.',
    'Mods':
        'Modlar',
    'Arcanes':
        "Arcane'ler",
    'Mod':
        'Mod',
    'Arcane':
        'Arcane',
    'Copies you can give away: of each mod, everything but one at its highest rank.':
        'Verebileceğin kopyalar: her moddan, en yüksek seviyedeki biri dışında hepsi.',
    'Arcanes you can give away: what goes beyond a full stack of the highest rank.':
        "Verebileceğin Arcane'ler: en yüksek seviye için gereken tam desteyi aşanlar.",
    'Mods you do not have and warframe.market trades.':
        "Sende olmayan ve warframe.market'te takas edilen modlar.",
    'Arcanes below a full stack of the highest rank, and how many unranked copies are still needed.':
        "En yüksek seviyenin tam destesine ulaşmamış Arcane'ler ve kaç seviyesiz kopya daha gerektiği.",
    'warframe.market’s list of mods and arcanes is not here yet. It comes by itself while the tracker is open, or press the button above.':
        "warframe.market'in mod ve Arcane listesi henüz burada değil. Program açıkken kendiliğinden gelir; ya da yukarıdaki düğmeye bas.",
    'No mod is missing.':
        'Eksik mod yok.',
    'Every arcane is at a full stack.':
        "Her Arcane'de tam deste var.",
    'Nothing is recorded yet. Enter what you hold on the {page} page under Collection, or read a file in with the command “wf upgrades import FILE”.':
        'Henüz hiçbir şey kayıtlı değil. Sende olanları Koleksiyon altındaki {page} sayfasında gir veya “wf upgrades import FILE” komutuyla bir dosyadan okut.',
    'Everything spare is under {price}p.':
        'Fazla olan her şey {price}p altında.',
    'No spare mod: of what warframe.market trades, you hold no copy you could give away.':
        "Fazla mod yok: warframe.market'te takas edilenlerden verebileceğin bir kopyan yok.",
    'No spare arcane: nothing goes beyond a full stack.':
        'Fazla Arcane yok: hiçbiri tam desteyi aşmıyor.',
    'No price for these rows yet. Prices come by themselves while the tracker is open, or press the button below.':
        'Bu satırlar için henüz fiyat yok. Program açıkken fiyatlar kendiliğinden gelir; ya da aşağıdaki düğmeye bas.',
    'No price for these rows yet. Press the button below to ask for them.':
        'Bu satırlar için henüz fiyat yok. Sormak için aşağıdaki düğmeye bas.',
    'Together: {platinum}p. Rows with too few offers are not counted.':
        'Toplam: {platinum}p. İlanı çok az olan satırlar sayılmaz.',
    'Which card is gone?':
        'Hangi kart gitti?',
    'Hide them':
        'Gizle',
    'Show them':
        'Göster',
    'Fetch the market’s item list':
        'Pazarın eşya listesini al',
    'Prices fetched in the last {age} are not asked again.':
        'Son {age} içinde alınan fiyatlar yeniden sorulmaz.',
    'Worth':
        'Değer',
    'Not counted in the total: too few offers for a market price.':
        'Toplama katılmadı: pazar fiyatı için ilan çok az.',
    'The message is written in English, because other players read it.':
        'Mesaj İngilizce yazılır, çünkü onu başka oyuncular okur.',
    'Save as a text file...':
        'Metin dosyası olarak kaydet...',
    'Save the message as a text file':
        'Mesajı metin dosyası olarak kaydet',
    'Markdown (*.md);;All files (*)':
        'Markdown (*.md);;Tüm dosyalar (*)',
    'Saved the message to {path}.':
        'Mesaj {path} konumuna kaydedildi.',
    'Double-click a row to correct what you hold of it.':
        'Sendeki miktarı düzeltmek için bir satıra çift tıkla.',
    'A ranked arcane counts as the unranked copies it holds.':
        'Seviyeli bir Arcane, içindeki seviyesiz kopyalar olarak sayılır.',
    ('special of a mod', 'Requiem'):
        'Requiem',
    ('special of a mod', 'Riven'):
        'Riven',
    ('special of a mod', 'Operator'):
        'Operatör',
    ('special of a mod', 'Conclave'):
        'Conclave',
    ('special of a mod', 'flawed'):
        'kusurlu',
    ('special of a mod', 'hidden'):
        'gizli',
    ('special of a mod', 'variant'):
        'varyant',
    '{owned} of {total} owned':
        '{total} taneden {owned} tanesi sende',
    '{owned} of {total} collected':
        '{total} taneden {owned} tanesi toplandı',
    'read {date}':
        'okundu: {date}',
    'Nothing is recorded yet. Double-click a row to enter what you hold, or read a file in with the command “wf upgrades import FILE”.':
        'Henüz hiçbir şey kayıtlı değil. Sende olanları girmek için bir satıra çift tıkla veya “wf upgrades import FILE” komutuyla bir dosyadan okut.',
    'Owned':
        'Sende',
    'Missing':
        'Eksik',
    'Search mods...':
        'Mod ara...',
    'Search arcanes...':
        'Arcane ara...',
    'Max':
        'Maks.',
    'Have':
        'Eldeki',
    'Copies':
        'Kopya',
    'To max rank':
        'Maks. seviyeye',
    'rank not known':
        'seviye bilinmiyor',
    '×{count} (charges)':
        '×{count} (kullanım)',
    'charges':
        'kullanım hakkı',
    'Rank {rank}':
        'Seviye {rank}',
    '{count} more':
        '{count} tane daha',
    'done':
        'tamam',
    'done, {count} spare':
        'tamam, {count} fazla',
    'checked {date}':
        'kontrol: {date}',
    '{count} mod(s) and arcane(s)':
        '{count} mod ve arcane',
    ('mod type', 'Warframe'):
        'Warframe',
    ('mod type', 'Primary'):
        'Birincil',
    ('mod type', 'Secondary'):
        'İkincil',
    ('mod type', 'Melee'):
        'Yakın Dövüş',
    ('mod type', 'Stance'):
        'Duruş',
    ('mod type', 'Aura'):
        'Aura',
    ('mod type', 'Sentinel'):
        'Sentinel',
    ('mod type', 'Kavat'):
        'Kavat',
    ('mod type', 'Kubrow'):
        'Kubrow',
    ('mod type', 'Helminth Charger'):
        'Helminth Charger',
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
        'Operatör',
    ('mod type', 'Conclave'):
        'Conclave',
    ('mod type', 'Flawed'):
        'Kusurlu',
    ('mod type', 'Hidden'):
        'Gizli',
    ('mod type', 'Variant'):
        'Varyant',
}

PLURALS: dict = {
    ("{n} day ago", "{n} days ago"): ("{n} gün önce",
         "{n} gün önce"),
    ("{n} relic still drops it", "{n} relics still drop it"):
        ("{n} relik hâlâ veriyor",
         "{n} relik hâlâ veriyor"),
    ("Open next — {n} relic(s) can drop something you need",
     "Open next — {n} relic(s) can drop something you need"):
        ("Sıradaki açılacak — {n} relik ihtiyacın olan bir şey verebilir",
         "Sıradaki açılacak — {n} relik ihtiyacın olan bir şey verebilir"),
    ("Open next — {shown} of {n} relic(s) can drop something you need",
     "Open next — {shown} of {n} relic(s) can drop something you need"):
        ("Sıradaki açılacak — {n} relikten {shown} tanesi ihtiyacın olan bir şey verebilir",
         "Sıradaki açılacak — {n} relikten {shown} tanesi ihtiyacın olan bir şey verebilir"),
    ("Open now — {n} fissure(s)", "Open now — {n} fissure(s)"):
        ("Şu an açık — {n} çatlak",
         "Şu an açık — {n} çatlak"),
    ("Ready to build — {n} complete set(s)", "Ready to build — {n} complete set(s)"):
        ("Üretime hazır — {n} tam set",
         "Üretime hazır — {n} tam set"),
    ("1 picture, {size} MB", "{n} pictures, {size} MB"):
        ("1 görsel, {size} MB",
         "{n} görsel, {size} MB"),
    ("{n} recording", "{n} recordings"):
        ("{n} kayıt",
         "{n} kayıt"),
    ("{n} screenshot", "{n} screenshots"):
        ("{n} ekran görüntüsü",
         "{n} ekran görüntüsü"),
    ("{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of.", "{n} piece(s) went into the foundry: this capture shows finished items the last one did not, and a build consumes its recipe. Uncheck any you had a spare of."):
        ("Atölyeye giren parça: {n} — bu yakalama, öncekinde olmayan bitmiş eşyalar gösteriyor ve üretim tarifini tüketir. Yedeğin olanların işaretini kaldır.",
         "Atölyeye giren parça: {n} — bu yakalama, öncekinde olmayan bitmiş eşyalar gösteriyor ve üretim tarifini tüketir. Yedeğin olanların işaretini kaldır."),
    ("{n} tiles", "{n} tiles"):
        ("{n} kutucuk",
         "{n} kutucuk"),
    ("{n} row(s) put back as they were.", "{n} row(s) put back as they were."):
        ("{n} satır eski haline getirildi.",
         "{n} satır eski haline getirildi."),
    ("\"{reading}\"  —  {n} tile(s)", "\"{reading}\"  —  {n} tile(s)"):
        ("“{reading}”  —  {n} kutucuk",
         "“{reading}”  —  {n} kutucuk"),
    ("{n} tiles claim to be this relic and they cannot all be right — the pictures say which", "{n} tiles claim to be this relic and they cannot all be right — the pictures say which"):
        ("{n} kutucuk bu relik olduğunu söylüyor ve hepsi doğru olamaz — hangisi olduğunu görüntüler gösterir",
         "{n} kutucuk bu relik olduğunu söylüyor ve hepsi doğru olamaz — hangisi olduğunu görüntüler gösterir"),
    ("{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake.", "{n} of these kinds are free because their set is already mastered, marked below. Nothing comes back from the kiosk, so they are worth a second look if you might still build one for its own sake."):
        ("Aşağıda işaretli {n} çeşit, seti zaten ustalaşıldığı için serbest. Büfeden hiçbir şey geri gelmez; sırf kendisi için hâlâ bir tane üretebileceksen bir daha bakmaya değer.",
         "Aşağıda işaretli {n} çeşit, seti zaten ustalaşıldığı için serbest. Büfeden hiçbir şey geri gelmez; sırf kendisi için hâlâ bir tane üretebileceksen bir daha bakmaya değer."),
    ("Mastered sets — {total} ducats from {n} set(s)", "Mastered sets — {total} ducats from {n} set(s)"):
        ("Ustalaşılmış setler — {total} Ducats ({n} set)",
         "Ustalaşılmış setler — {total} Ducats ({n} set)"),
    ("Week of {first} – {last}, published {published} · {n} week collected", "Week of {first} – {last}, published {published} · {n} weeks collected"):
        ("{first} – {last} haftası, yayımlanma {published} · toplanan hafta: {n}",
         "{first} – {last} haftası, yayımlanma {published} · toplanan hafta: {n}"),
    ("{n} more set(s) miss more than {limit} parts; 0 lists them all.", "{n} more set(s) miss more than {limit} parts; 0 lists them all."):
        ("{n} setin daha {limit} parçadan fazlası eksik; 0 hepsini listeler.",
         "{n} setin daha {limit} parçadan fazlası eksik; 0 hepsini listeler."),
    ("Saved {n} row(s) to {path}.", "Saved {n} row(s) to {path}."):
        ("{n} satır şuraya kaydedildi: {path}.",
         "{n} satır şuraya kaydedildi: {path}."),
    ("{n} price(s) here are older than {age}.", "{n} price(s) here are older than {age}."):
        ("Buradaki {n} fiyat {age} süresinden eski.",
         "Buradaki {n} fiyat {age} süresinden eski."),
    ("{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again.", "{n} price(s) here were stored by an older version of the tracker; a lookup asks for them again."):
        ("Buradaki {n} fiyat programın eski bir sürümüyle kaydedildi; sorgu bunları yeniden sorar.",
         "Buradaki {n} fiyat programın eski bir sürümüyle kaydedildi; sorgu bunları yeniden sorar."),
    ("First fetches warframe.market's item list once: {n} part(s) are not in the stored one.", "First fetches warframe.market's item list once: {n} part(s) are not in the stored one."):
        ("Önce warframe.market'in eşya listesi bir kez alınır: kayıtlı listede olmayan parça: {n}.",
         "Önce warframe.market'in eşya listesi bir kez alınır: kayıtlı listede olmayan parça: {n}."),
    ("{count} of {n} parts have no price yet; Look up platinum prices asks for them.", "{count} of {n} parts have no price yet; Look up platinum prices asks for them."):
        ("{n} parçadan {count} tanesinin henüz fiyatı yok; “Platinum fiyatlarına bak” bunları sorar.",
         "{n} parçadan {count} tanesinin henüz fiyatı yok; “Platinum fiyatlarına bak” bunları sorar."),
    ("{count} of {n} parts are not traded on warframe.market.", "{count} of {n} parts are not traded on warframe.market."):
        ("{n} parçadan {count} tanesi warframe.market'te takas edilmiyor.",
         "{n} parçadan {count} tanesi warframe.market'te takas edilmiyor."),
    ("{count} of {n} parts had no seller on warframe.market at the last lookup.", "{count} of {n} parts had no seller on warframe.market at the last lookup."):
        ("{n} parçadan {count} tanesi için son sorguda warframe.market'te satıcı yoktu.",
         "{n} parçadan {count} tanesi için son sorguda warframe.market'te satıcı yoktu."),
    ("{count} hour", "{count} hours"):
        ("{count} saat",
         "{count} saat"),
    ("dative", "{count} hour", "{count} hours"):
        ("{count} saat",
         "{count} saat"),
    # -- words for a first-time user, window sizes -----------------------------
    ('{n} row(s) left alone: changed since this import.', '{n} row(s) left alone: changed since this import.'):
        ('{n} satıra dokunulmadı: bu içe aktarmadan sonra değişmiş.',
         '{n} satıra dokunulmadı: bu içe aktarmadan sonra değişmiş.'),
    ('{n} row(s) already stood as before this import.', '{n} row(s) already stood as before this import.'):
        ('{n} satır zaten bu içe aktarmadan önceki durumdaydı.',
         '{n} satır zaten bu içe aktarmadan önceki durumdaydı.'),
    ('{n} mastery mark(s) kept: another import recorded them too.', '{n} mastery mark(s) kept: another import recorded them too.'):
        ('{n} ustalık işareti korundu: başka bir içe aktarma da kaydetmiş.',
         '{n} ustalık işareti korundu: başka bir içe aktarma da kaydetmiş.'),
    ('inventory import {n} day old', 'inventory import {n} days old'):
        ('envanter {n} gün önce içe aktarıldı',
         'envanter {n} gün önce içe aktarıldı'),
    ('mastery import {n} day old', 'mastery import {n} days old'):
        ('ustalık {n} gün önce içe aktarıldı',
         'ustalık {n} gün önce içe aktarıldı'),
    ('vault status {n} day old', 'vault status {n} days old'):
        ('kasa durumu {n} günlük',
         'kasa durumu {n} günlük'),
    ('{n} copy stays for its recipe.', '{n} copies stay for its recipe.'):
        ('Tarifi için {n} kopya kalır.',
         'Tarifi için {n} kopya kalır.'),
    ('Mark {n} spare {name} as gone?', 'Mark all {n} spare {name} as gone?'):
        ('Fazla {n} {name} gitti olarak işaretlensin mi?',
         'Fazla {n} {name} kopyasının tümü gitti olarak işaretlensin mi?'),
    ('{n} reading was never opened and will be skipped rather than guessed at.', '{n} readings were never opened and will be skipped rather than guessed at.'):
        ('{n} okuma hiç açılmadı; tahmin edilmeyip atlanacak.',
         '{n} okuma hiç açılmadı; tahmin edilmeyip atlanacak.'),
    ('It is your only spare copy. What its set still needs stays on the shelf.', '1 of your {n} spare copies goes. What its set still needs stays on the shelf.'):
        ('Bu, tek fazla kopyan. Setinin hâlâ ihtiyaç duyduğu rafta kalır.',
         '{n} fazla kopyandan 1 tanesi gider. Setinin hâlâ ihtiyaç duyduğu rafta kalır.'),
    ('{n} row(s) will be put back as they were.', '{n} row(s) will be put back as they were.'):
        ('{n} satır eski haline getirilecek.',
         '{n} satır eski haline getirilecek.'),
    ('{n} row(s) will be left alone: changed since this import.', '{n} row(s) will be left alone: changed since this import.'):
        ('{n} satıra dokunulmayacak: bu içe aktarmadan sonra değişti.',
         '{n} satıra dokunulmayacak: bu içe aktarmadan sonra değişti.'),
    ('{n} row(s) already stand as before this import.', '{n} row(s) already stand as before this import.'):
        ('{n} satır zaten bu içe aktarmadan önceki gibi.',
         '{n} satır zaten bu içe aktarmadan önceki gibi.'),
    ('{n} mastery mark(s) will be kept: another import recorded them too.', '{n} mastery mark(s) will be kept: another import recorded them too.'):
        ('{n} ustalık işareti korunacak: başka bir içe aktarma da kaydetmiş.',
         '{n} ustalık işareti korunacak: başka bir içe aktarma da kaydetmiş.'),
    ('{n} copy', '{n} copies'):
        ('{n} kopya',
         '{n} kopya'),
    ('{price}p (only {n} offer)', '{price}p (only {n} offers)'):
        ('{price}p (yalnızca {n} ilan)',
         '{price}p (yalnızca {n} ilan)'),
    ('only {n} offer', 'only {n} offers'):
        ('yalnızca {n} ilan',
         'yalnızca {n} ilan'),
    ('Old prices: {n} row here was checked more than {age} ago, the oldest on {date}. Do not take it for today’s price.', 'Old prices: {n} rows here were checked more than {age} ago, the oldest on {date}. Do not take them for today’s prices.'):
        ('Eski fiyatlar: buradaki {n} satır {age} süresinden daha uzun zaman önce kontrol edildi, en eskisi {date} tarihinde. Onu bugünün fiyatı sayma.',
         'Eski fiyatlar: buradaki {n} satır {age} süresinden daha uzun zaman önce kontrol edildi, en eskisi {date} tarihinde. Onları bugünün fiyatı sayma.'),
    ('{n} row here shows a price that came with the program, checked {dates}.', '{n} rows here show a price that came with the program, checked {dates}.'):
        ('Buradaki {n} satır programla birlikte gelen bir fiyat gösteriyor, kontrol: {dates}.',
         'Buradaki {n} satır programla birlikte gelen bir fiyat gösteriyor, kontrol: {dates}.'),
    ('{n} copy under {price}p is listed as well.', '{n} copies under {price}p are listed as well.'):
        ('{price}p altındaki {n} kopya da listede.',
         '{price}p altındaki {n} kopya da listede.'),
    ('{n} more copy under {price}p', '{n} more copies under {price}p'):
        ('{price}p altında {n} kopya daha',
         '{price}p altında {n} kopya daha'),
    ('{n} full stack {price}p', '{n} full stacks {price}p each'):
        ('{n} tam deste {price}p',
         '{n} tam deste, tanesi {price}p'),
}
