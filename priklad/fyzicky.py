"""Fyzicky pohled na objekty v .git: bajty na disku, po rozbaleni a v baliku.

Volani gitu tady nesmi posunout cas dilny, jinak by se zmenila cisla pozdejsich commitu.
"""
import zlib

COMMITY = ("HEAD~2", "HEAD~1", "HEAD")


def hexdump(data, radku=4):
    vystup = []
    for od in range(0, min(len(data), 16 * radku), 16):
        kus = data[od:od + 16]
        text = "".join(chr(b) if 32 <= b < 127 else "." for b in kus)
        vystup.append(f"  {od:04x}  {kus.hex(' '):47}  {text}")
    return "\n".join(vystup)


def _soubor(g, sha):
    return g / "objects" / sha[:2] / sha[2:]


def volne_objekty(d, g):
    """Pred git gc: kazdy objekt je samostatny soubor."""
    cas = d.cas
    d.nadpis("FYZICKY: JEDEN OBJEKT NA DISKU")
    for jmeno in ("linka.tsm", "linka.pro"):
        sha = d.git("pc", "rev-parse", f"HEAD:{jmeno}", tise=True)
        na_disku = _soubor(g, sha).read_bytes()
        rozbaleny = zlib.decompress(na_disku)
        d.text(f"[{jmeno}] soubor .git/objects/{sha[:2]}/{sha[2:12]}...  na disku {len(na_disku)} B")
        d.text(hexdump(na_disku))
        d.text(f"[{jmeno}] po rozbaleni zlib: {len(rozbaleny)} B")
        d.text(hexdump(rozbaleny))
        obsah = rozbaleny.split(b"\0", 1)[1]
        shoda = obsah == (d.koren / "pc" / jmeno).read_bytes()
        d.text(f"[{jmeno}] obsah za hlavickou = cely soubor ({len(obsah)} B): {'SHODA' if shoda else 'ROZDIL'}")

    d.nadpis("FYZICKY: TREE A COMMIT NA DISKU")
    for popis, co in (("tree knihovny/", "HEAD:knihovny"), ("commit", "HEAD")):
        sha = d.git("pc", "rev-parse", co, tise=True)
        rozbaleny = zlib.decompress(_soubor(g, sha).read_bytes())
        d.text(f"[{popis}] .git/objects/{sha[:2]}/{sha[2:12]}...  po rozbaleni {len(rozbaleny)} B")
        d.text(hexdump(rozbaleny, 5))

    d.nadpis("FYZICKY: TRI VERZE = TRI CELE SOUBORY")
    for jmeno in ("linka.pro", "linka.tsm", "knihovny/Pohony.lib"):
        for commit in COMMITY:
            sha = d.git("pc", "rev-parse", f"{commit}:{jmeno}", tise=True)
            delka = d.git("pc", "cat-file", "-s", sha, tise=True)
            d.text(f"{jmeno:20} {commit:7} blob {sha[:7]}  obsah {delka:>6} B  "
                   f"na disku {_soubor(g, sha).stat().st_size:>6} B")
    d.cas = cas


def v_baliku(d, g):
    """Po git gc: stejne objekty uvnitr .pack, cast jako rozdil proti jinemu."""
    cas = d.cas
    d.nadpis("FYZICKY: PO git gc V BALIKU")
    index = next((g / "objects" / "pack").glob("*.idx"))
    vypis = d.git("pc", "verify-pack", "-v", str(index), tise=True).splitlines()
    zaznamy = {r.split()[0]: r.split() for r in vypis if len(r.split()) in (5, 7)}
    d.text("verze                 blob     v baliku  ulozeno jako")
    for commit in COMMITY:
        sha = d.git("pc", "rev-parse", f"{commit}:linka.pro", tise=True)
        z = zaznamy[sha]
        jak = f"rozdil proti {z[6][:7]}" if len(z) == 7 else "cely soubor"
        d.text(f"linka.pro {commit:8}  {sha[:7]}  {z[3]:>6} B  {jak}")
    for commit in COMMITY:
        delka = d.git("pc", "cat-file", "-s", f"{commit}:linka.pro", tise=True)
        d.text(f"pc> git cat-file -s {commit}:linka.pro   ->  {delka}")
    d.cas = cas
