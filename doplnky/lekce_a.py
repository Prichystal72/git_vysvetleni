"""Lekce A: server (kap. 2), spojovani (3), vetve a stash (4), navraty (5), dve kroniky (10)."""
from rentgen import obsah_linky as linka


# ---------------------------------------------------------------- kapitola 2: server
def kap2(k):
    k.zaklad(server=False)
    k.g(".", "init", "-q", "--bare", "-b", "main", "hrad.git")
    k.rentgen("r2-remote", "Rentgen: zapsat adresu hradu", [["remote", "add", "origin", "../hrad.git"], ["remote", "-v"]], [
        "Teď se podíváme Gitíkovi pod ruce. Nejdřív zapíšeme adresu hradu.",
        "V tabulce se nezměnilo vůbec nic, protože adresa se zapsala jen do souboru config.",
        "Žádná fotka nikam necestovala. Zatím máme jen přezdívku a adresu."])
    k.rentgen("r2-push", "Rentgen: git push", [["push", "-u", "origin", "main"]], [
        "Pošťák Bouchal technicky. Push mínus u pošle větev main a zapamatuje si, kam patří.",
        "Na hradě vznikla větev main. U nás vznikla přihrádka origin lomeno main. Ta říká, kde byl hrad naposledy.",
        "Stůl, krabice ani moje větve se nezměnily. Push jen odesílá."])
    k.g(".", "clone", "-q", "hrad.git", "franta")
    k.commit("franta", "Franta: dopravnik 350", linka__txt=linka(dopravnik=350))
    k.g("franta", "push", "-q")
    k.rentgen("r2-fetch", "Rentgen: git fetch", [["fetch", "origin"]], [
        "Víla Ptalka technicky. Mezitím Franta poslal na hrad novou fotku. My voláme fetch.",
        "Změnily se jen tři věci: přibyly objekty, posunula se přihrádka origin main a zapsala se poznámka FETCH HEAD.",
        "A tohle je to nejdůležitější: stůl, krabice i moje větev main zůstaly na místě."], soubor="linka.txt", vety2=[
        "Podle čeho se pozná, co leží na stole? HEAD ukazuje na větev, větev na fotku, fotka na seznam a seznam na obsah.",
        "Soubor linka je před i po stejný. Fetch na něj nesáhl.",
        "V grafu je vidět, že origin main je o jednu fotku výš než náš main."])
    k.rentgen("r2-pull", "Rentgen: git pull", [["pull", "--ff-only"]], [
        "Sekretářka Kopírka technicky. Pull je fetch a hned po něm merge.",
        "Posunula se moje větev main a s ní se přepsal soubor na stole i záznam v krabici. Přibyla poznámka ORIG HEAD, tam jsem stál předtím.",
        "Na hradě se nic nezměnilo. Pull jen stahuje."], soubor="linka.txt", vety2=[
        "Odkud se vzal nový text? Větev main teď ukazuje na Frantovu fotku. Git z ní přečetl seznam a z něj obsah.",
        "Obsah ležel zabalený v dot git. Git ho rozbalil a přepsal jím soubor na stole.",
        "Graf je rovný. Jmenovka main jen popojela nahoru."])
    k.g("franta", "switch", "-c", "pokus")
    k.commit("franta", "Franta: pokus", pokus__txt="zkouska\n")
    k.g("franta", "push", "-q", "-u", "origin", "pokus")
    k.rentgen("r2-fetch-vetev", "Rentgen: na hradě je nová větev", [["fetch"], ["switch", "pokus"]], [
        "Franta poslal novou větev. Po fetch se na ni přepneme.",
        "Git sám založil naši větev pokus podle přihrádky a přepsal stůl. Objevil se nový soubor.",
        "Nastavil i upstream, takže pull a push už budou vědět, kam patří."])
    k.g("pc", "switch", "-q", "main")
    k.g("franta", "push", "-q", "origin", "--delete", "pokus")
    k.rentgen("r2-prune", "Rentgen: větev na hradě zmizela", [["fetch", "--prune"], ["branch", "-vv"]], [
        "Franta větev na hradě smazal. Obyčejný fetch by přihrádku nechal, proto přidáme prune.",
        "Zmizela jen přihrádka origin pokus. Moje větev pokus zůstala.",
        "Ve výpisu u ní stojí slovo gone, protože její protějšek na hradě už není."])
    k.karta("r2-karta1", "Karta: fetch a pull", "technicky", [
        "Karta pro fetch. Bere data z hradu, ale na stůl nesahá.",
        "A pull s jeho variantami. Když si nejsi jistý, začni fetchem."],
        co="<code>fetch</code> stáhne objekty a posune přihrádky. <code>pull</code> = fetch + spojení do aktuální větve.",
        cte="Adresu z <code>.git/config</code> a větve na serveru.",
        zapisuje="fetch: objekty, <code>refs/remotes</code>, <code>FETCH_HEAD</code>. pull navíc svou větev, krabici, <code>ORIG_HEAD</code>.",
        soubory="fetch je nemění nikdy. pull přepíše soubory, které se ve spojované verzi liší.",
        odmitne="pull: rozdělaná práce by se přepsala, linie se rozjely a není nastaveno jak spojit, nebo chybí upstream.",
        zpet="fetch není co vracet. Po pull: <code>git reset --keep ORIG_HEAD</code>.",
        varianty=[("git fetch --all --prune", "všechny servery a smazat zaniklé přihrádky"),
                  ("git fetch origin main", "jen jednu větev"), ("git fetch --tags", "stáhnout i všechny štítky"),
                  ("git pull --ff-only", "jen hladké posunutí, jinak nic"),
                  ("git pull --rebase", "moje commity přeskládat nad cizí"),
                  ("git pull --no-rebase", "spojit mergem"), ("git config pull.ff only", "natrvalo jen hladce")])
    k.karta("r2-karta2", "Karta: push, remote, clone", "technicky", [
        "Karta pro push. Odesílá fotky a posouvá větve na serveru.",
        "Ostatní varianty. U force vždy jen s lease, ten nepřepíše cizí práci, o které nevíš."],
        co="<code>push</code> pošle chybějící objekty a posune větev na serveru.",
        cte="Svoji větev a přihrádku.", zapisuje="Na server objekty a větev; u sebe <code>refs/remotes</code>.",
        soubory="Nemění žádné.", odmitne="Server má commity, které ty nemáš (non-fast-forward), nebo je větev chráněná.",
        zpet="<code>git revert</code> a další push. Přepsání historie jen po domluvě.",
        varianty=[("git push -u origin main", "poslat a nastavit upstream"),
                  ("git push origin pokus", "poslat jinou větev, než na které stojím"),
                  ("git push origin --delete pokus", "smazat větev na serveru"),
                  ("git push --tags", "poslat štítky (samy se neposílají)"),
                  ("git push --force-with-lease", "přepsat server, jen když se od fetch nezměnil"),
                  ("git branch -u origin/main", "nastavit upstream dodatečně"),
                  ("git remote set-url origin ADRESA", "změnit adresu serveru"),
                  ("git clone --branch main ADRESA slozka", "klon s vybranou větví")])
    k.ted_ty("Hrad na vlastním disku", [
        "Ve složce <code>pc</code> zjisti, kde bydlí hrad.",
        "Zeptej se na novinky a <b>nic</b> si nenech přepsat. Zkontroluj, že <code>linka.txt</code> je pořád stará.",
        "Teprve potom novinky stáhni na stůl."],
        ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"',
         "git init -q --bare -b main hrad.git", "git -C pc remote add origin ../hrad.git",
         "git -C pc push -q -u origin main", "git clone -q hrad.git franta", "git -C franta config core.autocrlf false",
         ">franta\\linka.txt echo dopravnik = 350", 'git -C franta commit -qam "Franta: dopravnik 350"',
         "git -C franta push -q"],
        [("cd pc", "vejdi do svého repa"), ("git remote -v", "origin ukazuje na ../hrad.git"),
         ("git fetch", "stáhne Frantovu fotku"), ("git status", "behind 'origin/main' by 1 commit"),
         ("type linka.txt", "pořád 300"), ("git pull --ff-only", "Fast-forward"), ("type linka.txt", "teď 350")],
        "<code>git status -sb</code> ukazuje <code>## main...origin/main</code> bez čísel.")


