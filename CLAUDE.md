# git_vysvetleni - zadani

## Ukol
Vysvetlit git totalne do podrobnosti, pochopitelne i pro male dite. Vystup: prezentace.

## Styl (pozadavek uzivatele)
- U kazdeho kroku musi byt jasne, co kde JE a co tam NENI.
  Vyklad: pro kazde misto (pracovni slozka, index, lokalni repo, vzdalene repo, stash)
  ukazat obsah pred a po prikazu, vcetne toho, co chybi (nesledovane, ignorovane, neodeslane).
- Nejdriv obrazek a prirovnani, potom skutecny prikaz a jeho vystup.
- Zadny pojem nepouzit driv, nez je vysvetleny.
- Texty s diakritikou, tmavy rezim.

## Doplnene pozadavky (2026-11-27)
- Forma jako ../c-make_vysvětlení/prezentace vcetne zvuku. Vzor jen cist.
- Proc nenosit soubory na flashce na stroj, kde jsou vsechny soubory, proc neporusit linii.
- Co se stane se slozkou pri prepnuti na stary commit; dukaz, ze binarky TwinCAT 2 jsou presne jako tehdy.
- Fyzicky ukazat, co je v .git (bajty na disku), a zda jsou tam cele soubory.

## Pravidla
- Vystupy prikazu se do snimku vkladaji znackou `<!--vystup SEKCE | zacatek | pocet-->` z priklad/vystupy.txt,
  neprepisovat rucne. Cisla commitu jsou ve snimcich a komentari i natvrdo: dilna ma pevne casy,
  kazde nove volani d.git pred commity je zmeni (fyzicky.py proto cas vraci).
