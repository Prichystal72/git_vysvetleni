"""Kapitola 13: od prazdne slozky po vlastni remote, na disku a na GitHubu."""

# Postup pro GitHub: do snimku i do cviceni.md. Neda se vyzkouset automaticky (ucet, web).
GITHUB = [
    ("1. Účet", "Založ si účet na github.com a přihlas se.", None),
    ("2. Prázdné repo", "Na webu vpravo nahoře + a New repository. Zadej jméno, zvol Private. "
                        "Nezaškrtávej README, .gitignore ani licenci – repo musí být prázdné.", None),
    ("3. Klíč", "Jen když ještě žádný nemáš (na dotaz o přepsání odpověz n). Dotazy potvrď Enterem, "
                "heslo ke klíči je doporučené.", 'ssh-keygen -t ed25519 -C "tvuj@email"'),
    ("4. Veřejná část", "Vypiš a zkopíruj celý řádek. Soubor bez .pub nikomu neposílej.",
     "type %USERPROFILE%\\.ssh\\id_ed25519.pub"),
    ("5. Vložit na GitHub", "Settings → SSH and GPG keys → New SSH key, vlož řádek a ulož.", None),
    ("6. Ověřit", "Poprvé potvrď yes. Správná odpověď začíná Hi a tvým jménem.", "ssh -T git@github.com"),
    ("7. Adresa", "Ve složce svého repa. Místo UZIVATEL a REPO dej svoje.",
     "git remote add github git@github.com:UZIVATEL/REPO.git"),
    ("8. Odeslat", "Potom obnov stránku repa na webu a uvidíš své soubory.", "git push -u github main"),
]


