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

## Overena fakta
- Na tomto PC je core.autocrlf=true (system i global). Pokus: textovy soubor se smisenymi konci radku
  se po restore zmenil (32 -> 33 B); s `* -text` v .gitattributes ne.
- Beckhoff "Managing Projects" (infosys.beckhoff.com/content/1033/tcplccontrol/925286667.html):
  .ri se uklada pri kazdem nahrani a je potreba pro online change; .ci = compile information.

## Neovereno
- Cvicne soubory .pro/.ri/.ci/.lib jsou nahodna data, ne skutecny projekt TwinCAT 2.
- Boot projekt a retain data na stroji: nazvy a cesty neoverene, v prezentaci jen obecne.
- Zakaz force push v Gitea (chranene vetve): na nasem serveru nezkontrolovano.
