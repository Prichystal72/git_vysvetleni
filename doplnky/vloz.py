"""Vlozi vygenerovane snimky do prezentace. Jde spustit opakovane (stare doplnky nahradi).

  python doplnky/vloz.py            vlozit
  python prezentace/sestav.py       potom sestavit stranky a zvuk

Kapitoly 1-9: bloky prijdou za sve snimky (umisteni.json), karty pred zaver. Kapitoly 10+: vzniknou nove
slozky snimku a polozky v DILY v sestav.py.
"""
import json
import re
import shutil
from pathlib import Path

from opravy import oprav

TADY = Path(__file__).parent
PREZ = TADY.parent / "prezentace"
START, KONEC = "<!--doplnek-start-->\n", "<!--doplnek-end-->\n"
NOVE = {10: "O dvou kronikách", 11: "O přestěhované svatbě", 12: "O pokročilých kouzlech"}


def cti(c):
    return c.read_text(encoding="utf-8")


def pis(c, t):
    c.write_text(t, encoding="utf-8")


def nahrad_jednou(soubor, hledat, nahradit, popis):
    """Uprava ciziho souboru: kdyz uz tam je, nic; kdyz kotva chybi, skonci s hlasenim."""
    t = cti(soubor)
    if nahradit in t:
        return
    if hledat not in t:
        raise SystemExit(f"{soubor.name}: nenašel jsem místo pro úpravu ({popis}). Uprav ručně.")
    pis(soubor, t.replace(hledat, nahradit, 1))
    print(f"upraveno: {soubor.name} ({popis})")


def prehravac():
    shutil.copyfile(TADY / "doplnky.css", PREZ / "doplnky.css")
    if (TADY / "screeny").is_dir():
        shutil.copytree(TADY / "screeny", PREZ / "screeny", dirs_exist_ok=True)
    nahrad_jednou(PREZ / "sablona.html", '<link rel="stylesheet" href="scena.css">',
                  '<link rel="stylesheet" href="scena.css">\n<link rel="stylesheet" href="doplnky.css">', "styly")
    js = PREZ / "prezentace.js"
    nahrad_jednou(js, "async function prehraj() {\n  const my = ++token;",
                  "let stalNa = -1;\nasync function prehraj() {\n"
                  "  if (stalNa === s && k === SC[s].vety.length - 1) { stalNa = -1; posun(1); }\n"
                  "  const my = ++token;", "pokračování po cvičení")
    nahrad_jednou(js, "    await pauza(1000);\n",
                  "    if (slides[s].classList.contains('zastav') && k === SC[s].vety.length - 1) "
                  "{ stalNa = s; zastav(); return; }\n    await pauza(1000);\n", "zastavení na cvičení")


def slozky(n):
    return (PREZ / "snimky1", PREZ / "scenar1") if n == 1 else (PREZ / f"snimky_k{n}", PREZ / f"scenar_k{n}")


SEKCE = r'[ \t]*<section class="slide[^"]*" id="{}">.*?</section>\n'


def rozdel(snimky):
    """HTML generovanych snimku -> {id: sekce}."""
    return {m.group(1): m.group(0) for m in re.finditer(
        r'[ \t]*<section class="slide[^"]*" id="([\w-]+)">.*?</section>\n', snimky, re.S)}


def do_stare(n, snimky, scenar, mista):
    """Bloky z umisteni vlozi za jejich snimek, zbytek (karty) pred zaver kapitoly."""
    adr_s, adr_t = slozky(n)
    for soubor in sorted(adr_s.glob("*.html")):
        text = re.sub(re.escape(START) + ".*?" + re.escape(KONEC), "", cti(soubor), flags=re.S)
        m = re.search(r'<section class="slide[^"]*" id="([\w]+-konec)">', text)
        if m:
            break
    else:
        raise SystemExit(f"Kapitola {n}: nenašel jsem závěrečný snímek (id končící -konec).")
    konec = m.group(1)
    cesta = adr_t / f"{soubor.stem}.json"
    stare = [s for s in json.loads(cti(cesta)) if not s["id"].startswith(f"r{n}-")]
    nove = rozdel(snimky)
    veta = {s["id"]: s for s in scenar}
    pouzite = {i for _, ids in mista for i in ids}
    zbytek = [s["id"] for s in scenar if s["id"] not in pouzite]
    plan, posledni = {}, None
    puvodni = [s["id"] for s in stare]
    for po, ids in mista:
        if po in puvodni:
            posledni = po
        elif not po.startswith(f"r{n}-"):
            print(f"POZOR kapitola {n}: snímek {po} neexistuje, blok dávám za předchozí.")
        # po = vlastni rentgen (r..): blok navazuje na predchozi
        plan.setdefault(posledni, []).extend(ids)
    plan.setdefault(None, []).extend(zbytek)
    for po, ids in plan.items():
        if not ids:
            continue
        blok = START + "".join(nove[i] for i in ids) + KONEC
        if po is None:
            z = re.search(SEKCE.format(konec), text + "\n", re.S)
            text = text[:z.start()] + blok + text[z.start():]
            kde = [s["id"] for s in stare].index(konec)
        else:
            z = re.search(SEKCE.format(po), text, re.S)
            text = text[:z.end()] + blok + text[z.end():]
            kde = [s["id"] for s in stare].index(po) + 1
        stare[kde:kde] = [veta[i] for i in ids]
    pis(soubor, text)
    pis(cesta, json.dumps(stare, ensure_ascii=False, indent=1) + "\n")


