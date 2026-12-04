"""Lekce C: vnitrek (kap. 7), poradek (8), finty (9), pokrocila kouzla (12)."""
from rentgen import obsah_linky as linka


# ---------------------------------------------------------------- kapitola 7: vnitrek
def kap7(k):
    k.zaklad(server=False)
    k.rentgen("r7-catfile", "Rentgen: nahlédnout do objektů", [["cat-file", "-p", "HEAD"], ["ls-tree", "HEAD"]], [
        "Cat file mínus p ukáže commit, ls tree ukáže jeho seznam souborů.", "Oba příkazy jen čtou.",
        "Takhle si řetěz commit, seznam, obsah projdeš vlastníma rukama."], limit=11)
    k.rentgen("r7-gc", "Rentgen: git gc", [["gc", "-q"]], [
        "Úklid kabely. Gc zabalí volné objekty do balíku.", "Změnil se jen způsob uložení objektů.",
        "Čísla commitů, větve ani soubory se nezměnily."])
    k.g("pc", "reset", "-q", "--hard", "HEAD~1")
    k.g("pc", "reflog", "expire", "--expire=now", "--all")
    k.rentgen("r7-fsck", "Rentgen: git fsck", [["fsck", "--unreachable"]], [
        "Smazali jsme commit a i reflog. Fsck najde objekty, na které nic neukazuje.", "Fsck nic nemění.",
        "Dokud je gc neuklidí, jdou ještě zachránit."])
    k.karta("r7-karta", "Karta: pod kapotou", "technicky", [
        "Karta vnitřních příkazů.", "A jejich varianty."],
        co="Čtou a udržují databázi objektů.", cte="<code>.git/objects</code>, reference.",
        zapisuje="Jen <code>gc</code>, <code>maintenance</code>, <code>update-ref</code>.", soubory="Nemění.",
        odmitne="Poškozený objekt: příkaz skončí chybou.", zpet="Po <code>gc --prune=now</code> osiřelé objekty zpět nejdou.",
        varianty=[("git cat-file -t / -s SHA", "typ a velikost objektu"), ("git rev-parse HEAD~2", "přeložit jméno na číslo"),
                  ("git ls-files -s", "obsah krabice"), ("git count-objects -vH", "kolik místa objekty zabírají"),
                  ("git for-each-ref", "všechny reference"), ("git hash-object -w soubor", "uložit obsah jako blob"),
                  ("git fsck --lost-found", "vytáhnout osiřelé"), ("git maintenance start", "údržba na pozadí")])
    k.ted_ty("Najdi svůj soubor v kabele", ["Zjisti číslo seznamu a obsahu souboru <code>linka.txt</code>.",
                                           "Vypiš obsah přímo z objektu."],
             ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"'],
             [("cd pc", "vejdi do repa"), ("git cat-file -p HEAD", "řádek tree"), ("git ls-tree HEAD", "řádek blob"),
              ("git rev-parse HEAD:linka.txt", "číslo obsahu"), ("git cat-file -p HEAD:linka.txt", "dopravnik = 300")],
             "Číslo z <code>rev-parse</code> je stejné jako u řádku blob v <code>ls-tree</code>.")


# ---------------------------------------------------------------- kapitola 8: poradek
def kap8(k):
    k.zaklad(server=False)
    k.commit("pc", "Omylem i vystup", beh__log="stary log\n")
    k.zapis("pc/.gitignore", "*.log\n")
    k.rentgen("r8-ignore", "Rentgen: .gitignore nestačí", [["status", "--short"], ["check-ignore", "-v", "--no-index", "beh.log"]], [
        "Do gitignore jsme napsali hvězdička tečka log. Soubor beh log už ale v gitu je.",
        "Nezměnilo se nic. Check ignore potvrdí, které pravidlo sedí.",
        "Na už sledované soubory gitignore neplatí."])
    k.rentgen("r8-rm", "Rentgen: git rm --cached", [["rm", "--cached", "beh.log"], ["add", ".gitignore"],
                                                    ["commit", "-m", "Log uz nesledovat"]], [
        "Rm s přepínačem cached vyřadí soubor ze sledování.", "Z krabice zmizel, na stole zůstal.",
        "Pozor, ostatním ho příští pull ze stolu smaže."])
    k.rentgen("r8-mv", "Rentgen: git mv", [["mv", "navod.txt", "obsluha.txt"], ["status", "--short"]], [
        "Přejmenování přes git mv.", "Na stole i v krabici je nové jméno se stejným číslem obsahu.",
        "Git přejmenování neukládá, pozná ho podle stejného obsahu."])
    k.karta("r8-karta", "Karta: pořádek", "technicky", [
        "Karta pro ignorování, atributy a hooky.", "A kam se co zapisuje."],
        co="<code>.gitignore</code> skrývá nesledované, <code>.gitattributes</code> řídí konce řádků a typy, hooky hlídají akce.",
        cte="Soubory pravidel v repu, <code>.git/info/exclude</code>, <code>.git/hooks</code>.",
        zapisuje="<code>rm</code>, <code>mv</code> mění krabici.", soubory="<code>rm</code> bez <code>--cached</code> soubor smaže.",
        odmitne="<code>rm</code> souboru s neuloženou změnou.", zpet="Před commitem <code>git restore --staged --worktree</code>.",
        varianty=[("!dulezity.log", "výjimka z pravidla"), ("slozka/", "ignorovat celou složku"),
                  (".git/info/exclude", "ignorovat jen u mě"), ("git add -f soubor", "přidat i ignorovaný"),
                  ("*.pro binary", "v .gitattributes: nesahat na bajty"), ("git add --renormalize .", "přepočítat konce řádků"),
                  ("git config core.hooksPath hooks", "hooky sdílené v repu"), ("git commit --no-verify", "hook přeskočit")])
    k.ted_ty("Vyhoď nezvaného hosta", ["Zjisti, proč git sleduje <code>tmp.log</code>, i když je v gitignore.",
                                      "Přestaň ho sledovat, ale nesmaž ho."],
             ["call :repo pc", ">pc\\tmp.log echo log", "git -C pc add -A", 'git -C pc commit -qm "S logem"',
              ">pc\\.gitignore echo *.log", "git -C pc add .gitignore", 'git -C pc commit -qm "Ignore"'],
             [("cd pc", "vejdi do repa"), ("git ls-files", "tmp.log je sledovaný"), ("git rm --cached tmp.log", "vyřadit"),
              ('git commit -m "Log ven"', "cvak"), ("dir", "soubor na disku je"), ("git status --short", "nic")],
             "<code>git ls-files</code> už <code>tmp.log</code> neukazuje, ale <code>dir</code> ano.")


