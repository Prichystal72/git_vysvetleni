"""Lekce B: zaklady (kap. 1), tresne a stitky (6), prestehovana svatba - rebase (11)."""
from rentgen import obsah_linky as linka


# ---------------------------------------------------------------- kapitola 1: zaklady
def kap1(k):
    k.prepinace('r1-addp', 'Přidávat po kouskách: git add -p', [
        ('hunk', 'jeden souvislý kus změny v souboru'),
        ('git add -p', 'u každého hunku se zeptá'),
        ('y / n', 'tenhle kus do stage / vynechat'),
        ('s / q', 'rozdělit na menší / skončit'),
    ], [
        'Jeden soubor, dvě různé opravy. Přidat po kouskách umí add s přepínačem p.',
        'U každého kusu odpovíš ypsilon pro ano nebo en pro ne.'])
    k.prepinace("r1-instalace", "Co nainstalovat, než začneme", [
        ("git-scm.com/download/win", "stáhni Git for Windows a spusť instalátor"),
        ("výchozí volby instalátoru", "stačí potvrzovat, nic se nemusí měnit"),
        ("nabídka Start → Git Bash", "okno, do kterého se píšou všechny příkazy kurzu"),
        ("git --version", "ověření: vypíše číslo verze (aspoň 2.28)"),
        ("~ (vlnka)", "tvoje domovská složka, třeba C:/Users/jmeno"),
        ("Shift+Insert", "vložení textu do Git Bash")],
        ["Nejdřív nainstaluj Git for Windows z webu git scm. V instalátoru stačí potvrzovat výchozí volby.",
         "Pak otevři Git Bash a ověř verzi. Vlnka znamená tvoji domovskou složku."])
    (k.d.koren / "pc").mkdir()
    k.rentgen("r1-init", "Rentgen: git init", [["init", "-b", "main"]], [
        "Teď se podíváme Gitíkovi pod ruce. Začínáme prázdnou složkou a příkazem init.",
        "Vznikla složka dot git. HEAD ukazuje na větev main, ta ale ještě nemá žádný commit.",
        "Na stole se nic neobjevilo ani nezmizelo."])
    k.zapis("pc/linka.tsm", linka())
    k.rentgen("r1-add", "Rentgen: git add", [["add", "linka.tsm"]], [
        "Add dá soubor do krabice.",
        "V krabici je záznam se jménem a číslem obsahu a v dot git přibyl jeden objekt. Obsah je uložený už teď.",
        "Commit zatím žádný."])
    k.rentgen("r1-commit", "Rentgen: git commit", [["commit", "-m", "Prvni verze linky"]], [
        "Commit udělá z krabice fotku.", "Vznikla větev main s prvním commitem a přibyly dva objekty: seznam a commit.",
        "Soubor na stole se nezměnil."], soubor="linka.tsm", vety2=[
        "Tohle je řetěz, který platí vždycky: větev, commit, seznam, obsah.",
        "Obsah souboru je uložený celý.", "A v grafu je první fotka."])
    k.zapis("pc/linka.tsm", linka(dopravnik=350))
    k.rentgen("r1-diff", "Rentgen: git diff", [["diff"]], [
        "Diff ukáže rozdíl mezi stolem a krabicí.", "Nezměnilo se nic. Diff jen čte.",
        "Co už je v krabici, ukáže diff s přepínačem staged."], limit=9)
    k.g("pc", "commit", "-qam", "Dopravnik 350")
    k.zapis("pc/poznamky.txt", "1. zapni hlavni vypinac\n")
    k.g("pc", "add", "poznamky.txt")
    k.rentgen("r1-amend", "Rentgen: git commit --amend", [["commit", "--amend", "-m", "Dopravnik 350 a navod"]], [
        "Zapomněli jsme přibalit návod. Amend poslední fotku vyfotí znovu.",
        "Větev main teď ukazuje na jiný commit. Starý se nesmazal, jen ho nahradil nový.",
        "Amend dělej jen u commitu, který jsi ještě neodeslal."], soubor="poznamky.txt", vety2=[
        "Nový commit má jiné číslo.", "Návod je v něm.", "V grafu je jen nová verze."])
    k.karta("r1-karta", "Karta: init, add, commit", "technicky", [
        "Karta základních příkazů.", "A varianty, které se hodí každý den."],
        co="<code>init</code> založí repo, <code>add</code> uloží obsah a zapíše do krabice, <code>commit</code> z krabice udělá fotku.",
        cte="Soubory na stole, krabici, nastavení jména.",
        zapisuje="Objekty, <code>.git/index</code>, větev a reflog.",
        soubory="Žádný z nich soubory na stole nemění.",
        odmitne="commit s prázdnou krabicí nebo bez jména a e-mailu.",
        zpet="<code>git restore --staged</code>, <code>git reset --soft HEAD~1</code>.",
        varianty=[("git add -A / git add -u", "všechno / jen už sledované"), ("git add -p", "vybírat po kouskách"),
                  ("git commit -am \"zpráva\"", "add sledovaných + commit"),
                  ("git commit --amend --no-edit", "doplnit poslední commit"),
                  ("git diff --staged", "co půjde do commitu"), ("git diff HEAD~1", "rozdíl proti starší verzi"),
                  ("git config --global user.name", "jméno pro všechna repa"),
                  ("git config --list --show-origin", "odkud které nastavení je")])