- Po zmene snimku zkontrolovat, ze nic nepreteka pres titulky (index.html#id-snimku).

## Dily (2026-12-03)
- Dil 2 a 3 maji vlastni dilnu (vytvor_priklad.py: spust_dil2/3) a vystupy2/3.txt, aby se nezmenily SHA dilu 1.
  Po zmene skriptu overit, ze vystupy.txt dilu 1 zustal stejny.
- Audio je spolecne pro vsechny dily: id snimku se nesmi opakovat (sestav.py to kontroluje).
- Dily 4-6 sdili dilnu a vystupy4.txt (priklad/dil4.py).
- Pozadavek: vtipne (slusne hlasky k zapamatovani, trida .hlaska), animace, hex ukazky binarek, s obrazky z lokalni AI (obrazky/, ai.py obraz, styl cartoon na tmavem pozadi).

## Overena fakta
- Na tomto PC je core.autocrlf=true (system i global). Pokus: textovy soubor se smisenymi konci radku
  se po restore zmenil (32 -> 33 B); s `* -text` v .gitattributes ne.
- Beckhoff "Managing Projects" (infosys.beckhoff.com/content/1033/tcplccontrol/925286667.html):
  .ri se uklada pri kazdem nahrani a je potreba pro online change; .ci = compile information.

- Windows PowerShell 5.1: `git cat-file blob X > soubor` binarku poskodi (60000 -> 120980 B), cmd ne.
- Ze samotne slozky .git/objects obnovi posledni commit `git init` + zkopirovani objects + `git fsck --lost-found`
  (mezi dangling commity je i stary stash). `priklad/vytahni.py` cte jen nezabalene objekty.

## Neovereno
- LFS zamky (git lfs lock) na nasi Gitea: nezkouseno; cvicny file:// server zamky neumi (vystup v dilu 5).
- Data v hex ukazce (adresa 3A10, float 500.0) jsou vymyslena, ne skutecny .pro.
- Cvicne soubory .pro/.ri/.ci/.lib jsou nahodna data, ne skutecny projekt TwinCAT 2.
- Boot projekt a retain data na stroji: nazvy a cesty neoverene, v prezentaci jen obecne.
- Zakaz force push v Gitea (chranene vetve): na nasem serveru nezkontrolovano.

## Zvukove efekty (2026-12-03)
- `prezentace/efekty.py` syntetizuje efekty (numpy + ffmpeg) do `audio/efekty/` (sestav.py je nemaze, maze jen audio/*.mp3).
- prezentace.js hraje efekt podle tridy animace noveho prvku (vyskoc=boing, bouchni=bum, ...), `data-zvuk="jmeno"` prepise; uvodni snimek = tada.

## Pozor
- Instalator Git for Windows NIKDY nespoustet skriptem: 2026-12-04 se tak omylem nainstaloval Git 2.56.1.
- Vypis slozky ve snimcich = cviceni/vypis.sh (misto dir).

## Cil: kurz (zadani 2026-12-04, zavazne)
- Pohadka zanechava emoci; kurz ma obsahnout vse bezne i malokde vykladane prikazy a prepinace.
- Jmena, slozky, soubory, obsah a zpravy commitu v prikladech sedi s pohadkou. Zadna nesrovnalost neni pripustna.
- Vse, co je ve snimcich, si ucastnik vyzkousi a jede to. Vse se ukazuje v Git Bash (ne cmd, ne PowerShell).
- switch/restore vzdy vysvetlit i s checkout (starsi systemy).
- Na zacatku "dil 0": instalace Gitu, spusteni Git Bash, GitHub (ucet, SSH). Dil 0 = prezentace/kapitola0.html.
- Vse ma navazovat (nit) a jit exportovat po dilech na YouTube (bez monetizace, autorstvi AI nevadi).
- `python priklad/otisky.py` = otisky ve snimcich/komentari, ktere v dilne nejsou; po zmene dilny `prepis SLOZKA_se_starymi_vystupy`. Hlaskovane otisky v komentari prepsat rucne.
- `cviceni/priprav.sh 1|2|3` da ucastnikovi soubory linky bajt po bajtu jako v pohadce (zdroj cviceni/soubory, generuje `python priklad/soubory_kurzu.py`, overeni `... test`). Zapojen do kurz.py (kap. 1, ucastnik ma kurz v ~/kurz); rychlost se meni `sed -b -i`, bez -b by sed zahodil CRLF. Rentgeny (rentgen.py) berou tytez soubory z cviceni/soubory; po zmene kurz.py sladit i lekce_*.py (hodnoty, zpravy, jmena souboru).
- `python doplnky/test_snimky.py` = nesrovnalosti snimky x cviceni (switch/restore bez checkout, necvicene prikazy a soubory), vypis doplnky/nesrovnalosti.md. Cil: navratovy kod 0. Zvuk a video generovat az potom.
- Varianty s checkout pro cviceni jsou v doplnky/kurz_checkout.py (kazda kapitola se switch/restore musi mit i checkout).
- Zvuk: edge-tts (puvodni hlas). Lokalni Piper (Kasandra) uzivatel 2026-12-04 odmitl jako hrozny, nezkouset znovu.

## Screeny dilu 0 (2026-12-05)
- prezentace/obrazky/instalator/*.png: foceno v kopii VM `Documents\Virtual Machines\git_kurz` pres VNC (zapnout jen na dobu foceni, ESET to hlasi), anonymizovano na pepa.
- Klavesnice ve VM je ceska QWERTZ; psani pres VNC vyzaduje prevod znaku.
- Na testovacim GitHub uctu zustal SSH klic "pepa PC" a privatni repo zkouska.
- Spusteni VM: `python doplnky/vm.py zapnout` (pak se uzivatel prihlasi PINem v okne VMware), ovladani `python doplnky/vm.py k:enter w:2`, na konci `python doplnky/vm.py vypnout` (vypne natvrdo, nejdriv radeji vypnout Windows ve VM). Rozliseni ve VM 1280x800, sit NAT. Zapinat/vypinat VNC jen pri vypnute VM.

## Stav (2026-12-05)
- Dil 0 predelany se screeny, zvuk ke vsem vetam; ceka na prehrani uzivatelem.
- Zbyva: video neexportovano; test_snimky.py vraci 1 (viz doplnky/nesrovnalosti.md); ne vsechny nove snimky dilu 0 prohlednuty;
  registrace na GitHub jen textem; vm.py nevyzkousen proti VM.