# ---------------------------------------------------------------- kapitola 3: spojovani
def kap3(k):
    k.zaklad(server=False)
    k.g("pc", "switch", "-q", "-c", "rychlost")
    k.commit("pc", "Rychlost: dopravnik 350", linka__txt=linka(dopravnik=350))
    k.g("pc", "switch", "-q", "main")
    k.rentgen("r3-ff", "Rentgen: merge bez svatby (fast-forward)", [["merge", "rychlost"]], [
        "Technicky: merge větve rychlost, když main mezitím nic nového nemá.",
        "Posunula se jen větev main a s ní soubor na stole a v krabici. Žádný nový commit nevznikl.",
        "ORIG HEAD si pamatuje místo před spojením."], soubor="linka.txt", vety2=[
        "Main teď ukazuje na stejný commit jako rychlost.", "Soubor na stole je rozbalený z toho commitu.",
        "V grafu jsou obě jmenovky u sebe."])
    k.g("pc", "switch", "-q", "-c", "navod")
    k.commit("pc", "Navod: nouzove tlacitko", navod__txt="1. zapni hlavni vypinac\n2. zkontroluj nouzove tlacitko\n")
    k.g("pc", "switch", "-q", "main")
    k.commit("pc", "Pas 170", linka__txt=linka(dopravnik=350, pas=170))
    k.rentgen("r3-svatba", "Rentgen: opravdová svatba", [["merge-base", "main", "navod"], ["merge", "--no-edit", "navod"]], [
        "Teď se obě větve rozjely. Merge base ukáže poslední společnou fotku.",
        "Vznikl nový commit se dvěma rodiči. Posunul se main, na stůl přibyl text z větve navod.",
        "Větev navod se nepohnula."], soubor="navod.txt", vety2=[
        "Git porovnal tři verze: společného předka, naši a cizí.",
        "Návod se změnil jen na jedné straně, takže se prostě vzala nová verze.",
        "V grafu je vidět uzel, ve kterém se cesty sbíhají."])
    k.g("pc", "switch", "-q", "-c", "rychle")
    k.commit("pc", "Rychle: dopravnik 500", linka__txt=linka(dopravnik=500, pas=170))
    k.g("pc", "switch", "-q", "main")
    k.commit("pc", "Opatrne: dopravnik 200", linka__txt=linka(dopravnik=200, pas=170))
    k.rentgen("r3-konflikt", "Rentgen: konflikt", [["merge", "rychle"], ["status", "--short"]], [
        "Obě větve změnily stejný řádek. Merge se zastaví v půlce.",
        "V krabici leží soubor třikrát: stupeň jedna je předek, dvě je naše, tři cizí. Přibyl soubor MERGE HEAD.",
        "Větev main se nepohnula. Commit ještě nevznikl."], soubor="linka.txt", vety2=[
        "Pořád stojíme na svém commitu.",
        "Do souboru na stole git zapsal obě verze a mezi ně značky.",
        "Dokud konflikt nevyřešíme, graf se nezmění."])
    k.rentgen("r3-abort", "Rentgen: útěk od oltáře", [["merge", "--abort"]], [
        "Merge abort vrátí všechno před spojení.",
        "Tři stupně z krabice zmizely, soubor je zase náš a MERGE HEAD je pryč.", "Nic se neztratilo, obě větve jsou celé."])
    k.rentgen("r3-theirs", "Rentgen: strategie -X theirs", [["merge", "-X", "theirs", "--no-edit", "rychle"]], [
        "Totéž spojení, ale ve sporných místech předem vyhraje cizí strana.",
        "Vznikl svatební commit bez ptaní. Nesporné změny se pořád spojují z obou stran.",
        "Pozor, nikdo to nezkontroloval. U stroje si výsledek vždy přečti."], soubor="linka.txt", vety2=[
        "Main ukazuje na nový svatební commit.", "Sporný řádek má hodnotu z větve rychle.",
        "Graf ukazuje obě svatby."])
    k.karta("r3-karta", "Karta: merge", "technicky", [
        "Karta pro merge. Spojuje cizí větev do té, na které stojíš.",
        "Varianty. Pozor, mínus velké X theirs řeší jen sporná místa, mínus s ours zahodí celou cizí práci."],
        co="Spojí zadanou větev do aktuální. Hladce posune, nebo udělá commit se dvěma rodiči.",
        cte="Tři verze: společný předek (<code>merge-base</code>), moje, cizí.",
        zapisuje="Commit, svou větev, <code>ORIG_HEAD</code>; při konfliktu <code>MERGE_HEAD</code> a stupně 1/2/3.",
        soubory="Přepíše, co se mění. Při konfliktu do textu vloží značky; u binárky nechá naši verzi.",
        odmitne="Rozdělaná práce by se přepsala; s <code>--ff-only</code> když se linie rozjely.",
        zpet="Během konfliktu <code>git merge --abort</code>. Po spojení <code>git reset --keep ORIG_HEAD</code>.",
        varianty=[("git merge --no-ff vetev", "svatební commit i když to jde hladce"),
                  ("git merge --ff-only vetev", "jen hladce, jinak nic"),
                  ("git merge --squash vetev", "změny do krabice, bez spojení historie"),
                  ("git merge --no-commit vetev", "spojit a nechat zkontrolovat"),
                  ("git merge -X ours / -X theirs", "sporná místa vyhraje jedna strana"),
                  ("git merge -s ours vetev", "zapsat spojení, obsah nechat celý náš"),
                  ("git merge a b c", "více větví naráz (octopus), jen bez konfliktů"),
                  ("git merge --continue", "dokončit po vyřešení")])
    k.ted_ty("Vyvolej a vyřeš konflikt", [
        "Spoj větev <code>rychle</code> do <code>main</code>.", "Podívej se na značky v souboru a pak spojení zruš.",
        "Spoj znovu, nech v souboru <code>dopravnik = 400</code> a svatbu dokonči."],
        ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"',
         "git -C pc switch -q -c rychle", ">pc\\linka.txt echo dopravnik = 500", 'git -C pc commit -qam "Rychle"',
         "git -C pc switch -q main", ">pc\\linka.txt echo dopravnik = 200", 'git -C pc commit -qam "Opatrne"'],
        [("cd pc", "vejdi do repa"), ("git merge rychle", "CONFLICT (content)"), ("type linka.txt", "obě verze a značky"),
         ("git merge --abort", "všechno zpátky"), ("git merge rychle", "znovu konflikt"),
         ("echo dopravnik = 400> linka.txt", "přepíše soubor tvým rozhodnutím"), ("git add linka.txt", "konflikt je vyřešen"),
         ("git commit --no-edit", "vznikne svatební commit")],
        "<code>git log --oneline --graph</code> ukazuje uzel se dvěma větvemi a <code>git status</code> hlásí čistý strom.")


