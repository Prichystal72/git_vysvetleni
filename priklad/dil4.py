"""Dil 4: bisect (hledani commitu, ktery to rozbil), hooky a Git LFS."""
import shutil

from dil2_konflikty import kdo, tsm
from dilna import binarni

# test pro bisect run: 0 = dobre, 1 = spatne (zdvih nesmi byt pod 100)
TEST = (b"import re, sys\n"
        b"v = int(re.search(r'Zdvih\">\\s*<Velo>(\\d+)', open('linka.tsm').read()).group(1))\n"
        b"print('zdvih', v)\nsys.exit(0 if v >= 100 else 1)\n")
PRE_COMMIT = (b"#!/bin/sh\n# zakaze commit se znackami konfliktu a mezerami navic\n"
              b"git -c core.whitespace=cr-at-eol diff --cached --check || { echo 'HOOK: v souborech jsou znacky konfliktu'; exit 1; }\n")
COMMIT_MSG = (b"#!/bin/sh\n# zprava commitu musi mit aspon 15 znaku\n"
              b"[ $(head -1 \"$1\" | wc -c) -gt 15 ] || { echo 'HOOK: zprava je moc kratka, napis co a proc'; exit 1; }\n")


def bisect(d):
    d.nadpis("ZALOZENI")
    d.git(".", "init", "-q", "-b", "main", "pc", tise=True)
    kdo(d, "Kancelar")
    d.zapis("pc/.gitattributes", b"* -text\r\n")
    zmeny = [("Dopravnik", 210), ("Otoc", 92), ("Zdvih", 60), ("Pas", 155), ("Dopravnik", 220),
             ("Otoc", 94), ("Pas", 160), ("Dopravnik", 230), ("Otoc", 96)]
    hodnoty = {}
    d.zapis("pc/linka.tsm", tsm())
    d.git("pc", "add", ".", tise=True)
    d.git("pc", "commit", "-qm", "Verze 1: zaklad, stroj jel", tise=True)
    for i, (osa, rychlost) in enumerate(zmeny, start=2):
        hodnoty[osa] = rychlost
        d.zapis("pc/linka.tsm", tsm(**hodnoty))
        d.git("pc", "commit", "-qam", f"Verze {i}: {osa} {rychlost}", tise=True)
    d.git("pc", "log", "--oneline")

    d.nadpis("BISECT RUCNE")
    d.git("pc", "bisect", "start")
    d.git("pc", "bisect", "bad")
    d.git("pc", "bisect", "good", "HEAD~9")
    d.text("(na stroji: zdvih nedojede -> spatne)")
    d.git("pc", "bisect", "bad")
    d.text("(na stroji: jede -> dobre)")
    d.git("pc", "bisect", "good")
    d.text("(na stroji: zdvih nedojede -> spatne)")
    d.git("pc", "bisect", "bad")
    d.git("pc", "bisect", "reset")

    d.nadpis("BISECT S TESTEM")
    d.zapis("test_zdvih.py", TEST)
    d.git("pc", "bisect", "start", "HEAD", "HEAD~9")
    d.git("pc", "bisect", "run", "python", "../test_zdvih.py")
    d.git("pc", "bisect", "reset")


def hooky(d):
    d.nadpis("HOOK PRE-COMMIT")
    d.text("pc> ls .git/hooks   # git je při init naplní ukázkami")
    d.text("\n".join("  " + c.name for c in sorted((d.koren / "pc" / ".git" / "hooks").iterdir())[:4]) + "\n  ...")
    d.zapis("pc/.githooks/pre-commit", PRE_COMMIT)
    d.zapis("pc/.githooks/commit-msg", COMMIT_MSG)
    d.git("pc", "config", "core.hooksPath", ".githooks")
    d.zapis("pc/linka.tsm", tsm().replace(b"<Velo>200</Velo>",
                                          b"<<<<<<< HEAD\r\n<Velo>200</Velo>\r\n=======\r\n<Velo>260</Velo>\r\n>>>>>>> stroj"))
    d.git("pc", "commit", "-am", "Opraven dopravnik po konfliktu", smi_selhat=True)
    d.git("pc", "restore", "linka.tsm", tise=True)

    d.nadpis("HOOK COMMIT-MSG")
    d.zapis("pc/linka.tsm", tsm(Zdvih=120))
    d.git("pc", "commit", "-am", "oprava", smi_selhat=True)
    d.git("pc", "commit", "-am", "Zdvih 120: pri 60 nedojel do koncove polohy")
    d.git("pc", "add", ".githooks", tise=True)
    d.git("pc", "commit", "-qm", "Hooky dilny do repa", tise=True)

    d.nadpis("HOOK NEJDE S CLONE")
    d.git(".", "init", "-q", "--bare", "-b", "main", "server.git", tise=True)
    d.git("pc", "remote", "add", "origin", "../server.git", tise=True)
    d.git("pc", "push", "-q", "-u", "origin", "main", tise=True)
    d.git(".", "clone", "-q", "server.git", "kolega", tise=True)
    d.git("kolega", "config", "core.hooksPath", smi_selhat=True)
    d.zapis("kolega/linka.tsm", tsm(Zdvih=125))
    d.git("kolega", "commit", "-am", "x")
    d.git("kolega", "config", "core.hooksPath", ".githooks")
    d.zapis("kolega/linka.tsm", tsm(Zdvih=130))
    d.git("kolega", "commit", "-am", "y", smi_selhat=True)
    d.git("kolega", "commit", "--no-verify", "-am", "y")