def serad(snimky, scenar, mista):
    """Nova kapitola: snimky lekce zustavaji v poradi, "Ted ty" prijde za svuj snimek."""
    nove = rozdel(snimky)
    veta = {s["id"]: s for s in scenar}
    poradi = [s["id"] for s in scenar if "-ty" not in s["id"]]
    for po, ids in mista:
        praxe = [i for i in ids if "-ty" in i]
        za = po + "-obsah" if po + "-obsah" in poradi else po
        kde = poradi.index(za) + 1 if za in poradi else len(poradi)
        poradi[kde:kde] = praxe
    return "".join(nove[i] for i in poradi), [veta[i] for i in poradi]


def odkaz(n):
    return "index.html" if n == 1 else f"kapitola{n}.html"


def nova(n, cisla, snimky, scenar):
    adr_s, adr_t = slozky(n)
    adr_s.mkdir(exist_ok=True)
    adr_t.mkdir(exist_ok=True)
    dalsi = f'<a class="odznak" href="{odkaz(n + 1)}">Kapitola {n + 1} ▶</a>' if n + 1 in cisla else ""
    posledni = n == max(cisla)
    nadpis = ('Zazvonil zvonec <span class="grad">a pohádky je konec</span>' if posledni
              else 'Kapitola končí, <span class="grad">pohádka pokračuje</span>')
    veta = "Zazvonil zvonec a pohádky je konec." if posledni else "Kapitola končí, ale pohádka pokračuje."
    zaver = (f'  <section class="slide uvod pohadka" id="r{n}-konec">\n'
             f'    <h1 data-k="0">{nadpis}</h1>\n'
             f'    <div class="rada" data-k="0"><a class="odznak" href="{odkaz(n - 1)}">◀ Kapitola {n - 1}</a>'
             f'<button id="znovu" class="odznak" style="cursor: pointer;">↺ Přehrát znovu</button>{dalsi}</div>\n'
             f"  </section>\n")
    pis(adr_s / "01_doplnek.html", snimky + "\n" + zaver)
    pis(adr_t / "01_doplnek.json", json.dumps(
        scenar + [{"id": f"r{n}-konec", "titul": "Konec", "vety": [veta]}],
        ensure_ascii=False, indent=1) + "\n")
    sestav = PREZ / "sestav.py"
    if f'"snimky_k{n}"' not in cti(sestav):
        polozka = (f'    ("snimky_k{n}", "scenar_k{n}", "kapitola{n}.html", "scenar_k{n}.js", "vystupy.txt", '
                   f'"Git – kapitola {n}: {NOVE.get(n, "doplněk")}"),\n')
        # prilohy zacinaji polozkou ("snimky", ...), nove kapitoly patri pred ne
        nahrad_jednou(sestav, '    ("snimky", "scenar",', polozka + '    ("snimky", "scenar",', f"kapitola {n}")


def navazat(predchozi, n):
    """Do zaveru posledni stare kapitoly prida odkaz na prvni novou."""
    for soubor in slozky(predchozi)[0].glob("*.html"):
        t = cti(soubor)
        m = re.search(r'(id="[\w]+-konec">.*?)(\s*</div>\s*</section>)', t, re.S)
        if m and f'href="{odkaz(n)}"' not in m.group(1):
            pis(soubor, t[:m.end(1)] + f'\n      <a class="odznak" href="{odkaz(n)}">Kapitola {n} ▶</a>' + t[m.end(1):])


def main():
    soubory = sorted((TADY / "snimky").glob("k*.html"))
    if not soubory:
        raise SystemExit("Nejdřív spusť: python doplnky/generuj.py")
    cisla = [int(s.stem[1:]) for s in soubory]
    prehravac()
    oprav()
    mista = json.loads(cti(TADY / "umisteni.json"))
    for soubor, n in zip(soubory, cisla):
        snimky = cti(soubor)
        scenar = json.loads(cti(TADY / "scenar" / f"{soubor.stem}.json"))
        if n <= 9:
            do_stare(n, snimky, scenar, mista[str(n)])
        else:
            nova(n, cisla, *serad(snimky, scenar, mista[str(n)]))
        print(f"kapitola {n}: vloženo {len(scenar)} snímků")
    nove = [n for n in cisla if n > 9]
    if nove:
        navazat(9, min(nove))


if __name__ == "__main__":
    main()