# ---------------------------------------------------------------- kapitola 4: vetve a stash
def kap4(k):
    k.zaklad(server=False)
    k.rentgen("r4-vetev", "Rentgen: založit ponk", [["switch", "-c", "pokus"]], [
        "Technicky: switch mínus c založí větev a přepne na ni.",
        "Přibyla jen jedna jmenovka a HEAD ukazuje na ni.",
        "Nezkopíroval se ani jeden soubor. Větev je jen malý soubor s číslem commitu."])
    k.commit("pc", "Pokus: pas 200", linka__txt=linka(pas=200), filtr__txt="filtr zapnut\n")
    k.rentgen("r4-zpet", "Rentgen: přepnout na jinou větev", [["switch", "main"]], [
        "Vracíme se na main. Teď se bude hýbat se stolem.",
        "Soubor linka se přepsal starší verzí a soubor filtr ze stolu zmizel.",
        "Větev pokus se nezměnila. Filtr je pořád uložený v ní."], soubor="linka.txt", vety2=[
        "HEAD teď ukazuje na main, a ten na jiný commit.",
        "Git rozbalil obsah z toho commitu a přepsal jím soubor na stole.",
        "V grafu stojíme o commit níž."])
    k.zapis("pc/linka.txt", linka(otoc=120))
    k.zapis("pc/nove.txt", "rozdelana novinka\n")
    k.rentgen("r4-stash", "Rentgen: git stash -u", [["stash", "push", "-u", "-m", "rozdelana otoc"]], [
        "Máme rozdělanou práci a potřebujeme čistý stůl. Přidáme mínus u, aby šel do šuplíku i nový soubor.",
        "V šuplíku přibyla položka. Stůl se vrátil k poslednímu commitu a nový soubor zmizel.",
        "Moje větve se nezměnily."], soubor="linka.txt", vety2=[
        "Šuplík je ve skutečnosti také commit, jen stranou od větví.",
        "Na stole je zase čistá verze.", "V grafu je vidět jako refs stash."])
    k.rentgen("r4-apply", "Rentgen: git stash apply", [["stash", "apply"]], [
        "Apply obsah šuplíku vrátí na stůl, ale v šuplíku ho nechá.",
        "Soubory jsou zpátky a položka v šuplíku zůstala.", "Teprve drop ji vyhodí. Pop udělá obojí najednou."])
    k.rentgen("r4-drop", "Rentgen: git stash drop", [["stash", "drop"]], [
        "Teď šuplík vyprázdníme.", "Zmizela jen položka v šuplíku. Soubory na stole zůstaly.",
        "Zahozený šuplík se zachraňuje těžko, proto nejdřív zkontroluj stůl."])
    k.karta("r4-karta", "Karta: větve a šuplík", "technicky", [
        "Karta pro switch, branch a stash.", "A nejužitečnější varianty."],
        co="<code>branch</code> spravuje jmenovky, <code>switch</code> přepíná, <code>stash</code> odkládá rozdělanou práci.",
        cte="Cílový commit a rozdíl proti aktuálnímu.",
        zapisuje="<code>refs/heads</code>, <code>HEAD</code>, krabici; stash vytvoří commity v <code>refs/stash</code>.",
        soubory="Přepíše jen soubory, které se mezi větvemi liší. Nesledované nechává být.",
        odmitne="Přepnutí by přepsalo rozdělanou nebo nesledovanou práci.",
        zpet="<code>git switch -</code>; smazanou větev <code>git branch jmeno SHA</code> (SHA z reflogu).",
        varianty=[("git switch -c nova origin/nova", "větev podle serveru"), ("git branch -m stare nove", "přejmenovat"),
                  ("git branch --merged", "co už je spojené a lze smazat"), ("git switch --detach v1", "prohlížet starou verzi"),
                  ("git stash list / show -p", "co v šuplíku je"), ("git stash push -- soubor", "odložit jen jeden soubor"),
                  ("git stash branch nova", "ze šuplíku udělat větev"), ("git switch --merge vetev", "přenést rozdělané s sebou")])
    k.ted_ty("Ponk a šuplík", [
        "Založ větev <code>pokus</code> a udělej v ní commit s novým souborem.",
        "Vrať se na <code>main</code> a ověř, že nový soubor zmizel.",
        "Rozdělej změnu v <code>linka.txt</code>, schovej ji do šuplíku a zase vytáhni."],
        ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"'],
        [("cd pc", "vejdi do repa"), ("git switch -c pokus", "Switched to a new branch"),
         ("echo filtr> filtr.txt", "nový soubor"), ("git add filtr.txt", "do krabice"), ('git commit -m "Filtr"', "cvak"),
         ("git switch main", "a pak dir: filtr.txt tu není"), ("echo dopravnik = 999> linka.txt", "rozdělaná práce"),
         ("git stash", "čistý stůl"), ("git stash pop", "změna je zpátky")],
        "<code>git status --short</code> ukazuje <code> M linka.txt</code> a <code>git stash list</code> nic.")


