"""Scenare nad cvicnym projektem linky. Poradi volani urcuje vytvor_priklad.py."""
import hashlib
import shutil
import zlib

import fyzicky
from dilna import binarni, tsm, upraveny

GITIGNORE = b"*.log\r\n*.bak\r\n"
GITATTRIBUTES = b"# zadne prevody koncu radku: co se ulozi, to se bajt po bajtu vrati\r\n* -text\r\n" \
                b"*.pro binary\r\n*.lib binary\r\n*.ri binary\r\n*.ci binary\r\n"


def zaklad(d):
    """init, status, add, commit a tri verze projektu. Vraci seznam (sha, otisky slozky)."""
    d.nadpis("ZALOZENI")
    d.git(".", "init", "--bare", "-b", "main", "server.git", tise=True)
    d.git(".", "init", "-b", "main", "pc")
    d.git("pc", "config", "core.autocrlf", "false", tise=True)
    pro = binarni(1, 60000)
    ri, ci = binarni(2, 9000), binarni(3, 5000)
    lib = binarni(4, 12000)
    for jmeno, data in [("linka.pro", pro), ("linka.tsm", tsm(200)), ("linkaPlc800.ri", ri),
                        ("linkaPlc800.ci", ci), ("knihovny/Pohony.lib", lib),
                        (".gitignore", GITIGNORE), (".gitattributes", GITATTRIBUTES),
                        ("linka.log", b"log z prekladu\r\n")]:
        d.zapis(f"pc/{jmeno}", data)
    d.git("pc", "status", "--ignored")
    d.git("pc", "add", ".")
    d.git("pc", "status")
    d.git("pc", "commit", "-m", "Prvni verze linky")
    commity = [_stav(d)]

    d.nadpis("DRUHA VERZE")
    pro = upraveny(pro, 11)
    d.zapis("pc/linka.pro", pro)
    d.zapis("pc/linkaPlc800.ri", upraveny(ri, 12))
    d.zapis("pc/linkaPlc800.ci", upraveny(ci, 13))
    d.zapis("pc/linka.tsm", tsm(250))
    d.git("pc", "status", "--short")
    d.git("pc", "diff", "--stat")
    d.git("pc", "diff", "linka.tsm", "linka.pro")
    d.git("pc", "add", ".")
    d.git("pc", "commit", "-m", "Zrychlen dopravnik na 250")
    commity.append(_stav(d))

    d.nadpis("TRETI VERZE")
    d.zapis("pc/linka.pro", upraveny(pro, 21))
    d.zapis("pc/linka.tsm", tsm(250, snimac=True))
    d.zapis("pc/knihovny/Snimac.lib", binarni(22, 7000))
    d.git("pc", "add", ".")
    d.git("pc", "commit", "-m", "Pridan snimac a jeho knihovna")
    commity.append(_stav(d))
    d.git("pc", "log", "--oneline", "--decorate")
    d.git("pc", "show", "--stat", "--format=%h %an %ad%n%s", "--date=iso", "HEAD")
    return commity


def _stav(d):
    return d.git("pc", "rev-parse", "HEAD", tise=True), d.otisky("pc")


def uvnitr_git(d):
    d.nadpis("UVNITR .git")
    g = d.koren / "pc" / ".git"
    d.text("pc> ls -1F .git")
    for c in sorted(g.iterdir(), key=lambda c: c.name):  # poradi jako ls v LC_ALL=C
        d.text("  " + c.name + ("/" if c.is_dir() else ""))
    objekty = sorted(c.relative_to(g).as_posix() for c in (g / "objects").rglob("*") if c.is_file())
    d.text(f"pc> find .git/objects -type f   # {len(objekty)} souborů, tady prvních 8")
    d.text("\n".join("  " + o for o in objekty[:8]))
    for jmeno in ("HEAD", "refs/heads/main", "config"):
        d.text(f"pc> cat .git/{jmeno}")
        d.text((g / jmeno).read_text(encoding="utf-8").rstrip())
    d.text("pc> cat .git/logs/HEAD")
    d.text((g / "logs" / "HEAD").read_text(encoding="utf-8").rstrip())
    d.git("pc", "cat-file", "-t", "HEAD")
    d.git("pc", "cat-file", "-p", "HEAD")
    d.git("pc", "cat-file", "-p", "HEAD^{tree}")
    d.git("pc", "cat-file", "-p", "HEAD:knihovny")
    d.git("pc", "ls-files", "--stage")
    _rozbal_blob(d, g)
    fyzicky.volne_objekty(d, g)
    d.nadpis("BALENI")
    d.git("pc", "count-objects", "-v")
    d.git("pc", "gc", "--quiet")
    d.git("pc", "count-objects", "-v")
    d.text("pc> find .git/objects/pack -type f -printf '%s B  %f\\n'")
    d.text("\n".join(f"  {c.name}  {c.stat().st_size} B" for c in sorted((g / "objects" / "pack").iterdir())))
    d.text("pc> cat .git/packed-refs")
    d.text((g / "packed-refs").read_text(encoding="utf-8").rstrip())
    d.git("pc", "fsck", "--full")
    fyzicky.v_baliku(d, g)


