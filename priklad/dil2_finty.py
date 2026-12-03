"""Dil 2: finty - prenos mezi vetvemi, rebase, stitky, oprava commitu, uklid, hledani v historii."""
from dil2_konflikty import kdo, tsm
from dilna import binarni, upraveny

KONEC_RYCHLOSTI = {"Dopravnik": 260, "Zdvih": 120}


def _commit(d, soubor, data, zprava):
    d.zapis(f"pc/{soubor}", data)
    d.git("pc", "add", soubor, tise=True)
    return d.git("pc", "commit", "-qm", zprava, tise=True)


def _sha(d, co):
    return d.git("pc", "rev-parse", "--short", co, tise=True)


def cherry_pick(d):
    d.nadpis("CHERRY-PICK: JEDEN COMMIT DO JINE VETVE")
    kdo(d, "Kancelar")
    d.git("pc", "switch", "-c", "zkouska")
    _commit(d, "linka.tsm", tsm(**dict(KONEC_RYCHLOSTI, Dopravnik=300)), "Zkouska: dopravnik 300")
    _commit(d, "knihovny/Snimac.lib", binarni(401, 7000), "Oprava: knihovna snimace")
    pro = (d.koren / "pc" / "linka.pro").read_bytes()
    _commit(d, "linka.pro", upraveny(pro, 402), "Zkouska: novy filtr")
    oprava = _sha(d, "HEAD~1")
    d.git("pc", "switch", "main")
    d.git("pc", "log", "--oneline", "main..zkouska")
    d.git("pc", "cherry-pick", oprava)
    d.git("pc", "log", "--oneline", "-2")
    d.git("pc", "log", "--oneline", "-3", "zkouska")

    d.nadpis("JEN JEDEN SOUBOR Z JINE VETVE")
    d.git("pc", "diff", "--stat", "main", "zkouska")
    d.git("pc", "restore", "--source=zkouska", "--", "linka.tsm")
    d.git("pc", "status", "--short")
    d.git("pc", "diff", "linka.tsm")
    d.git("pc", "commit", "-qam", "Ze zkousky prevzata rychlost 300")
    d.git("pc", "push", "-q")


def rebase(d):
    d.nadpis("PULL --REBASE: LINIE BEZ ODBOCKY")
    kdo(d, "Stroj")
    d.git("stroj", "pull", "-q", tise=True)
    d.zapis("stroj/linka.tsm", tsm(**dict(KONEC_RYCHLOSTI, Dopravnik=300, Otoc=95)))
    d.git("stroj", "commit", "-qam", "Stroj: otoc 95", tise=True)
    d.git("stroj", "push", "-q", tise=True)
    kdo(d, "Kancelar")
    d.zapis("pc/linka.tsm", tsm(**dict(KONEC_RYCHLOSTI, Dopravnik=300, Pas=160)))
    d.git("pc", "commit", "-qam", "Kancelar: pas 160", tise=True)
    d.git("pc", "fetch", "-q")
    d.git("pc", "log", "--oneline", "--graph", "--all", "-4")
    d.git("pc", "pull", "--rebase")
    d.git("pc", "log", "--oneline", "--graph", "--all", "-3")
    d.git("pc", "push", "-q")


def stitky(d):
    d.nadpis("STITEK: CO PUSH NEPOSLE")
    d.git("pc", "tag", "-a", "stroj-2026-12-03", "-m", "Nahrano do stroje")
    d.git("pc", "push")
    d.git("pc", "ls-remote", "--tags", "origin")
    d.git("pc", "push", "origin", "stroj-2026-12-03")
    d.git("pc", "ls-remote", "--tags", "origin")


def amend(d):
    d.nadpis("AMEND: OPRAVA POSLEDNIHO COMMITU")
    d.zapis("pc/linka.tsm", tsm(**dict(KONEC_RYCHLOSTI, Dopravnik=300, Otoc=95, Pas=160, Zdvih=130)))
    d.git("pc", "commit", "-am", "Zdvih 130 a nova knihovna")
    d.git("pc", "status", "-sb")
    d.zapis("pc/knihovny/Zdvih.lib", binarni(501, 5000))
    d.git("pc", "add", "knihovny/Zdvih.lib")
    d.git("pc", "commit", "--amend", "--no-edit")
    d.git("pc", "show", "--stat", "--format=%h %s", "HEAD")
    d.git("pc", "push", "-q")


def uklid(d):
    d.nadpis("OMYLEM V KRABICI A UKLID")
    d.zapis("pc/linka_kopie.pro", (d.koren / "pc" / "linka.pro").read_bytes())
    d.zapis("pc/poznamky.txt", b"zkusit rampu 0.5 s\r\n")
    d.zapis("pc/linka.log", b"log\r\n")
    d.git("pc", "add", ".")
    d.git("pc", "status", "--short")
    d.git("pc", "restore", "--staged", "linka_kopie.pro", "poznamky.txt")
    d.git("pc", "status", "--short", "--ignored")
    d.git("pc", "clean", "-n")
    d.git("pc", "clean", "-f")
    d.git("pc", "status", "--short", "--ignored")


def stash_u(d):
    d.nadpis("STASH NEBERE NOVE SOUBORY")
    d.zapis("pc/linka.tsm", tsm(Dopravnik=999))
    d.zapis("pc/poznamky.txt", b"rozdelano\r\n")
    d.git("pc", "stash")
    d.git("pc", "status", "--short")
    d.git("pc", "stash", "pop", "-q")
    d.git("pc", "stash", "-u")
    d.git("pc", "status", "--short")
    d.git("pc", "stash", "pop", "-q")
    d.git("pc", "status", "--short")
    d.git("pc", "restore", "linka.tsm", tise=True)
    (d.koren / "pc" / "poznamky.txt").unlink()


def historie(d):
    d.nadpis("KDO, KDY A PROC")
    d.git("pc", "log", "--format=%h %an  %s", "--", "linka.pro")
    d.git("pc", "blame", "--date=short", "-L", "3,5", "linka.tsm")
    d.git("pc", "log", "--oneline", "-S", "<Velo>260</Velo>")
