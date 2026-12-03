"""Dil 2: konflikty textu i binarek a jak jim predejit. Kancelar = 'pc', technik na stroji = 'stroj'."""
import subprocess

from dilna import binarni, upraveny

GITATTRIBUTES = b"* -text\r\n*.pro binary\r\n*.lib binary\r\n"
RYCHLOSTI = {"Dopravnik": 200, "Otoc": 90, "Pas": 150, "Zdvih": 100}


def tsm(**zmeny):
    """linka.tsm (XML, text): osy jsou od sebe oddelene, aby sly zmeny na ruznych osach spojit."""
    radky = ['<?xml version="1.0"?>', "<TcSmProject>"]
    for osa, rychlost in dict(RYCHLOSTI, **zmeny).items():
        radky += [f'  <Axis Name="{osa}">', f'    <Velo>{rychlost}</Velo>', "  </Axis>"]
    radky.append("</TcSmProject>")
    return ("\r\n".join(radky) + "\r\n").encode("ascii")


def kdo(d, jmeno):
    for klic in ("GIT_AUTHOR_NAME", "GIT_COMMITTER_NAME"):
        d.env[klic] = jmeno


def typ(d, slozka, soubor):
    d.text(f"{slozka}> type {soubor}")
    d.text((d.koren / slozka / soubor).read_bytes().decode("ascii").replace("\r", "").rstrip())


def zaklad(d):
    d.nadpis("ZALOZENI")
    d.git(".", "init", "--bare", "-b", "main", "server.git", tise=True)
    d.git(".", "init", "-b", "main", "pc", tise=True)
    for jmeno, data in [("linka.pro", binarni(101, 60000)), ("linka.tsm", tsm()),
                        ("knihovny/Pohony.lib", binarni(102, 12000)),
                        (".gitignore", b"*.log\r\n*.bak\r\n"), (".gitattributes", GITATTRIBUTES)]:
        d.zapis(f"pc/{jmeno}", data)
    kdo(d, "Kancelar")
    d.git("pc", "add", ".", tise=True)
    d.git("pc", "commit", "-m", "Zaklad linky", tise=True)
    d.git("pc", "remote", "add", "origin", "../server.git", tise=True)
    d.git("pc", "push", "-u", "origin", "main", tise=True)
    d.git(".", "clone", "server.git", "stroj", tise=True)
    d.git("pc", "log", "--oneline")


def text_bez_konfliktu(d):
    d.nadpis("TEXT: RUZNE RADKY SE SPOJI SAMY")
    kdo(d, "Stroj")
    d.zapis("stroj/linka.tsm", tsm(Zdvih=120))
    d.git("stroj", "commit", "-am", "Stroj: zdvih 120")
    d.git("stroj", "push", "-q")
    kdo(d, "Kancelar")
    d.zapis("pc/linka.tsm", tsm(Dopravnik=250))
    d.git("pc", "commit", "-am", "Kancelar: dopravnik 250")
    d.git("pc", "pull", "--no-rebase")
    typ(d, "pc", "linka.tsm")
    d.git("pc", "push", "-q")


def text_konflikt(d):
    d.nadpis("TEXT: STEJNY RADEK = KONFLIKT")
    kdo(d, "Stroj")
    d.git("stroj", "pull", "-q", tise=True)
    d.zapis("stroj/linka.tsm", tsm(Dopravnik=260, Zdvih=120))
    d.git("stroj", "commit", "-am", "Stroj: dopravnik 260")
    d.git("stroj", "push", "-q")
    kdo(d, "Kancelar")
    d.zapis("pc/linka.tsm", tsm(Dopravnik=240, Zdvih=120))
    d.git("pc", "commit", "-am", "Kancelar: dopravnik 240")
    d.git("pc", "pull", "--no-rebase", smi_selhat=True)
    d.git("pc", "status", "--short")
    typ(d, "pc", "linka.tsm")
    d.git("pc", "ls-files", "-u")
    d.text("(v editoru smazany znacky <<<<<<< ======= >>>>>>> a ponechano 260)")
    d.zapis("pc/linka.tsm", tsm(Dopravnik=260, Zdvih=120))
    d.git("pc", "add", "linka.tsm")
    d.git("pc", "ls-files", "-u")
    d.git("pc", "commit", "--no-edit")
    d.git("pc", "log", "--oneline", "--graph", "-4")
    d.git("pc", "push", "-q")


def _vytahni(d, stupen, jmeno):
    """Jako 'git show :N:linka.pro > jmeno' v cmd: bajty bez prevodu."""
    r = subprocess.run(["git", "show", f":{stupen}:linka.pro"], cwd=d.koren / "pc", env=d.env,
                       capture_output=True, check=True)
    d.zapis(f"pc/{jmeno}", r.stdout)
    d.text(f"pc> git show :{stupen}:linka.pro > {jmeno}")


def binarni_konflikt(d):
    d.nadpis("BINARKA: KONFLIKT A TRI VERZE")
    pro = (d.koren / "pc" / "linka.pro").read_bytes()
    kdo(d, "Stroj")
    d.git("stroj", "pull", "-q", tise=True)
    d.zapis("stroj/linka.pro", upraveny(pro, 201))
    d.git("stroj", "commit", "-am", "Stroj: nouzovy stop")
    d.git("stroj", "push", "-q")
    kdo(d, "Kancelar")
    d.zapis("pc/linka.pro", upraveny(pro, 202))
    d.git("pc", "commit", "-am", "Kancelar: receptura")
    d.git("pc", "pull", "--no-rebase", smi_selhat=True)
    d.git("pc", "ls-files", "-u")
    d.git("pc", "hash-object", "linka.pro")
    for stupen, jmeno in [(1, "linka_ZAKLAD.pro"), (2, "linka_MOJE.pro"), (3, "linka_STROJ.pro")]:
        _vytahni(d, stupen, jmeno)
    d.vypis_slozku("pc")

    d.nadpis("BINARKA: ABORT")
    d.git("pc", "merge", "--abort")
    d.git("pc", "status", "--short")
    for jmeno in ("linka_ZAKLAD.pro", "linka_MOJE.pro", "linka_STROJ.pro"):
        (d.koren / "pc" / jmeno).unlink()

    d.nadpis("BINARKA: VYBRAT A DODELAT")
    d.git("pc", "pull", "--no-rebase", "-q", tise=True, smi_selhat=True)
    d.git("pc", "checkout", "--theirs", "linka.pro")
    d.git("pc", "hash-object", "linka.pro")
    d.text("(v PLC Control do verze ze stroje znovu doplnena receptura)")
    d.zapis("pc/linka.pro", upraveny((d.koren / "pc" / "linka.pro").read_bytes(), 202))
    d.git("pc", "add", "linka.pro")
    d.git("pc", "commit", "-m", "Spojeno: nouzovy stop + receptura")
    d.git("pc", "push", "-q")


def prevence(d):
    d.nadpis("PREVENCE: NEZ SAHNES NA .pro")
    kdo(d, "Stroj")
    d.git("stroj", "pull", "-q", tise=True)
    d.zapis("stroj/linka.pro", upraveny((d.koren / "stroj" / "linka.pro").read_bytes(), 301))
    d.git("stroj", "commit", "-am", "Stroj: cas filtru")
    d.git("stroj", "push", "-q")
    kdo(d, "Kancelar")
    d.git("pc", "fetch", "-q")
    d.git("pc", "status", "-sb")
    d.git("pc", "log", "--oneline", "HEAD..origin/main", "--", "linka.pro")
    d.git("pc", "pull", "--ff-only")
