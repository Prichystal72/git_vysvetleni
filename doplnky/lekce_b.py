"""Lekce B: zaklady (kap. 1), tresne a stitky (6), prestehovana svatba - rebase (11)."""
from rentgen import obsah_linky as linka


# ---------------------------------------------------------------- kapitola 1: zaklady
def kap1(k):
    (k.d.koren / "pc").mkdir()
    k.rentgen("r1-init", "Rentgen: git init", [["init", "-b", "main"]], [
        "Teď se podíváme Gitíkovi pod ruce. Začínáme prázdnou složkou a příkazem init.",
        "Vznikla složka dot git. HEAD ukazuje na větev main, ta ale ještě nemá žádný commit.",
        "Na stole se nic neobjevilo ani nezmizelo."])
    k.zapis("pc/linka.txt", linka())
    k.rentgen("r1-add", "Rentgen: git add", [["add", "linka.txt"]], [
        "Add dá soubor do krabice.",
        "V krabici je záznam se jménem a číslem obsahu a v dot git přibyl jeden objekt. Obsah je uložený už teď.",
        "Commit zatím žádný."])
    k.rentgen("r1-commit", "Rentgen: git commit", [["commit", "-m", "Prvni verze linky"]], [
        "Commit udělá z krabice fotku.", "Vznikla větev main s prvním commitem a přibyly dva objekty: seznam a commit.",
        "Soubor na stole se nezměnil."], soubor="linka.txt", vety2=[
        "Tohle je řetěz, který platí vždycky: větev, commit, seznam, obsah.",
        "Obsah souboru je uložený celý.", "A v grafu je první fotka."])
    k.zapis("pc/linka.txt", linka(dopravnik=350))
    k.rentgen("r1-diff", "Rentgen: git diff", [["diff"]], [
        "Diff ukáže rozdíl mezi stolem a krabicí.", "Nezměnilo se nic. Diff jen čte.",
        "Co už je v krabici, ukáže diff s přepínačem staged."], limit=9)
    k.g("pc", "commit", "-qam", "Dopravnik 350")
    k.zapis("pc/navod.txt", "1. zapni hlavni vypinac\n")
    k.g("pc", "add", "navod.txt")
    k.rentgen("r1-amend", "Rentgen: git commit --amend", [["commit", "--amend", "-m", "Dopravnik 350 a navod"]], [
        "Zapomněli jsme přibalit návod. Amend poslední fotku vyfotí znovu.",
        "Větev main teď ukazuje na jiný commit. Starý se nesmazal, jen ho nahradil nový.",
        "Amend dělej jen u commitu, který jsi ještě neodeslal."], soubor="navod.txt", vety2=[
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
    k.ted_ty("První fotky", ["V prázdném repu vytvoř soubor a vyfoť ho.", "Změň ho a podívej se na rozdíl.",
                             "Vyfoť změnu a pak oprav zprávu posledního commitu."],
             ["call :repo pc"],
             [("cd pc", "vejdi do repa"), ("echo ahoj> pozdrav.txt", "nový soubor"), ("git add pozdrav.txt", "do krabice"),
              ('git commit -m "Pozdrav"', "cvak"), ("echo nazdar> pozdrav.txt", "změna"), ("git diff", "-ahoj +nazdar"),
              ('git commit -am "Zmena"', "druhá fotka"), ('git commit --amend -m "Jiny pozdrav"', "opravená zpráva")],
             "<code>git log --oneline</code> ukazuje dva commity, horní se jmenuje Jiny pozdrav.")


# ---------------------------------------------------------------- kapitola 6: tresne a stitky
def kap6(k):
    k.zaklad()
    k.g("pc", "switch", "-q", "-c", "pokus")
    k.commit("pc", "Oprava: navod", navod__txt="1. zapni hlavni vypinac\n2. zkontroluj tlak\n")
    k.commit("pc", "Pokus: dopravnik 600", linka__txt=linka(dopravnik=600))
    k.g("pc", "switch", "-q", "main")
    k.rentgen("r6-cherry", "Rentgen: git cherry-pick", [["cherry-pick", "pokus~1"]], [
        "Utrhneme jen jednu třešeň: opravu návodu, bez pokusu s dopravníkem.",
        "Na main vznikl nový commit s vlastním číslem a na stole se změnil návod.", "Větev pokus zůstala beze změny."],
        soubor="navod.txt", vety2=["Main ukazuje na kopii.", "Změna návodu je přenesená.",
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
        soubor="linka.txt", vety2=["Main ukazuje na nový commit.", "Na stole je výsledek pokusu.",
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
    k.ted_ty("Najdi vadný commit", [
        "Repo má šest commitů. V jednom se do <code>linka.txt</code> dostalo <code>CHYBA</code>.",
        "Najdi ho pomocí <code>git bisect</code>.", "Bisect ukonči."],
        ["call :repo pc", ">pc\\linka.txt echo verze 1", "git -C pc add -A", 'git -C pc commit -qm "Verze 1"',
         ">>pc\\linka.txt echo verze 2", 'git -C pc commit -qam "Verze 2"', ">>pc\\linka.txt echo verze 3",
         'git -C pc commit -qam "Verze 3"', ">>pc\\linka.txt echo CHYBA", 'git -C pc commit -qam "Verze 4"',
         ">>pc\\linka.txt echo verze 5", 'git -C pc commit -qam "Verze 5"', ">>pc\\linka.txt echo verze 6",
         'git -C pc commit -qam "Verze 6"'],
        [("cd pc", "vejdi do repa"), ("git bisect start HEAD HEAD~5", "špatná je teď, dobrá první"),
         ("type linka.txt", "je tam CHYBA?"), ("git bisect good  /  git bisect bad", "odpovídej, dokud nenajde viníka"),
         ("git bisect reset", "zpátky na main")],
        "Git napíše <code>... is the first bad commit</code> a pod tím <code>Verze 4</code>.")


# ---------------------------------------------------------------- kapitola 11: rebase
def kap11(k):
    k.zaklad(server=False)
    k.snimek("r11-uvod", "O přestěhované svatbě", "git rebase", [
        '<div class="mala">KAPITOLA JEDENÁCTÁ</div><h1>Přestěhovaná <span class="grad">svatba</span></h1>',
        '<div class="prirovnani">Gitík fotky <b>nepřesouvá</b>. Vyfotí je znovu na novém místě a staré nechá ležet.</div>'],
        ["Kapitola jedenáctá. O přestěhované svatbě.", "Rebase je kopírování commitů na nový základ."],
        trida="uvod pohadka")
    k.g("pc", "switch", "-q", "-c", "navod")
    k.commit("pc", "Navod: tlak", navod__txt="1. zapni hlavni vypinac\n2. zkontroluj tlak\n")
    k.commit("pc", "Navod: kryt", kryt__txt="zavri kryt\n")
    k.g("pc", "switch", "-q", "main")
    k.commit("pc", "Pas 170", linka__txt=linka(pas=170))
    k.g("pc", "switch", "-q", "navod")
    k.rentgen("r11-rebase", "Rentgen: git rebase", [["rebase", "main"]], [
        "Stojíme na větvi navod a přeneseme ji na konec main.",
        "Větev navod ukazuje na nové commity. Na stůl přibyla změna z main. ORIG HEAD si pamatuje starou špičku.",
        "Main se nepohnul."], soubor="linka.txt", vety2=[
        "Navod ukazuje na kopii, ne na původní commit.", "Linka má teď pás z main.",
        "Graf je rovný, bez svatebního uzlu."])
    k.d.env["GIT_SEQUENCE_EDITOR"] = "sed -i -e '2,$s/^pick/fixup/'"
    k.rentgen("r11-interaktivni", "Rentgen: git rebase -i", [["rebase", "-i", "main"]], [
        "Interaktivní rebase otevře seznam commitů. Tady jsme druhému řádku přepsali pick na fixup.",
        "Ze dvou commitů je jeden. Soubory na stole zůstaly stejné.", "Opět vznikl nový commit s novým číslem."],
        soubor="navod.txt", vety2=["Větev ukazuje na sloučený commit.", "Obsah je stejný jako před úpravou.",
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
    k.ted_ty("Přestěhuj větev", ["Přenes větev <code>navod</code> na konec <code>main</code>.",
                                 "Prohlédni graf před a po.", "Vrať to zpátky."],
             ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"',
              "git -C pc switch -q -c navod", ">pc\\navod.txt echo navod", "git -C pc add -A", 'git -C pc commit -qm "Navod"',
              "git -C pc switch -q main", ">pc\\linka.txt echo dopravnik = 350", 'git -C pc commit -qam "Rychleji"',
              "git -C pc switch -q navod"],
             [("cd pc", "stojíš na větvi navod"), ("git log --oneline --graph --all", "rozcestí"),
              ("git rebase main", "Successfully rebased"), ("git log --oneline --graph --all", "rovná linie"),
              ("git reset --keep ORIG_HEAD", "zpátky"), ("git log --oneline --graph --all", "zase rozcestí")],
             "Po posledním kroku má commit Navod stejné číslo jako na začátku.")


LEKCE = {1: kap1, 6: kap6, 11: kap11}