# ---------------------------------------------------------------- kapitola 6: tresne a stitky
def kap6(k):
    k.prepinace('r6-bisectrun', 'Detektiv bez tebe: git bisect run', [
        ('git bisect start vadny dobry', 'vymezí, kde hledat'),
        ('git bisect run příkaz', 'git sám zkouší commity'),
        ('návratový kód 0', 'commit je dobrý'),
        ('jiný kód', 'commit je vadný'),
    ], [
        'Když umíš vadu poznat příkazem, nemusíš odpovídat ručně.',
        'Git spustí tvůj test na každém zkoušeném commitu.'])
    k.zaklad()
    k.g("pc", "switch", "-q", "-c", "pokus")
    k.commit("pc", "Oprava: navod", poznamky__txt="1. zapni hlavni vypinac\n2. zkontroluj tlak\n")
    k.commit("pc", "Pokus: dopravnik 600", linka__tsm=linka(dopravnik=600))
    k.g("pc", "switch", "-q", "main")
    k.rentgen("r6-cherry", "Rentgen: git cherry-pick", [["cherry-pick", "pokus~1"]], [
        "Utrhneme jen jednu třešeň: opravu návodu, bez pokusu s dopravníkem.",
        "Na main vznikl nový commit s vlastním číslem a na stole se změnil návod.", "Větev pokus zůstala beze změny."],
        soubor="poznamky.txt", vety2=["Main ukazuje na kopii.", "Změna návodu je přenesená.",
                                   "V grafu jsou dvě fotky se stejnou zprávou a různými čísly."])
    k.rentgen("r6-tag", "Rentgen: git tag", [["tag", "-a", "v1.0", "-m", "Nahrano do stroje"]], [
        "Zlatá hvězda technicky. Anotovaný štítek má autora, datum a zprávu.",
        "Přibyl štítek a jeden objekt. Větev ani soubory se nezměnily.", "Na hradě štítek zatím není."])
    k.rentgen("r6-push-tag", "Rentgen: odeslat štítek", [["push", "origin", "main", "v1.0"]], [
        "Štítky se samy neposílají, musí se vyjmenovat.", "Na hradě se posunul main a přibyl štítek.",
        "U sebe se posunula jen přihrádka."])
    k.rentgen("r6-squash", "Rentgen: merge --squash", [["merge", "--squash", "-X", "theirs", "pokus"], ["commit", "-m", "Pokus hotovy"]], [
        "Drtič technicky. Squash vezme výsledek celé větve a dá ho do krabice. Commit udělá až další příkaz.",
        "Na main je jeden nový commit s jedním rodičem.", "Git proto neví, že je větev pokus spojená."],
        soubor="linka.tsm", vety2=["Main ukazuje na nový commit.", "Na stole je výsledek pokusu.",
                                   "V grafu žádná svatba není."])
    k.karta("r6-karta", "Karta: cherry-pick, tag, squash", "technicky", [
        "Karta pro třešně, hvězdy a drtič.", "A jejich varianty."],
        co="<code>cherry-pick</code> zkopíruje změnu commitu, <code>tag</code> pojmenuje commit, <code>--squash</code> sloučí změny do jedné.",
        cte="Zadaný commit a jeho rodiče.", zapisuje="Nový commit, <code>refs/tags</code>, krabici.",
        soubory="cherry-pick a squash přepíší dotčené soubory, tag nic.",
        odmitne="Rozdělaná práce v cestě; štítek už existuje.",
        zpet="<code>git reset --keep ORIG_HEAD</code> nebo <code>git revert</code>; <code>git tag -d</code>.",
        varianty=[("git cherry-pick -x SHA", "zapsat do zprávy, odkud je kopie"), ("git cherry-pick A^..B", "rozsah commitů"),
                  ("git cherry-pick --abort", "utéct z konfliktu"), ("git tag -l \"v1.*\"", "vypsat štítky"),
                  ("git tag -d v1.0", "smazat u sebe"), ("git push origin --delete v1.0", "smazat na serveru"),
                  ("git describe --tags", "nejbližší štítek a vzdálenost"), ("git bisect start / good / bad", "půlením najít vadný commit")])


