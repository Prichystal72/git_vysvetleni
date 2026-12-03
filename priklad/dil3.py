"""Dil 3: poradek - vykopnout soubor, ignorovat typy a slozky, rozdrtit commity, lokalni vs. vzdalene."""
from dil2_konflikty import kdo, tsm
from dilna import binarni

IGNORE = (b"# typy souboru\r\n*.log\r\n*.bak\r\n*.~*\r\n"
          b"# cela slozka kdekoli\r\nexport/\r\n"
          b"# jen slozka v koreni\r\n/temp/\r\n"
          b"# vyjimka: tenhle log chceme\r\n!dulezity.log\r\n")


def vykopnout(d):
    d.nadpis("ZALOZENI")
    d.git(".", "init", "--bare", "-b", "main", "server.git", tise=True)
    d.git(".", "init", "-b", "main", "pc", tise=True)
    kdo(d, "Kancelar")
    for jmeno, data in [("linka.pro", binarni(601, 60000)), ("linka.tsm", tsm()),
                        ("linka.bak", binarni(602, 3000)), (".gitattributes", b"* -text\r\n")]:
        d.zapis(f"pc/{jmeno}", data)
    d.git("pc", "add", ".", tise=True)
    d.git("pc", "commit", "-qm", "Zaklad (omylem i zaloha .bak)", tise=True)
    d.git("pc", "ls-files")

    d.nadpis("VYKOPNOUT: git rm --cached")
    d.git("pc", "rm", "--cached", "linka.bak")
    d.git("pc", "status", "--short")
    d.vypis_slozku("pc")
    d.zapis("pc/.gitignore", IGNORE)
    d.git("pc", "add", ".gitignore")
    d.git("pc", "commit", "-qm", "linka.bak uz nesledovat")
    d.git("pc", "ls-files")
    d.git("pc", "log", "--oneline", "--", "linka.bak")

    d.nadpis("SMAZAT UPLNE: git rm")
    d.zapis("pc/stary_test.tsm", b"<test/>\r\n")
    d.git("pc", "add", "stary_test.tsm", tise=True)
    d.git("pc", "commit", "-qm", "Testovaci soubor", tise=True)
    d.git("pc", "rm", "stary_test.tsm")
    d.git("pc", "commit", "-qm", "Test smazan", tise=True)
    d.git("pc", "show", "HEAD~1:stary_test.tsm")


def ignorovani(d):
    d.nadpis("PRAVIDLA IGNOROVANI")
    for jmeno in ("chyby.log", "dulezity.log", "linka.pro.~1", "export/osa.csv", "data/export/osa.csv",
                  "temp/x.tmp", "knihovny/temp/y.tmp"):
        d.zapis(f"pc/{jmeno}", b"x\r\n")
    d.text("pc> type .gitignore")
    d.text(IGNORE.decode("ascii").replace("\r", "").rstrip())
    d.git("pc", "status", "--short", "--ignored", "-uall")
    d.git("pc", "check-ignore", "-v", "chyby.log", "data/export/osa.csv", "temp/x.tmp",
          smi_selhat=True)
    d.git("pc", "check-ignore", "-v", "--non-matching", "knihovny/temp/y.tmp", "dulezity.log",
          smi_selhat=True)
    d.git("pc", "add", ".", tise=True)
    d.git("pc", "commit", "-qm", "Dulezity log", tise=True)
    d.git("pc", "clean", "-fdqX", tise=True)


def rozdrtit(d):
    d.nadpis("ROZDRTIT: merge --squash")
    d.git("pc", "switch", "-c", "ladeni", "-q")
    for i, rychlost in enumerate((210, 220, 215, 218)):
        d.zapis("pc/linka.tsm", tsm(Dopravnik=rychlost))
        d.git("pc", "commit", "-qam", f"ladeni {i + 1}", tise=True)
    d.git("pc", "log", "--oneline", "main..ladeni")
    d.git("pc", "switch", "-q", "main")
    d.git("pc", "merge", "--squash", "ladeni")
    d.git("pc", "commit", "-qm", "Dopravnik doladen na 218")
    d.git("pc", "log", "--oneline", "-3")
    d.git("pc", "branch", "-D", "ladeni")

    d.nadpis("ROZDRTIT VLASTNI COMMITY: reset --soft")
    for i, rychlost in enumerate((100, 105, 110)):
        d.zapis("pc/linka.tsm", tsm(Dopravnik=218, Zdvih=rychlost + 5))
        d.git("pc", "commit", "-qam", f"zdvih pokus {i + 1}", tise=True)
    d.git("pc", "log", "--oneline", "-4")
    d.git("pc", "reset", "--soft", "HEAD~3")
    d.git("pc", "status", "--short")
    d.git("pc", "commit", "-qm", "Zdvih 115")
    d.git("pc", "log", "--oneline", "-2")


def vzdalene(d):
    d.nadpis("LOKALNI A VZDALENE")
    d.git("pc", "remote", "-v")
    d.git("pc", "remote", "add", "origin", "../server.git")
    d.git("pc", "remote", "-v")
    d.git("pc", "branch", "-a")
    d.git("pc", "push", "-u", "origin", "main")
    d.git("pc", "branch", "-a", "-vv")
    d.git(".", "clone", "-q", "server.git", "stroj", tise=True)
    kdo(d, "Stroj")
    d.zapis("stroj/linka.tsm", tsm(Dopravnik=218, Zdvih=115, Pas=170))
    d.git("stroj", "commit", "-qam", "Stroj: pas 170", tise=True)
    d.git("stroj", "push", "-q", tise=True)
    kdo(d, "Kancelar")
    d.git("pc", "status", "-sb")
    d.git("pc", "fetch")
    d.git("pc", "status", "-sb")
    d.git("pc", "log", "--oneline", "main..origin/main")
    d.git("pc", "merge", "--ff-only", "origin/main")
    d.git("pc", "switch", "-c", "pokus", "-q", tise=True)
    d.git("pc", "push", "-u", "origin", "pokus")
    d.git("pc", "ls-remote", "--heads", "origin")
    d.git("pc", "push", "origin", "--delete", "pokus")
    d.git("pc", "switch", "-q", "main", tise=True)
    d.git("pc", "branch", "-a", "-vv")