def lfs(d):
    d.nadpis("LFS: TRACK")
    d.git(".", "init", "-q", "--bare", "-b", "main", "lfs_server.git", tise=True)
    d.git(".", "init", "-q", "-b", "main", "lfs_pc", tise=True)
    kdo(d, "Kancelar")
    d.git("lfs_pc", "lfs", "install", "--local")
    d.git("lfs_pc", "lfs", "track", "*.pro")
    d.text("lfs_pc> cat .gitattributes")
    d.text((d.koren / "lfs_pc" / ".gitattributes").read_text().strip())
    d.zapis("lfs_pc/linka.pro", binarni(701, 60000))
    d.git("lfs_pc", "add", ".")
    d.git("lfs_pc", "commit", "-qm", "Projekt pres LFS")
    d.git("lfs_pc", "lfs", "ls-files", "--long")

    d.nadpis("LFS: CO JE V .git")
    d.git("lfs_pc", "cat-file", "-s", "HEAD:linka.pro")
    d.git("lfs_pc", "cat-file", "-p", "HEAD:linka.pro")
    oid = d.git("lfs_pc", "lfs", "ls-files", "--long", tise=True).split()[0]
    cesta = f".git/lfs/objects/{oid[:2]}/{oid[2:4]}/{oid}"
    d.text("lfs_pc> find .git/lfs/objects -type f -printf '%s B\\n'")
    d.text(f"  {(d.koren / 'lfs_pc' / cesta).stat().st_size} B")
    d.text("hex> skutecny soubor v .git/lfs/objects")
    d.text("\n".join(hex_radky((d.koren / "lfs_pc" / cesta).read_bytes(), 0, 2)))

    d.nadpis("LFS: PUSH A CLONE")
    d.git("lfs_pc", "remote", "add", "origin", "../lfs_server.git", tise=True)
    d.git("lfs_pc", "push", "-u", "origin", "main")
    d.git(".", "clone", "-q", "-c", "filter.lfs.process=git-lfs filter-process", "-c", "filter.lfs.required=true",
          "-c", "filter.lfs.smudge=git-lfs smudge -- %f", "-c", "filter.lfs.clean=git-lfs clean -- %f",
          "lfs_server.git", "lfs_stroj", tise=True)
    d.vypis_slozku("lfs_stroj")
    d.git(".", "clone", "-q", "-c", "filter.lfs.smudge=git-lfs smudge --skip",
          "-c", "filter.lfs.process=", "lfs_server.git", "lfs_bez", tise=True)
    d.text("(klon s vypnutym stahovanim LFS = jako PC bez git-lfs)")
    d.vypis_slozku("lfs_bez")

    d.nadpis("LFS: ZAMEK")
    d.git("lfs_pc", "lfs", "lock", "linka.pro", smi_selhat=True)
    shutil.rmtree(d.koren / "lfs_bez", ignore_errors=True)


