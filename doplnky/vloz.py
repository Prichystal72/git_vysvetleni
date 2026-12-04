"""Vlozi vygenerovane snimky do prezentace. Jde spustit opakovane (stare doplnky nahradi).

  python doplnky/vloz.py            vlozit
  python prezentace/sestav.py       potom sestavit stranky a zvuk

Kapitoly 1-9: snimky prijdou pred zaverecny snimek. Kapitoly 10+: vzniknou nove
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
NOVE = {10: "O dvou kronikách", 11: "O přestěhované svatbě", 12: "O pokročilých kouzlech", 13: "O vlastním hradu"}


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
    nahrad_jednou(PREZ / "sablona.html", '<link rel="stylesheet" href="scena.css">',
                  '<link rel="stylesheet" href="scena.css">\n<link rel="stylesheet" href="doplnky.css">', "styly")
    js = PREZ / "prezentace.js"
    nahrad_jednou(js, "async function prehraj() {\n  const my = ++token;",
                  "let stalNa = -1;\nasync function prehraj() {\n"
                  "  if (stalNa === s && k === SC[s].vety.length - 1) { stalNa = -1; posun(1); }\n"
                  "  const my = ++token;", "pokračování po cvičení")
    nahrad_jednou(js, "    await pauza(450);\n",
                  "    if (slides[s].classList.contains('zastav') && k === SC[s].vety.length - 1) "
                  "{ stalNa = s; zastav(); return; }\n    await pauza(450);\n", "zastavení na cvičení")


def slozky(n):
    return (PREZ / "snimky1", PREZ / "scenar1") if n == 1 else (PREZ / f"snimky_k{n}", PREZ / f"scenar_k{n}")


def do_stare(n, snimky, scenar):
    adr_s, adr_t = slozky(n)
    for soubor in sorted(adr_s.glob("*.html")):
        text = re.sub(re.escape(START) + ".*?" + re.escape(KONEC), "", cti(soubor), flags=re.S)
        m = re.search(r'[ \t]*<section class="slide[^"]*" id="([\w]+-konec)">', text)
        if m:
            break
    else:
        raise SystemExit(f"Kapitola {n}: nenašel jsem závěrečný snímek (id končící -konec).")
    pis(soubor, text[:m.start()] + START + snimky + KONEC + text[m.start():])
    cesta = adr_t / f"{soubor.stem}.json"
    stare = [s for s in json.loads(cti(cesta)) if not s["id"].startswith(f"r{n}-")]
    kde = next(i for i, s in enumerate(stare) if s["id"] == m.group(1))
    pis(cesta, json.dumps(stare[:kde] + scenar + stare[kde:], ensure_ascii=False, indent=1) + "\n")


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
    for soubor, n in zip(soubory, cisla):
        snimky = cti(soubor)
        scenar = json.loads(cti(TADY / "scenar" / f"{soubor.stem}.json"))
        if n <= 9:
            do_stare(n, snimky, scenar)
        else:
            nova(n, cisla, snimky, scenar)
        print(f"kapitola {n}: vloženo {len(scenar)} snímků")
    nove = [n for n in cisla if n > 9]
    if nove:
        navazat(9, min(nove))


if __name__ == "__main__":
    main()