def kap13(k):
    k.snimek("r13-uvod", "O vlastním hradu", "od nuly", [
        '<div class="mala">KAPITOLA TŘINÁCTÁ</div><h1>Postav si <span class="grad">vlastní hrad</span></h1>',
        '<div class="prirovnani">Žádný připravený skript. <b>Repo i remote si založíš sám.</b></div>'],
        ["Kapitola třináctá. O vlastním hradu.", "Projdeme to od prázdné složky až na GitHub."], trida="uvod pohadka")
    (k.d.koren / "projekt").mkdir()
    k.rentgen("r13-init", "Rentgen: nové repo", [["init", "-b", "main"]], [
        "Máme prázdnou složku projekt a v ní spustíme init.",
        "Vznikla složka dot git a HEAD ukazuje na budoucí větev main.", "Zatím žádný commit."], repo="projekt")
    k.rentgen("r13-config", "Rentgen: kdo jsem", [["config", "user.name", "Jan Novak"],
                                                  ["config", "user.email", "jan@example.com"]], [
        "Git musí vědět, kdo fotí. Nastavíme jméno a e-mail.",
        "V tabulce se nezměnilo nic, zapsalo se to jen do souboru config.",
        "S přepínačem global platí nastavení pro všechna tvoje repa."], repo="projekt")
    k.zapis("projekt/readme.txt", "ahoj\n")
    k.g("projekt", "add", "readme.txt")
    k.rentgen("r13-commit", "Rentgen: první commit", [["commit", "-m", "Prvni verze"]], [
        "První commit.", "Vznikla větev main a přibyly objekty.", "Repo žije, ale jen na tomto disku."], repo="projekt")
    k.rentgen("r13-bare", "Rentgen: založit remote", [["init", "--bare", "-b", "main", "../muj-hrad.git"]], [
        "Remote je obyčejné repo bez pracovní složky. Založí ho init s přepínačem bare.",
        "V našem projektu se nezměnilo nic. Vznikla vedlejší složka muj-hrad.git.",
        "Zatím je prázdná a náš projekt o ní neví."], repo="projekt")
    k.rentgen("r13-remote", "Rentgen: připojit remote", [["remote", "add", "origin", "../muj-hrad.git"],
                                                        ["push", "-u", "origin", "main"]], [
        "Zapíšeme adresu a pošleme první commit.",
        "Na remote vznikla větev main a u nás přihrádka origin main.",
        "Od teď stačí psát jen push a pull."], repo="projekt", server="muj-hrad.git")
    k.g(".", "clone", "-q", "muj-hrad.git", "druhy-pc")
    k.commit("druhy-pc", "Z druheho PC", readme__txt="ahoj\nz druheho pc\n")
    k.g("druhy-pc", "push", "-q")
    k.rentgen("r13-pull", "Rentgen: druhý počítač", [["pull"]], [
        "Na druhém počítači jsme repo naklonovali, upravili a odeslali. Teď si změnu stáhneme.",
        "Posunula se naše větev a přepsal se soubor.", "Takhle drží dva počítače stejnou kroniku."],
        repo="projekt", server="muj-hrad.git")

    for cast, od, do in (("1", 0, 4), ("2", 4, 8)):
        radky = "".join(
            f"<code>{n}</code><span>{t}{'<br><code>' + p.replace('%', '&#37;') + '</code>' if p else ''}</span>"
            for n, t, p in GITHUB[od:do])
        k.snimek(f"r13-github{cast}", f"Hrad na GitHubu ({cast}/2)", "skutečný server", [
            f'<div class="kvar siroka github">{radky}</div>'],
            ["Totéž na GitHubu. Založ si účet a prázdné repo, vytvoř klíč a vypiš jeho veřejnou část."
             if cast == "1" else
             "Klíč vlož na GitHub, ověř spojení, přidej adresu a odešli. Remote jsme tentokrát nazvali github."])
    k.prepinace("r13-potize", "Když to nejde", [
        ("Permission denied (publickey)", "klíč na GitHubu chybí nebo je to jiný"),
        ("rejected (fetch first)", "repo na webu není prázdné: git pull --rebase github main, pak push"),
        ("remote github already exists", "oprav adresu: git remote set-url github ADRESA"),
        ("Repository not found", "překlep v adrese nebo nemáš přístup"),
        ("src refspec main does not match any", "ještě nemáš commit, nebo se branch jmenuje jinak"),
        ("git@github.com místo https://", "https nepoužije klíč; přihlásí tě okno v prohlížeči")],
        ["Nejčastější hlášky: špatný klíč, neprázdné repo a už existující adresa.",
         "Dál překlep v adrese, chybějící commit a rozdíl mezi ssh a https."])

    kdo = [('git config user.name "Jan Novak"', "svoje jméno"), ('git config user.email "jan@example.com"', "svůj e-mail")]
    k.ted_ty("Od prázdné složky po vlastní remote", [
        "Založ repo <code>projekt</code>, nastav jméno a udělej první commit.",
        "Založ vlastní remote <code>muj-hrad.git</code>, připoj ho a pošli tam commit.",
        "Naklonuj ho jako <code>druhy-pc</code>, udělej tam změnu a v <code>projekt</code> ji stáhni."],
        ["set GIT_AUTHOR_NAME=", "set GIT_AUTHOR_EMAIL=", "set GIT_COMMITTER_NAME=", "set GIT_COMMITTER_EMAIL="],
        [("git init -b main projekt", "nové repo"), ("cd projekt", "vejdi do něj"), *kdo,
         ("echo ahoj> readme.txt", "první soubor"), ("git add readme.txt", "do stage"),
         ('git commit -m "Prvni verze"', "první commit"), ("cd ..", "o složku výš"),
         ("git init --bare -b main muj-hrad.git", "vlastní remote"), ("cd projekt", "zpět do repa"),
         ("git remote add origin ../muj-hrad.git", "adresa"), ("git push -u origin main", "odeslat"),
         ("cd ..", "o složku výš"), ("git clone muj-hrad.git druhy-pc", "druhý počítač"), ("cd druhy-pc", "vejdi"),
         *kdo, ("echo navic>> readme.txt", "změna"), ('git commit -am "Z druheho PC"', "commit"),
         ("git push", "odeslat"), ("cd ..\\projekt", "zpět na první"), ("git pull", "stáhnout")],
        "<code>type readme.txt</code> v <code>projekt</code> ukáže oba řádky.")
    md = ["### Pokračování: vlastní repo na GitHubu", "",
          "Dělej ve složce `projekt`. Na veřejný ani soukromý GitHub nenahrávej firemní data bez svolení.", ""]
    for n, text, prikaz in GITHUB:
        md += [f"**{n}.** {text}", ""] + ([f"```\n{prikaz}\n```", ""] if prikaz else [])
    k.cviceni["dodatek"] = "\n".join(md)


LEKCE = {13: kap13}