# ---------------------------------------------------------------- kapitola 9: finty
def kap9(k):
    k.zaklad(server=False)
    k.commit("pc", "Dopravnik 350", linka__txt=linka(dopravnik=350))
    k.rentgen("r9-blame", "Rentgen: kdo a kdy", [["blame", "linka.txt"]], [
        "Blame u každého řádku ukáže commit, který ho naposledy změnil.", "Jen čte.", "Hledání konkrétní hodnoty umí log mínus velké S."])
    k.rentgen("r9-archive", "Rentgen: git archive", [["archive", "-o", "../verze.zip", "HEAD"]], [
        "Archive zabalí soubory jedné verze bez historie.", "V repozitáři se nic nezměnilo.", "Zip vznikl mimo repo."])
    k.rentgen("r9-worktree", "Rentgen: git worktree", [["worktree", "add", "../druhy-stul", "HEAD~1"], ["worktree", "list"]], [
        "Druhý stůl ke stejné kabele.", "Tady se nic nezměnilo. Soubory starší verze jsou ve vedlejší složce.",
        "Hodí se, když potřebuješ nahlédnout do staré verze a nechceš uklízet."])
    k.karta("r9-karta", "Karta: finty do práce", "technicky", [
        "Karta hledacích a přenášecích příkazů.", "A užitečné varianty."],
        co="Hledají v historii a přenášejí repo nebo soubory.", cte="Historii a soubory.",
        zapisuje="Soubory mimo repo (zip, bundle, patch) nebo další pracovní složku.", soubory="Na tvém stole nic.",
        odmitne="<code>worktree add</code> větve, která už je jinde rozbalená.",
        zpet="<code>git worktree remove</code>, soubory smazat.",
        varianty=[("git log -p -- soubor", "historie souboru se změnami"), ("git log -S text", "kdy se text objevil nebo zmizel"),
                  ("git log --follow soubor", "i přes přejmenování"), ("git log --since=\"2 weeks\"", "za poslední dobu"),
                  ("git shortlog -sn", "kdo kolik commitů"), ("git grep -n text v1.0", "hledat ve staré verzi"),
                  ("git bundle create x.bundle --all", "repo do jednoho souboru"), ("git clone x.bundle slozka", "obnovit z balíku")])
    k.ted_ty("Přenes repo bez sítě", ["Zabal repo do jednoho souboru.", "Naklonuj ho do složky <code>kopie</code>."],
             ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"'],
             [("cd pc", "vejdi do repa"), ("git bundle create ../balik.bundle --all", "zabalit"), ("cd ..", "o složku výš"),
              ("git clone balik.bundle kopie", "obnovit"), ("git -C kopie log --oneline", "stejná historie")],
             "Číslo commitu v <code>kopie</code> je stejné jako v <code>pc</code>.")