def _rozbal_blob(d, g):
    """Ukaze, ze soubor v objects je jen 'blob <delka>\\0<obsah>' a jmeno je jeho SHA-1."""
    sha = d.git("pc", "rev-parse", "HEAD:linka.tsm", tise=True)
    soubor = g / "objects" / sha[:2] / sha[2:]
    surovy = zlib.decompress(soubor.read_bytes())
    d.text(f"RUCNE: objects/{sha[:2]}/{sha[2:]}  na disku {soubor.stat().st_size} B")
    d.text(f"po rozbaleni zlib ({len(surovy)} B): {surovy[:60]!r} ...")
    d.text(f"SHA-1 rozbalenych dat: {hashlib.sha1(surovy).hexdigest()}")
    d.git("pc", "hash-object", "linka.tsm")


def server_a_stroj(d):
    d.nadpis("SERVER A STROJ")
    d.git("pc", "remote", "add", "origin", "../server.git")
    d.git("pc", "tag", "-a", "stroj-2026-03-14", "-m", "Nahrano do stroje")
    d.git("pc", "push", "-u", "origin", "main", "--tags")
    d.git(".", "clone", "server.git", "stroj")
    d.git("stroj", "log", "--oneline", "--decorate")
    d.vypis_slozku("stroj")
    d.git("stroj", "status")
    # uprava primo na stroji
    pro = (d.koren / "stroj" / "linka.pro").read_bytes()
    d.zapis("stroj/linka.pro", upraveny(pro, 31))
    d.git("stroj", "status", "--short")
    d.git("stroj", "commit", "-am", "Na stroji: upraven cas filtru snimace")
    d.git("stroj", "status", "-sb")
    d.git("stroj", "push")
    d.git("pc", "fetch")
    d.git("pc", "status")
    d.git("pc", "pull", "--ff-only")


def navrat_v_case(d, commity):
    d.nadpis("NAVRAT NA STARY COMMIT")
    prvni, otisky_prvni = commity[0]
    d.zapis("pc/linka.log", b"dnesni log\r\n")
    d.zapis("pc/moje_poznamka.txt", b"nesledovany soubor\r\n")
    d.vypis_slozku("pc")
    d.git("pc", "switch", "--detach", prvni[:7])
    d.vypis_slozku("pc")
    d.git("pc", "status", "--ignored")
    d.git("pc", "switch", "main")
    (d.koren / "pc" / "moje_poznamka.txt").unlink()

    d.nadpis("ROZDELANA PRACE PRI PREPNUTI")
    puvodni = (d.koren / "pc" / "linka.pro").read_bytes()
    d.zapis("pc/linka.pro", upraveny(puvodni, 41))
    d.git("pc", "switch", "--detach", prvni[:7], smi_selhat=True)
    d.git("pc", "stash", "push", "-m", "rozdelane")
    d.git("pc", "stash", "list")
    d.git("pc", "status", "--short")
    d.git("pc", "stash", "pop")
    d.git("pc", "restore", "linka.pro")

    d.nadpis("DUKAZ: KAZDY COMMIT BAJT PO BAJTU")
    d.git(".", "clone", "-c", "core.autocrlf=true", "server.git", "kontrola", tise=True)
    for sha, otisky in commity:
        d.git("kontrola", "switch", "--detach", sha, tise=True)
        ted = d.otisky("kontrola")
        ocekavane = {j: o for j, o in otisky.items() if not j.endswith(".log")}
        shoda = sum(ted.get(j) == o for j, o in ocekavane.items())
        d.text(f"commit {sha[:7]}: ulozeno {len(ocekavane)} souboru, obnoveno {len(ted)}, "
               f"shodnych SHA-256 {shoda} -> {'SHODA' if ted == ocekavane else 'ROZDIL'}")
    d.git("pc", "ls-tree", "-r", "-l", prvni[:7])
    d.git("pc", "worktree", "add", "--detach", "../linka_stara", "stroj-2026-03-14")
    d.git("pc", "worktree", "list")
    d.vypis_slozku("linka_stara")
    d.git("linka_stara", "status")
    d.git("pc", "worktree", "remove", "../linka_stara")
    _poskozeny_objekt(d)