def prace(d):
    """Finty do prace nad repem pc z bisectu a hooku."""
    d.nadpis("CO SE ZMENILO OD NAHRANI")
    d.git("pc", "tag", "stroj-2026-11-20", "HEAD~4")
    d.git("pc", "log", "--oneline", "stroj-2026-11-20..HEAD")
    d.git("pc", "diff", "--stat", "stroj-2026-11-20", "HEAD")
    d.git("pc", "describe", "--tags")

    d.nadpis("ZIP VERZE BEZ HISTORIE")
    d.git("pc", "archive", "--format=zip", "-o", "../linka_stroj-2026-11-20.zip", "stroj-2026-11-20")
    import zipfile
    with zipfile.ZipFile(d.koren / "linka_stroj-2026-11-20.zip") as z:
        d.text("> obsah linka_stroj-2026-11-20.zip")
        d.text("\n".join(f"  {i.filename:26} {i.file_size:6} B" for i in z.infolist()))

    d.nadpis("BUNDLE: REPO V JEDNOM SOUBORU")
    d.git("pc", "bundle", "create", "../flashka/linka.bundle", "main")
    d.git("pc", "bundle", "verify", "../flashka/linka.bundle")
    d.git(".", "clone", "-q", "-b", "main", "flashka/linka.bundle", "stroj_offline", tise=True)
    d.git("stroj_offline", "log", "--oneline", "-2")
    d.zapis("pc/linka.tsm", tsm(Zdvih=140))
    d.git("pc", "commit", "-qam", "Zdvih 140 pro offline stroj", tise=True)
    d.git("pc", "bundle", "create", "../flashka/novinky.bundle", "main~1..main")
    d.git("stroj_offline", "pull", "../flashka/novinky.bundle", "main")

    d.nadpis("OBNOVIT SMAZANY SOUBOR")
    d.zapis("pc/knihovny/Stara.lib", binarni(801, 4000))
    d.git("pc", "add", ".", tise=True)
    d.git("pc", "commit", "-qm", "Pridana knihovna Stara", tise=True)
    d.git("pc", "rm", "-q", "knihovny/Stara.lib", tise=True)
    d.git("pc", "commit", "-qm", "Knihovna Stara uz neni potreba", tise=True)
    d.git("pc", "log", "--oneline", "--diff-filter=D", "--", "knihovny/Stara.lib")
    d.git("pc", "restore", "--source=HEAD~1", "--staged", "--worktree", "--", "knihovny/Stara.lib")
    d.git("pc", "status", "--short")
    d.git("pc", "commit", "-qm", "Knihovna Stara vracena", tise=True)

    d.nadpis("HLEDANI A ZKRATKY")
    d.git("pc", "grep", "-n", "Zdvih", "--", "*.tsm")
    d.git("pc", "grep", "-c", "<Velo>", "stroj-2026-11-20", "--", "linka.tsm")
    d.git("pc", "config", "alias.st", "status -sb")
    d.git("pc", "config", "alias.graf", "log --oneline --graph --all -6")
    d.git("pc", "st")
    d.git("pc", "graf")
    d.git("pc", "shortlog", "-sn", "HEAD")


def hex_radky(data, od, pocet=3):
    """Radky jako v hex editoru: adresa, 16 bajtu, znaky."""
    radky = []
    for a in range(od - od % 16, od - od % 16 + 16 * pocet, 16):
        kus = data[a:a + 16]
        znaky = "".join(chr(b) if 32 <= b < 127 else "." for b in kus)
        radky.append(f"  {a:08X}  {' '.join(f'{b:02X}' for b in kus)}  |{znaky}|")
    return radky


def binarka_hex(d):
    """Dve verze linka.pro pod lupou hex editoru: kde se lisi a proc je git nespoji."""
    d.nadpis("BINARKA V HEX EDITORU")
    pro = binarni(901, 60000)
    stroj = bytearray(pro)
    stroj[0x3A10:0x3A14] = b"\x00\x00\xFA\x43"      # stroj: nouzovy stop (float 500.0)
    kancelar = bytearray(pro)
    kancelar[0x3A12:0x3A16] = b"\x48\x42\x01\x00"   # kancelar: receptura prepsala sousedni bajty
    for jmeno, data in (("linka.pro (zaklad)", pro), ("linka.pro (stroj)", stroj), ("linka.pro (kancelar)", kancelar)):
        d.text(f"hex> {jmeno}")
        d.text("\n".join(hex_radky(bytes(data), 0x3A10, 1)))
    d.text("hex> linka.pro (zacatek souboru)")
    d.text("\n".join(hex_radky(pro, 0, 2)))
    rozdil = [i for i in range(len(pro)) if stroj[i] != pro[i] or kancelar[i] != pro[i]]
    spolecne = [i for i in rozdil if stroj[i] != pro[i] and kancelar[i] != pro[i]]
    d.text(f"zmenene bajty: stroj {sum(stroj[i] != pro[i] for i in rozdil)}, "
           f"kancelar {sum(kancelar[i] != pro[i] for i in rozdil)}, oba tentyz bajt {len(spolecne)}")