# ---------------------------------------------------------------- kapitola 12: pokrocila kouzla
def kap12(k):
    k.zaklad()
    k.snimek("r12-uvod", "O pokročilých kouzlech", "z tlusté knihy", [
        '<div class="mala">KAPITOLA DVANÁCTÁ</div><h1>Tlustá kniha <span class="grad">kouzel</span></h1>',
        '<div class="prirovnani">Tahle kouzla nepotřebuješ každý den. <b>Je ale dobré vědět, že existují.</b></div>'],
        ["Kapitola dvanáctá. O pokročilých kouzlech.", "Nemusíš je umět z hlavy. Stačí vědět, kde hledat."],
        trida="uvod pohadka")
    k.repo("knihovna")
    k.commit("knihovna", "Knihovna ventilu", ventil__txt="ventil v1\n")
    k.rentgen("r12-submodule", "Rentgen: git submodule", [["submodule", "add", "../knihovna", "lib"],
                                                          ["commit", "-m", "Knihovna jako submodul"]], [
        "Submodul vloží cizí repo do podsložky.",
        "Do krabice se nezapsaly soubory knihovny, jen číslo jejího commitu. Přibyl soubor gitmodules.",
        "Po klonu je potřeba submodule update s přepínačem init."])
    k.g("pc", "push", "-q")
    k.rentgen("r12-notes", "Rentgen: git notes", [["notes", "add", "-m", "Overeno na stroji"], ["log", "-1"]], [
        "Poznámka ke commitu, která nezmění jeho číslo.", "Přibyly objekty a skrytá reference pro poznámky. Commit zůstal stejný.",
        "Poznámky se samy neposílají."], limit=11)
    k.g("pc", "switch", "-q", "-c", "oprava")
    k.commit("pc", "Oprava navodu", navod__txt="1. zapni hlavni vypinac\n2. zkontroluj tlak\n")
    k.rentgen("r12-patch", "Rentgen: poslat změnu jako soubor", [["format-patch", "-1", "-o", "../posta"],
                                                                 ["switch", "main"], ["am", "../posta/0001-Oprava-navodu.patch"]], [
        "Format patch udělá z commitu soubor. Am ho jinde zase promění v commit.",
        "Na main vznikl commit se stejnou zprávou a autorem.", "Takhle se přenáší změny e-mailem nebo na flashce."],
        soubor="navod.txt", vety2=["Main ukazuje na nový commit.", "Návod je opravený.", "Graf ukazuje obě kopie."])
    k.rentgen("r12-updateref", "Rentgen: git update-ref", [["update-ref", "refs/heads/zaloha", "HEAD~1"]], [
        "Nejnižší úroveň: jmenovku zapíšeme ručně.", "Přibyla jen reference.",
        "V běžné práci použij git branch, ten hlídá chyby."])
    k.rentgen("r12-shallow", "Rentgen: mělký klon", [["clone", "--depth", "1", "file://" + (k.d.koren / "hrad.git").as_posix(), "../melky"]], [
        "Mělký klon stáhne jen poslední commit.", "V našem repu se nic nezměnilo.",
        "Hodí se u velkých rep. Celou historii doplní fetch s přepínačem unshallow."])
    k.prepinace("r12-dalsi", "Další kouzla z tlusté knihy", [
        ("git sparse-checkout set slozka", "rozbalit jen část repa"), ("git clone --filter=blob:none", "obsahy stahovat až při potřebě"),
        ("git subtree add --prefix=lib ...", "cizí repo vložit i se soubory"), ("git filter-repo", "přepsat celou historii (doplněk)"),
        ("git commit -S / git tag -s", "podepsat klíčem"), ("git replace A B", "tvářit se, že je commit jiný"),
        ("git bisect run test.cmd", "hledat viníka automaticky"), ("git instaweb / git daemon", "prohlížet nebo sdílet přes síť")],
        ["Na velká repa je sparse checkout a částečný klon.", "Na historii a podpisy filter repo, podpisy a replace."])
    k.karta("r12-karta", "Karta: submodul, patch, mělký klon", "technicky", [
        "Karta pokročilých příkazů.", "A jejich varianty."],
        co="Skládání rep, přenos změn soubory, úsporné klony.", cte="Cizí repo, commity.",
        zapisuje="<code>.gitmodules</code>, odkaz na commit, soubory patchů.",
        soubory="submodul vytvoří podsložku, <code>am</code> přepíše dotčené soubory.",
        odmitne="<code>am</code> když patch nesedí; submodul do obsazené složky.",
        zpet="<code>git am --abort</code>, <code>git submodule deinit</code> a <code>git rm</code>.",
        varianty=[("git clone --recurse-submodules", "klon i se submoduly"), ("git submodule update --init", "dorozbalit submoduly"),
                  ("git submodule update --remote", "posunout na novější"), ("git apply zmena.patch", "použít bez commitu"),
                  ("git am --keep-cr", "Windows: zachovat konce řádků CRLF"), ("git fetch --unshallow", "doplnit historii"),
                  ("git push origin refs/notes/*", "odeslat poznámky"), ("git sparse-checkout disable", "zase všechno")])
    k.ted_ty("Změna na flashce", ["Z commitu ve větvi <code>oprava</code> udělej soubor.", "Použij ho na <code>main</code>."],
             ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"',
              "git -C pc switch -q -c oprava", ">pc\\linka.txt echo dopravnik = 320", 'git -C pc commit -qam "Oprava"',
              "git -C pc switch -q main"],
             [("cd pc", "stojíš na main"), ("git format-patch -1 oprava -o ../posta", "vznikne 0001-Oprava.patch"),
              ("git am --keep-cr ../posta/0001-Oprava.patch", "Applying: Oprava"), ("type linka.txt", "dopravnik = 320")],
             "<code>git log --oneline</code> na main ukazuje commit Oprava.")


LEKCE = {7: kap7, 8: kap8, 9: kap9, 12: kap12}
