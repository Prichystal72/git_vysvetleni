"""Shrnuti na konec kazde pohadkove kapitoly: jak si overit, co se deje (status -sb, log --graph, branch -vv).

Jmena jako v pohadce (pc, server.git, stroj), ale ve vlastni podslozce, aby se nemenily otisky ostatnich sekci.
--decorate je nutne: bez terminalu git jmena vetvi v logu nevypise.
"""
from dil2_konflikty import kdo

GRAF = ("log", "--oneline", "--graph", "--all", "--decorate")


def _foto(d, repo, soubor, obsah, zprava):
    d.zapis(f"{repo}/{soubor}", obsah.encode("ascii") + b"\r\n")
    d.git(repo, "add", soubor, tise=True)
    d.git(repo, "commit", "-qm", zprava, tise=True)


def _prehled(d, repo, *navic):
    d.git(repo, "status", "-sb")
    d.git(repo, *GRAF)
    for prikaz in navic:
        d.git(repo, *prikaz)


def k1(d):
    d.nadpis("SHRNUTI K1")
    d.git(".", "init", "-q", "-b", "main", "pc", tise=True)
    kdo(d, "Pepa")
    d.zapis("pc/linka.tsm", b"dopravnik = 300\r\n")
    d.git("pc", "status", "-sb")
    d.git("pc", "add", "linka.tsm", tise=True)
    d.git("pc", "status", "-sb")
    d.git("pc", "commit", "-qm", "Prvni verze linky", tise=True)
    _foto(d, "pc", "linka.tsm", "dopravnik = 350", "Dopravnik 350")
    _prehled(d, "pc", ("show", "--stat", "--oneline", "HEAD"))


def k2(d):
    d.nadpis("SHRNUTI K2")
    d.git(".", "init", "-q", "--bare", "-b", "main", "server.git", tise=True)
    d.git("pc", "remote", "add", "origin", "../server.git", tise=True)
    d.git("pc", "push", "-q", "-u", "origin", "main", tise=True)
    d.git("pc", "remote", "-v")
    d.git(".", "clone", "-q", "server.git", "stroj", tise=True)
    kdo(d, "Franta")
    _foto(d, "stroj", "poznamky.txt", "1. zapni hlavni vypinac", "Franta: navod")
    d.git("stroj", "push", "-q", tise=True)
    kdo(d, "Pepa")
    d.git("pc", "status", "-sb")
    d.git("pc", "fetch", "-q", tise=True)
    _prehled(d, "pc", ("branch", "-vv"))
    d.git("pc", "pull", "-q", tise=True)
    _prehled(d, "pc")


def k3(d):
    d.nadpis("SHRNUTI K3")
    d.git("pc", "switch", "-q", "-c", "zkouska", tise=True)
    _foto(d, "pc", "filtr.txt", "filtr = 20 ms", "Zkouska: filtr 20")
    d.git("pc", "switch", "-q", "main", tise=True)
    _foto(d, "pc", "obsluha.txt", "obsluha: dva lide", "Navod pro obsluhu")
    d.git("pc", *GRAF)
    d.git("pc", "log", "--oneline", "main..zkouska")
    d.git("pc", "merge", "-q", "--no-edit", "zkouska", tise=True)
    d.git("pc", *GRAF)
    d.git("pc", "branch", "--merged")
    d.git("pc", "status", "-sb")


def k4(d):
    d.nadpis("SHRNUTI K4")
    d.git("pc", "switch", "-q", "-c", "pokus", tise=True)
    _foto(d, "pc", "linka.tsm", "dopravnik = 400", "Pokus: dopravnik 400")
    d.zapis("pc/poznamky.txt", b"rozepsany navod\r\n")
    d.git("pc", "stash", "-q", tise=True)
    d.git("pc", "switch", "-q", "main", tise=True)
    d.git("pc", "branch", "-vv")
    d.git("pc", "stash", "list")
    d.git("pc", *GRAF)
    d.git("pc", "switch", "-q", "--detach", "HEAD~2", tise=True)
    d.git("pc", "status", "-sb")
    d.git("pc", "switch", "-q", "-", tise=True)


def k5(d):
    d.nadpis("SHRNUTI K5")
    _foto(d, "pc", "linka.tsm", "dopravnik = 999", "Omyl: dopravnik 999")
    d.git("pc", "revert", "--no-edit", "HEAD", tise=True)
    d.git("pc", "log", "--oneline", "-3")
    d.git("pc", "reset", "-q", "--hard", "HEAD~2", tise=True)
    d.git("pc", "reflog", "-3")
    d.git("pc", "reset", "-q", "--hard", "HEAD@{1}", tise=True)
    d.git("pc", "status", "-sb")
    d.git("pc", "diff", "--stat", "HEAD~2", "HEAD")


def k6(d):
    d.nadpis("SHRNUTI K6")
    d.git("pc", "cherry-pick", "pokus", tise=True)
    d.git("pc", "tag", "nahrano", tise=True)
    d.git("pc", "log", "--oneline", "--graph", "--all", "--decorate", "-6")
    d.git("pc", "cherry", "-v", "main", "pokus")
    d.git("pc", "tag", "-n")
    d.git("pc", "ls-remote", "--tags", "origin")
    d.git("pc", "status", "-sb")


def prepinace(d):
    """Prakticky: tecka, pomlcka, dve pomlcky, spojene kratke prepinace, ~ a .."""
    d.nadpis("PREPINACE")
    d.zapis("pc/pas.txt", b"pas = 160\r\n")
    d.zapis("pc/knihovny/Pohony.txt", b"pohon = 1\r\n")
    d.git("pc", "status", "--short")
    d.git("pc", "add", ".")
    d.git("pc", "status", "--short")
    d.git("pc", "commit", "-q", "-m", "Pas a knihovna", tise=True)
    d.zapis("pc/pas.txt", b"pas = 170\r\n")
    d.git("pc", "commit", "-am", "Pas 170")
    d.git("pc", "switch", "pokus")
    d.git("pc", "switch", "-")
    d.zapis("pc/main", b"soubor jmenem main\r\n")
    d.zapis("pc/pas.txt", b"pas = 999\r\n")
    d.git("pc", "checkout", "main", smi_selhat=True)
    d.git("pc", "checkout", "--", "pas.txt")
    d.git("pc", "status", "--short")
    (d.koren / "pc/main").unlink()
    d.git("pc", "log", "--oneline", "-1", "HEAD~1")
    d.git("pc", "log", "--oneline", "HEAD~2..HEAD")
    d.git("pc", "log", "--oneline", "-n", "1")
    d.git("pc", "log", "--oneline", "--max-count=1")


def vse(d):
    koren = d.koren / "shrnuti"
    koren.mkdir()
    puvodni, d.koren = d.koren, koren
    for krok in (k1, k2, k3, k4, k5, k6, prepinace):
        krok(d)
    d.koren = puvodni