# ---------------------------------------------------------------- kapitola 5: navraty
def kap5(k):
    k.zaklad(server=False)
    k.commit("pc", "Chyba: dopravnik 900", linka__txt=linka(dopravnik=900))
    k.zapis("pc/linka.txt", linka(dopravnik=1))
    k.rentgen("r5-restore", "Rentgen: git restore", [["restore", "linka.txt"]], [
        "Guma technicky. Restore přepíše soubor na stole tím, co je v krabici.",
        "Změnil se jen soubor na stole.", "Co nebylo v krabici ani v commitu, je pryč natrvalo."])
    k.rentgen("r5-restore-source", "Rentgen: soubor ze starší fotky", [["restore", "--source=HEAD~1", "linka.txt"]], [
        "S přepínačem source vezmeme soubor z předchozího commitu.",
        "Opět se změnil jen stůl. Krabice ani větev se nehnuly.", "Status teď ukáže, že soubor je upravený."])
    k.g("pc", "restore", "linka.txt")
    k.rentgen("r5-revert", "Rentgen: git revert", [["revert", "--no-edit", "HEAD"]], [
        "Protikouzlo. Revert udělá nový commit s opačnou změnou.",
        "Větev se posunula dopředu, soubor na stole se vrátil.", "Historie zůstala celá, proto je to bezpečné i po odeslání."],
        soubor="linka.txt", vety2=["Main ukazuje na nový commit.", "Obsah je zase jako před chybou.",
                                   "V grafu je chyba i její oprava."])
    k.rentgen("r5-reset", "Rentgen: git reset --hard", [["reset", "--hard", "HEAD~2"]], [
        "Teď tvrdý reset o dva commity zpátky.",
        "Větev skočila dozadu, krabice i stůl se přepsaly. ORIG HEAD si pamatuje, kde jsme byli.",
        "Objekty se nesmazaly. Commity jen nemají jmenovku."])
    k.rentgen("r5-zachrana", "Rentgen: záchrana přes ORIG_HEAD", [["reset", "--keep", "ORIG_HEAD"]], [
        "Záchrana hned po chybě: reset na ORIG HEAD. Varianta keep navíc nepřepíše rozdělanou práci.",
        "Větev i stůl jsou zpátky.", "Když už ORIG HEAD ukazuje jinam, pomůže reflog."])
    k.zapis("pc/smeti.tmp", "x\n")
    k.zapis("pc/log/beh.log", "x\n")
    k.rentgen("r5-clean", "Rentgen: git clean", [["clean", "-n", "-d"], ["clean", "-f", "-d"]], [
        "Clean maže nesledované soubory. Nejdřív vždy nanečisto s mínus n, teprve pak mínus f.",
        "Ze stolu zmizely oba nesledované soubory.", "Tohle git neumí vrátit, protože ty soubory nikdy neviděl."])
    k.karta("r5-karta", "Karta: pět návratů", "technicky", [
        "Karta všech návratů. Rozhoduje, co chceš vrátit.", "A varianty. Hard a clean mažou, před nimi se podívej na status."],
        co="<code>restore</code> soubory, <code>revert</code> nový opačný commit, <code>reset</code> posune větev, <code>clean</code> smaže nesledované.",
        cte="Krabici, zadaný commit, reflog.",
        zapisuje="revert commit; reset větev, <code>ORIG_HEAD</code>, reflog; restore jen stůl nebo krabici.",
        soubory="restore, <code>reset --hard</code> a clean přepisují nebo mažou.",
        odmitne="revert s rozdělanou prací; <code>clean</code> bez <code>-f</code>.",
        zpet="Commity přes <code>git reflog</code>. Necommitnutou práci ne.",
        varianty=[("git restore --staged soubor", "vyndat z krabice"), ("git restore -p", "vracet po kouskách"),
                  ("git reset --soft HEAD~1", "zrušit commit, změny nechat v krabici"),
                  ("git reset --mixed HEAD~1", "změny nechat jen na stole"), ("git reset --keep SHA", "zpět bez ztráty rozdělaného"),
                  ("git revert -m 1 SHA", "vrátit svatební commit"), ("git clean -n -d -x", "ukázat i ignorované soubory"),
                  ("git reflog show main", "kde všude větev byla")])
    k.ted_ty("Ztrať a najdi", [
        "Smaž poslední commit tvrdým resetem.", "Ověř, že <code>linka.txt</code> je stará.",
        "Zachraň commit zpátky."],
        ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"',
         ">pc\\linka.txt echo dopravnik = 350", 'git -C pc commit -qam "Rychlejsi dopravnik"'],
        [("cd pc", "vejdi do repa"), ("git log --oneline", "dva commity"), ("git reset --hard HEAD~1", "jeden zmizel"),
         ("type linka.txt", "300"), ("git reflog", "zmizelý commit je tu pořád"),
         ("git reset --hard ORIG_HEAD", "zpátky")],
        "<code>git log --oneline</code> ukazuje zase dva commity a v souboru je 350.")


