"""Nouzove vytazeni souboru jednoho commitu BEZ gitu, jen ze slozky .git/objects.

Pouziti: python vytahni.py <slozka objects> <cele cislo commitu, 40 znaku> <cilova slozka>
Cte jen samostatne (nezabalene) objekty. Co je v .pack, vyzaduje git.
"""
import hashlib
import sys
import zlib
from pathlib import Path


def nacti(objects, sha):
    soubor = objects / sha[:2] / sha[2:]
    if not soubor.is_file():
        sys.exit(f"Objekt {sha} není samostatný soubor (chybí, nebo je zabalený v .pack).")
    data = zlib.decompress(soubor.read_bytes())
    if hashlib.sha1(data).hexdigest() != sha:
        sys.exit(f"Objekt {sha} je poškozený: otisk obsahu nesedí se jménem.")
    return data.split(b"\0", 1)[1]


def rozbal_strom(objects, sha, cil):
    """Zaznam stromu: 'prava jmeno' + nulovy bajt + 20 bajtu otisku."""
    data = nacti(objects, sha)
    cil.mkdir(parents=True, exist_ok=True)
    while data:
        hlavicka, data = data.split(b"\0", 1)
        prava, jmeno = hlavicka.split(b" ", 1)
        obsah, data = data[:20].hex(), data[20:]
        cesta = cil / jmeno.decode("utf-8")
        if prava == b"40000":
            rozbal_strom(objects, obsah, cesta)
        else:
            cesta.write_bytes(nacti(objects, obsah))
            print(f"  {cesta.as_posix():40} {cesta.stat().st_size:7} B")


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    objects, commit, cil = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    if cil.exists() and any(cil.iterdir()):
        sys.exit(f"Složka {cil} není prázdná, soubory by se v ní přepsaly.")
    prvni_radek = nacti(objects, commit).split(b"\n", 1)[0]
    if not prvni_radek.startswith(b"tree "):
        sys.exit(f"{commit} není commit.")
    rozbal_strom(objects, prvni_radek[5:].decode("ascii"), cil)


if __name__ == "__main__":
    main()
