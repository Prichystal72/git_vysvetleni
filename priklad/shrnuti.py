"""Shrnuti na konec kazde pohadkove kapitoly: jak si overit, co se deje (status -sb, log --graph, branch -vv).

Vlastni repo 'album' (Pepa), 'hrad.git' (server) a 'franta' (kolega), aby se nemenily otisky ostatnich sekci.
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
    d.git(".", "init", "-q", "-b", "main", "album", tise=True)
    kdo(d, "Pepa")
    d.zapis("album/drak.txt", b"drak: zeleny\r\n")
    d.git("album", "status", "-sb")
    d.git("album", "add", "drak.txt", tise=True)
    d.git("album", "status", "-sb")
    d.git("album", "commit", "-qm", "Prvni drak", tise=True)
    _foto(d, "album", "drak.txt", "drak: zeleny, ma kridla", "Drak dostal kridla")
    _prehled(d, "album", ("show", "--stat", "--oneline", "HEAD"))


def k2(d):
    d.nadpis("SHRNUTI K2")
    d.git(".", "init", "-q", "--bare", "-b", "main", "hrad.git", tise=True)
    d.git("album", "remote", "add", "origin", "../hrad.git", tise=True)
    d.git("album", "push", "-q", "-u", "origin", "main", tise=True)
    d.git("album", "remote", "-v")
    d.git(".", "clone", "-q", "hrad.git", "franta", tise=True)
    kdo(d, "Franta")
    _foto(d, "franta", "hrad.txt", "hrad: na kopci", "Franta: hrad")
    d.git("franta", "push", "-q", tise=True)
    kdo(d, "Pepa")
    d.git("album", "status", "-sb")
    d.git("album", "fetch", "-q", tise=True)
    _prehled(d, "album", ("branch", "-vv"))
    d.git("album", "pull", "-q", tise=True)
    _prehled(d, "album")


def k3(d):
    d.nadpis("SHRNUTI K3")
    d.git("album", "switch", "-q", "-c", "kuchar", tise=True)
    _foto(d, "album", "recept.txt", "polevka: hrachova", "Kuchar: polevka")
    d.git("album", "switch", "-q", "main", tise=True)
    _foto(d, "album", "svatba.txt", "svatba: v sobotu", "Svatba: datum")
    d.git("album", *GRAF)
    d.git("album", "log", "--oneline", "main..kuchar")
    d.git("album", "merge", "-q", "--no-edit", "kuchar", tise=True)
    d.git("album", *GRAF)
    d.git("album", "branch", "--merged")
    d.git("album", "status", "-sb")


def k4(d):
    d.nadpis("SHRNUTI K4")
    d.git("album", "switch", "-q", "-c", "pokus", tise=True)
    _foto(d, "album", "drak.txt", "drak: modry", "Pokus: modry drak")
    d.zapis("album/hrad.txt", b"hrad: rozestaveny\r\n")
    d.git("album", "stash", "-q", tise=True)
    d.git("album", "switch", "-q", "main", tise=True)
    d.git("album", "branch", "-vv")
    d.git("album", "stash", "list")
    d.git("album", *GRAF)
    d.git("album", "switch", "-q", "--detach", "HEAD~2", tise=True)
    d.git("album", "status", "-sb")
    d.git("album", "switch", "-q", "-", tise=True)


def k5(d):
    d.nadpis("SHRNUTI K5")
    _foto(d, "album", "drak.txt", "drak: fialovy", "Omyl: fialovy drak")
    d.git("album", "revert", "--no-edit", "HEAD", tise=True)
    d.git("album", "log", "--oneline", "-3")
    d.git("album", "reset", "-q", "--hard", "HEAD~2", tise=True)
    d.git("album", "reflog", "-3")
    d.git("album", "reset", "-q", "--hard", "HEAD@{1}", tise=True)
    d.git("album", "status", "-sb")
    d.git("album", "diff", "--stat", "HEAD~2", "HEAD")


def k6(d):
    d.nadpis("SHRNUTI K6")
    d.git("album", "cherry-pick", "pokus", tise=True)
    d.git("album", "tag", "hotovo", tise=True)
    d.git("album", "log", "--oneline", "--graph", "--all", "--decorate", "-6")
    d.git("album", "cherry", "-v", "main", "pokus")
    d.git("album", "tag", "-n")
    d.git("album", "ls-remote", "--tags", "origin")
    d.git("album", "status", "-sb")


def prepinace(d):
    """Prakticky: tecka, pomlcka, dve pomlcky, spojene kratke prepinace, ~ a .."""
    d.nadpis("PREPINACE")
    d.zapis("album/pec.txt", b"pec: horka\r\n")
    d.zapis("album/sklep/sud.txt", b"sud: plny\r\n")
    d.git("album", "status", "--short")
    d.git("album", "add", ".")
    d.git("album", "status", "--short")
    d.git("album", "commit", "-q", "-m", "Pec a sud", tise=True)
    d.zapis("album/pec.txt", b"pec: vychladla\r\n")
    d.git("album", "commit", "-am", "Pec vychladla")
    d.git("album", "switch", "pokus")
    d.git("album", "switch", "-")
    d.zapis("album/main", b"soubor jmenem main\r\n")
    d.zapis("album/pec.txt", b"pec: rozbita\r\n")
    d.git("album", "checkout", "main", smi_selhat=True)
    d.git("album", "checkout", "--", "pec.txt")
    d.git("album", "status", "--short")
    (d.koren / "album/main").unlink()
    d.git("album", "log", "--oneline", "-1", "HEAD~1")
    d.git("album", "log", "--oneline", "HEAD~2..HEAD")
    d.git("album", "log", "--oneline", "-n", "1")
    d.git("album", "log", "--oneline", "--max-count=1")


def vse(d):
    for krok in (k1, k2, k3, k4, k5, k6, prepinace):
        krok(d)