# ---------------------------------------------------------------- kapitola 10: dve kroniky
def kap10(k):
    k.zaklad(franta=True)
    k.snimek("r10-uvod", "O dvou kronikách", "když push doma neprošel", [
        '<div class="mala">KAPITOLA DESÁTÁ</div><h1>Dvě kroniky <span class="grad">jednoho hradu</span></h1>',
        '<div class="prirovnani">Pepa psal doma, pošťák se vrátil s nepořízenou. Franta mezitím psal v práci. <b>Která kronika platí?</b></div>'],
        ["Kapitola desátá. O dvou kronikách.", "Obě. Jen je potřeba je správně spojit."], trida="uvod pohadka")
    k.commit("pc", "Doma: dopravnik 360", linka__txt=linka(dopravnik=360))
    k.commit("franta", "Prace: navod doplnen", navod__txt="1. zapni hlavni vypinac\n2. zkontroluj tlak\n")
    k.g("franta", "push", "-q")
    k.rentgen("r10-odmitnut", "Rentgen: odmítnutý push", [["push"]], [
        "Doma zkusíme push, ale na hradě je mezitím práce z jiného počítače.",
        "Nezměnilo se nic, ani u nás, ani na hradě.", "Odmítnutý push nic nepokazí. Jen říká: nejdřív si stáhni, co ti chybí."])
    k.rentgen("r10-zaloha", "Rentgen: nejdřív záloha", [["bundle", "create", "../zaloha.bundle", "--all"],
                                                       ["bundle", "verify", "../zaloha.bundle"]], [
        "Před spojováním si zabalíme celé repo do jednoho souboru.",
        "V repozitáři se nic nezměnilo.", "Z toho souboru jde kdykoli naklonovat přesně dnešní stav."])
    k.rentgen("r10-fetch", "Rentgen: podívat se, co je nového", [["fetch"], ["status", "-sb"]], [
        "Fetch a status. Ahead jedna, behind jedna: každá kronika má jednu stránku navíc.",
        "Posunula se jen přihrádka. Naše práce je netknutá.", "Teď víme, s čím spojujeme."], soubor="linka.txt", vety2=[
        "Naše HEAD je pořád na domácím commitu.", "Soubor na stole je náš.", "Graf ukazuje rozcestí."])
    k.rentgen("r10-merge", "Rentgen: spojit obě kroniky", [["merge", "--no-edit", "origin/main"]], [
        "Spojíme přihrádku origin main do naší větve.",
        "Vznikl spojovací commit. Na stole je naše linka i cizí návod.",
        "Měnily se různé soubory, proto bez konfliktu."], soubor="navod.txt", vety2=[
        "Main ukazuje na spojovací commit se dvěma rodiči.", "Návod přišel z druhé kroniky.", "Cesty se sešly."])
    k.rentgen("r10-push", "Rentgen: a teď už pošťák projde", [["push"]], [
        "Znovu push.", "Hrad se posunul na spojovací commit a přihrádka s ním.",
        "Na druhém počítači stačí pull a oba mají stejnou kroniku."])
    k.prepinace("r10-recept", "Recept: dvě kroniky po krocích", [
        ("git status -sb", "jsem napřed, nebo pozadu?"), ("git bundle create ../zaloha.bundle --all", "záloha všeho"),
        ("git push origin main", "zkusit; chybu si celou uložit"), ("git fetch origin", "stáhnout, nic nepřepíše"),
        ("git log --oneline --graph --all", "podívat se na rozcestí"), ("git merge origin/main", "spojit (nebo rebase)"),
        ("git push origin main", "odeslat spojené"), ("git merge --abort", "únik, když se spojení nepovede")],
        ["Recept na první čtyři kroky: podívat se, zálohovat, zkusit odeslat a stáhnout.",
         "Druhá polovina: prohlédnout, spojit, odeslat. A únikový východ."])
    k.ted_ty("Spoj dvě kroniky", [
        "Ve složce <code>pc</code> zkus push a přečti si, proč neprošel.", "Zjisti, o kolik jsi napřed a pozadu.",
        "Spoj obě práce a odešli."],
        ["call :repo pc", ">pc\\linka.txt echo dopravnik = 300", "git -C pc add -A", 'git -C pc commit -qm "Prvni verze"',
         "git init -q --bare -b main hrad.git", "git -C pc remote add origin ../hrad.git",
         "git -C pc push -q -u origin main", "git clone -q hrad.git franta",
         ">franta\\navod.txt echo zapni vypinac", "git -C franta add -A",
         'git -C franta commit -qm "Prace: navod"', "git -C franta push -q",
         ">pc\\linka.txt echo dopravnik = 360", 'git -C pc commit -qam "Doma: dopravnik"'],
        [("cd pc", "vejdi do repa"), ("git push", "rejected (fetch first)"), ("git fetch", "stáhne cizí commit"),
         ("git status -sb", "[ahead 1, behind 1]"), ("git merge --no-edit origin/main", "spojovací commit"),
         ("git push", "projde")],
        "<code>git status -sb</code> je bez čísel a <code>git log --oneline --graph</code> ukazuje obě práce.")


LEKCE = {2: kap2, 3: kap3, 4: kap4, 5: kap5, 10: kap10}