# ---------------------------------------------------------------- kapitola 11: rebase
def kap11(k):
    k.prepinace('r11-rangediff', 'Porovnat před a po: git range-diff', [
        ('git range-diff A..B C..D', 'porovná dvě série commitů'),
        ('=', 'commit se po přenesení nezměnil'),
        ('!', 'commit se změnil, rozdíl je pod ním'),
        ('< nebo >', 'commit je jen v jedné sérii'),
    ], [
        'Po rebase můžeš zkontrolovat, že se přenesly stejné změny.',
        'Range diff porovná starou a novou sérii commitů.'])
    k.zaklad(server=False)
    k.snimek("r11-uvod", "O přestěhované svatbě", "git rebase", [
        '<div class="mala">KAPITOLA JEDENÁCTÁ</div><h1>Přestěhovaná <span class="grad">svatba</span></h1>',
        '<div class="prirovnani">Gitík fotky <b>nepřesouvá</b>. Vyfotí je znovu na novém místě a staré nechá ležet.</div>'],
        ["Kapitola jedenáctá. O přestěhované svatbě.", "Rebase je kopírování commitů na nový základ."],
        trida="uvod pohadka")
    k.g("pc", "switch", "-q", "-c", "navod")
    k.commit("pc", "Navod: tlak", poznamky__txt="1. zapni hlavni vypinac\n2. zkontroluj tlak\n")
    k.commit("pc", "Navod: kryt", kryt__txt="zavri kryt\n")
    k.g("pc", "switch", "-q", "main")
    k.commit("pc", "Pas 170", linka__tsm=linka(pas=170))
    k.g("pc", "switch", "-q", "navod")
    k.rentgen("r11-rebase", "Rentgen: git rebase", [["rebase", "main"]], [
        "Stojíme na větvi navod a přeneseme ji na konec main.",
        "Větev navod ukazuje na nové commity. Na stůl přibyla změna z main. ORIG HEAD si pamatuje starou špičku.",
        "Main se nepohnul."], soubor="linka.tsm", vety2=[
        "Navod ukazuje na kopii, ne na původní commit.", "Linka má teď pás z main.",
        "Graf je rovný, bez svatebního uzlu."])
    k.d.env["GIT_SEQUENCE_EDITOR"] = "sed -i -e '2,$s/^pick/fixup/'"
    k.rentgen("r11-interaktivni", "Rentgen: git rebase -i", [["rebase", "-i", "main"]], [
        "Interaktivní rebase otevře seznam commitů. Tady jsme druhému řádku přepsali pick na fixup.",
        "Ze dvou commitů je jeden. Soubory na stole zůstaly stejné.", "Opět vznikl nový commit s novým číslem."],
        soubor="poznamky.txt", vety2=["Větev ukazuje na sloučený commit.", "Obsah je stejný jako před úpravou.",
                                   "V grafu je jeden commit místo dvou."])
    del k.d.env["GIT_SEQUENCE_EDITOR"]
    k.prepinace("r11-todo", "Seznam v rebase -i: co jde na řádek napsat", [
        ("pick", "commit nechat"), ("reword", "změnit zprávu"), ("edit", "zastavit a upravit obsah"),
        ("squash", "sloučit s předchozím, zprávy spojit"), ("fixup", "sloučit a zprávu zahodit"),
        ("drop", "commit vyhodit"), ("exec příkaz", "po kroku něco spustit, třeba test"),
        ("přehodit řádky", "změnit pořadí commitů")],
        ["Na řádku může být pick, reword, edit nebo squash.", "Dál fixup, drop, exec. A řádky jdou přehazovat."])
    k.g("pc", "switch", "-q", "-c", "filtr", "main")
    k.commit("pc", "Filtr: zaklad", filtr__txt="filtr\n")
    k.g("pc", "switch", "-q", "-c", "filtr-jemny")
    k.commit("pc", "Filtr: jemny", jemny__txt="jemny\n")
    k.rentgen("r11-onto", "Rentgen: rebase --onto", [["rebase", "--onto", "main", "filtr", "filtr-jemny"]], [
        "Onto vezme jen commity za větví filtr a posadí je na main.",
        "Soubor filtr ze stolu zmizel, protože commit s ním se nepřenesl.", "Větev filtr zůstala."],
        soubor="jemny.txt", vety2=["Větev ukazuje na kopii postavenou na main.", "Jemný filtr zůstal.",
                                   "V grafu větev vyrůstá přímo z main."])
    k.karta("r11-karta", "Karta: rebase", "technicky", [
        "Karta pro rebase. Základní pravidlo: nepřepisuj, co už mají ostatní.",
        "A varianty včetně rerere, které si pamatuje vyřešené konflikty."],
        co="Zkopíruje commity větve na nový základ a větev přesune na kopie.",
        cte="Commity od společného předka po špičku.", zapisuje="Nové commity, větev, <code>ORIG_HEAD</code>, reflog.",
        soubory="Přepíše je na stav nového základu plus přenesené změny.",
        odmitne="Rozdělaná práce (pomůže <code>--autostash</code>); při konfliktu se zastaví.",
        zpet="<code>git rebase --abort</code>, po dokončení <code>git reset --keep ORIG_HEAD</code>.",
        varianty=[("git rebase --continue / --skip", "po konfliktu dál / commit vynechat"),
                  ("git rebase -i HEAD~3", "upravit poslední tři"), ("git rebase --autosquash -i", "zařadit fixup! commity"),
                  ("git rebase --rebase-merges", "zachovat svatby"), ("git rebase --update-refs", "posunout i mezivětve"),
                  ("git commit --fixup SHA", "připravit opravu staršího"),
                  ("git config rerere.enabled true", "pamatovat řešení konfliktů"),
                  ("git range-diff main A B", "porovnat sérii před a po")])


LEKCE = {1: kap1, 6: kap6, 11: kap11}
