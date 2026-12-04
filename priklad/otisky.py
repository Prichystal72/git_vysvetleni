"""Otisky commitu ve snimcich a komentari: kontrola a prepis po pregenerovani dilny.

  python priklad/otisky.py                 vypise otisky, ktere v zadnem vystupy*.txt nejsou
  python priklad/otisky.py prepis SLOZKA   SLOZKA = kopie puvodnich vystupy*.txt; stare otisky nahradi novymi
  python priklad/otisky.py test            vlastni test parovani
"""
import difflib
import hashlib
import re
import sys
from pathlib import Path

PRIKLAD = Path(__file__).resolve().parent
PREZ = PRIKLAD.parent / "prezentace"
# snimek p-otisk ukazuje otisky blobu techto dvou obsahu (spocitane, ne z dilny)
UKAZKY = (b"<Velo>200</Velo>", b"<Velo>201</Velo>")
# aspon jedna cislice i pismeno, at se nechytaji slova a cisla (casy, velikosti)
OTISK = re.compile(r"(?<![0-9A-Za-z])(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}(?![0-9A-Za-z])")


def paruj(stare, nove):
    """{stary otisk: novy} podle radku, ktere se lisi jen otisky."""
    maska = lambda radky: [OTISK.sub("#", r) for r in radky]
    mapa, spory = {}, set()
    bloky = difflib.SequenceMatcher(None, maska(stare), maska(nove), autojunk=False).get_matching_blocks()
    for i, j, n in bloky:
        for a, b in zip(stare[i:i + n], nove[j:j + n]):
            for x, y in zip(OTISK.findall(a), OTISK.findall(b)):
                if mapa.setdefault(x[:7], y[:7]) != y[:7]:
                    spory.add(x[:7])
    return {x: y for x, y in mapa.items() if x != y and x not in spory}, spory


def zdroje():
    """Rucne psane soubory, kde se otisky vyskytuji."""
    for vzor in ("snimky*/*.html", "scenar*/*.json"):
        yield from sorted(PREZ.glob(vzor))


def znama():
    texty = [c.read_text(encoding="utf-8") for c in PRIKLAD.glob("vystupy*.txt")]
    doplnky = PRIKLAD.parent / "doplnky"
    texty += [c.read_text(encoding="utf-8") for c in doplnky.glob("snimky/*.html")]
    bloby = {hashlib.sha1(b"blob %d" % len(u) + bytes(1) + u).hexdigest()[:7] for u in UKAZKY}
    return bloby | {o[:7] for t in texty for o in OTISK.findall(t)}


def kontrola():
    zname = znama()
    spatne = 0
    for soubor in zdroje():
        for cislo, radek in enumerate(soubor.read_text(encoding="utf-8").splitlines(), 1):
            for otisk in OTISK.findall(radek):
                if otisk[:7] not in zname:
                    spatne += 1
                    print(f"{soubor.relative_to(PREZ).as_posix()}:{cislo}  {otisk}")
    print(f"neznámých otisků: {spatne}")
    return 1 if spatne else 0


def prepis(slozka):
    mapa, spory = {}, set()
    for stary in sorted(Path(slozka).glob("vystupy*.txt")):
        m, s = paruj(stary.read_text(encoding="utf-8").splitlines(),
                     (PRIKLAD / stary.name).read_text(encoding="utf-8").splitlines())
        mapa.update(m)
        spory |= s
    for soubor in zdroje():
        text = soubor.read_bytes().decode("utf-8")
        novy = OTISK.sub(lambda m: mapa.get(m[0][:7], m[0][:7]) + m[0][7:] if len(m[0]) == 7
                         else mapa.get(m[0][:7], m[0]), text)
        if novy != text:
            soubor.write_bytes(novy.encode("utf-8"))
            print("přepsáno:", soubor.relative_to(PREZ).as_posix())
    if spory:
        print("POZOR, nejednoznačné (přepiš ručně):", ", ".join(sorted(spory)))
    print(f"párů: {len(mapa)}. Otisky hláskované v komentáři (\"dé šest\") zkontroluj ručně.")
    return kontrola()


def test():
    m, s = paruj(["* a621959 Prvni", "x", "main a621959"], ["* b111aa2 Prvni", "x", "main b111aa2"])
    assert m == {"a621959": "b111aa2"} and not s, (m, s)
    m, s = paruj(["* a621959 A", "y a621959"], ["* b111aa2 A", "y c222bb3"])
    assert not m and s == {"a621959"}, (m, s)
    assert not OTISK.findall("cas 1773475500 slovo deadbee")
    print("test OK")
    return 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["test"]:
        sys.exit(test())
    if sys.argv[1:2] == ["prepis"] and len(sys.argv) == 3:
        sys.exit(prepis(sys.argv[2]))
    sys.exit(kontrola())