def _poskozeny_objekt(d):
    """Zmeni jeden bajt v ulozenem objektu: git to pozna."""
    d.nadpis("POSKOZENI REPA SE POZNA")
    shutil.copytree(d.koren / "kontrola", d.koren / "poskozene")
    d.git("poskozene", "switch", "main", tise=True)
    sha = d.git("poskozene", "rev-parse", "HEAD:linka.tsm", tise=True)
    d.zapis("poskozene/.git/objects/pack/POZNAMKA", b"")
    pack = next((d.koren / "poskozene" / ".git" / "objects").rglob(sha[2:]), None)
    if pack is None:
        balik = next((d.koren / "poskozene" / ".git" / "objects" / "pack").glob("*.pack"))
    else:
        balik = pack
    data = bytearray(balik.read_bytes())
    data[len(data) // 2] ^= 0xFF
    balik.chmod(0o666)
    balik.write_bytes(data)
    d.text("(v jednom souboru v .git/objects otocen jeden bajt)")
    vystup = d.git("poskozene", "fsck", "--full", tise=True, smi_selhat=True)
    d.text("poskozene> git fsck --full")
    d.text("\n".join(vystup.splitlines()[:5]))


def poruseni_linie(d):
    d.nadpis("DVE VERZE: PUSH ODMITNUT A BINARNI KONFLIKT")
    pro = (d.koren / "pc" / "linka.pro").read_bytes()
    d.git("stroj", "pull", "--ff-only", tise=True)
    d.zapis("stroj/linka.pro", upraveny(pro, 51))
    d.git("stroj", "commit", "-am", "Na stroji: opraven nouzovy stop")
    d.git("stroj", "push", "-q")
    d.zapis("pc/linka.pro", upraveny(pro, 52))
    d.git("pc", "commit", "-am", "V kancelari: nova receptura")
    d.git("pc", "push", smi_selhat=True)
    d.git("pc", "pull", "--no-rebase", smi_selhat=True)
    d.git("pc", "status")
    d.git("pc", "merge", "--abort")

    d.nadpis("SILOU (force) - NIKDY")
    shutil.copytree(d.koren / "server.git", d.koren / "server_pokus.git")
    d.git("server_pokus.git", "log", "--oneline", "-3", "main")
    d.git("pc", "push", "--force", "../server_pokus.git", "main")
    d.git("server_pokus.git", "log", "--oneline", "-3", "main")

    d.nadpis("SPRAVNE: VYBRAT, DOPLNIT, SPOJIT")
    d.git("pc", "pull", "--no-rebase", smi_selhat=True)
    d.git("pc", "checkout", "--theirs", "linka.pro")
    d.text("(v PLC Control rucne doplnena receptura do verze ze stroje)")
    stroj = (d.koren / "pc" / "linka.pro").read_bytes()
    d.zapis("pc/linka.pro", upraveny(stroj, 52))
    d.git("pc", "add", "linka.pro")
    d.git("pc", "commit", "-m", "Spojeno: nouzovy stop + receptura")
    d.git("pc", "push")
    d.git("pc", "log", "--oneline", "--graph", "-4")

    d.nadpis("VETEV")
    d.git("pc", "switch", "-c", "zkouska-rychlost")
    d.zapis("pc/linka.tsm", tsm(300, snimac=True))
    d.git("pc", "commit", "-am", "Zkouska: rychlost 300")
    d.git("pc", "switch", "main")
    d.git("pc", "branch", "-v")
    d.git("pc", "merge", "zkouska-rychlost")


def opravy(d):
    d.nadpis("NAVRATY: restore, revert, reset, reflog")
    d.zapis("pc/linka.tsm", tsm(999))
    d.git("pc", "status", "--short")
    d.git("pc", "restore", "linka.tsm")
    d.git("pc", "status", "--short")
    d.git("pc", "revert", "--no-edit", "HEAD")
    d.git("pc", "log", "--oneline", "-3")
    d.git("pc", "reset", "--hard", "HEAD~2")
    d.git("pc", "log", "--oneline", "-2")
    d.git("pc", "reflog", "-4")
    d.git("pc", "reset", "--hard", "HEAD@{1}")
    d.git("pc", "status", "-sb")


def konce_radku(d):
    """Proc je nutne .gitattributes: Windows git ma casto core.autocrlf=true."""
    d.nadpis("POKUS: core.autocrlf=true BEZ .gitattributes")
    d.git(".", "init", "-b", "main", "pokus", tise=True)
    d.git("pokus", "config", "core.autocrlf", "true")
    d.zapis("pokus/export.exp", b"radek 1\r\nradek 2\njeste radek 2\r\n")
    d.zapis("pokus/data_bez_nul.bin", b"\x01\x02\n\x03\x04\r\n\x05\x06")
    d.vypis_slozku("pokus")
    d.git("pokus", "add", ".")
    d.git("pokus", "commit", "-qm", "pokus")
    for jmeno in ("export.exp", "data_bez_nul.bin"):
        (d.koren / "pokus" / jmeno).unlink()
    d.git("pokus", "restore", ".")
    d.vypis_slozku("pokus")

    d.nadpis("TOTEZ S .gitattributes: * -text")
    d.zapis("pokus2/.gitattributes", b"* -text\n")
    d.git("pokus2", "init", "-q", "-b", "main", tise=True)
    d.git("pokus2", "config", "core.autocrlf", "true")
    d.zapis("pokus2/export.exp", b"radek 1\r\nradek 2\njeste radek 2\r\n")
    d.zapis("pokus2/data_bez_nul.bin", b"\x01\x02\n\x03\x04\r\n\x05\x06")
    d.vypis_slozku("pokus2")
    d.git("pokus2", "add", ".")
    d.git("pokus2", "commit", "-qm", "pokus")
    for jmeno in ("export.exp", "data_bez_nul.bin"):
        (d.koren / "pokus2" / jmeno).unlink()
    d.git("pokus2", "restore", ".")
    d.vypis_slozku("pokus2")
