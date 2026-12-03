"""Ukazky pro pohadkove kapitoly 3-5: moznosti merge, prace s vetvemi a tri druhy reset.

Bezi na konci dilny dilu 2 (repo 'pc' po historie()), aby se nezmenily drivejsi otisky.
"""
from dil2_konflikty import tsm

RYCHLOSTI = {"Dopravnik": 300, "Otoc": 95, "Pas": 160, "Zdvih": 130}


def _uprav(d, zprava, **zmeny):
    d.zapis("pc/linka.tsm", tsm(**dict(RYCHLOSTI, **zmeny)))
    d.git("pc", "commit", "-qam", zprava, tise=True)


def moznosti_merge(d):
    d.nadpis("MERGE --NO-FF")
    d.git("pc", "switch", "-c", "receptura")
    _uprav(d, "Receptura: pas 170", Pas=170)
    _uprav(d, "Receptura: otoc 100", Otoc=100, Pas=170)
    d.git("pc", "switch", "main")
    d.git("pc", "merge", "--no-ff", "-m", "Receptura hotova", "receptura")
    d.git("pc", "log", "--oneline", "--graph", "-4")

    d.nadpis("MERGE --FF-ONLY ODMITNE")
    d.git("pc", "switch", "-c", "nouzovy-stop")
    _uprav(d, "Stop: zdvih 110", Otoc=100, Pas=170, Zdvih=110)
    d.git("pc", "switch", "main")
    d.zapis("pc/poznamky.txt", b"denik\r\n")
    d.git("pc", "add", "poznamky.txt", tise=True)
    d.git("pc", "commit", "-qm", "Denik linky", tise=True)
    d.git("pc", "merge", "--ff-only", "nouzovy-stop", smi_selhat=True)
    d.git("pc", "merge", "--no-edit", "nouzovy-stop")
    d.git("pc", "log", "--oneline", "--graph", "-5")


def vetve(d):
    d.nadpis("VETVE: VYPIS, PREJMENOVANI, SMAZANI")
    d.git("pc", "branch")
    d.git("pc", "branch", "-m", "nouzovy-stop", "stop-hotovo")
    d.git("pc", "branch", "-d", "receptura")
    d.git("pc", "switch", "-c", "pokus-filtr")
    _uprav(d, "Pokus: filtr", Otoc=100, Pas=170, Zdvih=110, Dopravnik=310)
    d.git("pc", "switch", "-")
    d.git("pc", "branch", "-d", "pokus-filtr", smi_selhat=True)
    d.git("pc", "branch", "-D", "pokus-filtr")
    d.git("pc", "branch", "-v")

    d.nadpis("CHECKOUT: STARY PRIKAZ NA VSECHNO")
    d.git("pc", "checkout", "-b", "stary-styl")
    d.git("pc", "checkout", "main")
    d.zapis("pc/linka.tsm", tsm(Dopravnik=999))
    d.git("pc", "status", "--short")
    d.git("pc", "checkout", "--", "linka.tsm")
    d.git("pc", "status", "--short")
    d.git("pc", "branch", "-q", "-d", "stary-styl", tise=True)


def tri_resety(d):
    d.nadpis("TRI RESETY")
    for i in (1, 2):
        _uprav(d, f"Pokus {i}", Otoc=100, Pas=170, Zdvih=110, Dopravnik=320 + i)
    d.git("pc", "log", "--oneline", "-3")
    for druh in ("--soft", "--mixed", "--hard"):
        d.git("pc", "reset", druh, "HEAD~1")
        d.git("pc", "status", "--short")
        d.git("pc", "log", "--oneline", "-1")
        if druh != "--hard":
            d.git("pc", "reset", "-q", "--hard", "HEAD@{1}", tise=True)
    d.git("pc", "reflog", "-3")


def rozjeta_linie(d):
    """Krok po kroku: kazdy ma commit navic, ahead/behind, graf pred a po spojeni."""
    from dil2_konflikty import kdo
    d.nadpis("ROZJETA LINIE KROK ZA KROKEM")
    d.git("pc", "push", "-q", tise=True)
    d.git("stroj", "pull", "-q", tise=True)
    d.git("pc", "status", "-sb")
    kdo(d, "Stroj")
    d.zapis("stroj/linka.tsm", tsm(Dopravnik=321, Otoc=100, Pas=170, Zdvih=140))
    d.git("stroj", "commit", "-am", "Stroj: zdvih 140")
    d.git("stroj", "push", "-q")
    kdo(d, "Kancelar")
    d.zapis("pc/poznamky.txt", b"denik: zdvih zkontrolovan\r\n")
    d.git("pc", "commit", "-am", "Kancelar: denik")
    d.git("pc", "status", "-sb")
    d.git("pc", "fetch")
    d.git("pc", "status", "-sb")
    d.git("pc", "status")
    d.git("pc", "log", "--oneline", "--graph", "--all", "-3")
    d.git("pc", "log", "--oneline", "origin/main..main")
    d.git("pc", "log", "--oneline", "main..origin/main")
    d.git("pc", "merge", "--no-edit", "origin/main")
    d.git("pc", "status", "-sb")
    d.git("pc", "log", "--oneline", "--graph", "-4")
    d.git("pc", "push")
    d.git("pc", "status", "-sb")
