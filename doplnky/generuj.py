"""Spusti lekce (lekce_*.py) nad skutecnym gitem a vygeneruje:

  snimky/kNN.html, scenar/kNN.json   (vklada je vloz.py)
  umisteni.json (kam v kapitole co patri)
  ../cviceni/dohnat.sh, cviceni.md
  ../priklad/vystupy5.txt            (protokol vsech spustenych prikazu)

Spusteni: python doplnky/generuj.py
"""
import importlib
import json
import tempfile
from pathlib import Path

from kurz import KURZ
from lekce_a import GITHUB
from rentgen import Kapitola

TADY = Path(__file__).parent
REPO = TADY.parent


def dohnat_sh():
    """Skript pro Git Bash, ktery zopakuje vsechny kroky pred zadanou kapitolou."""
    r = ["#!/bin/sh", "# Dohnani kurzu: sh dohnat.sh <cislo kapitoly>. Existujici ~/dilna neprepisuje ani nemaze.",
         '[ -n "$1" ] || { echo "Pouziti: sh dohnat.sh cislo_kapitoly"; exit 1; }',
         '[ -e ~/dilna ] && { echo "Slozka ~/dilna uz existuje. Prejmenuj ji a spust znovu."; exit 1; }',
         'KURZ="$(cd "$(dirname "$0")" && pwd)"',
         "export GIT_EDITOR=true GIT_PAGER=cat",
         """export GIT_SEQUENCE_EDITOR="sed -i -e '2,\\$s/^pick/fixup/'" """.strip(),
         'hotovo() { echo; echo "Hotovo. Remote je lokalni slozka ~/dilna/server.git. Pokracuj: cd ~/dilna/pc"; exit 0; }']
    for kapitola, bloky in sorted(KURZ.items()):
        r += [f'[ "$1" -le {kapitola} ] && hotovo', f'echo "=== kapitola {kapitola} ==="']
        for blok in bloky:
            for krok in blok["kroky"]:
                p = krok[0]
                if p == "git remote add origin ADRESA":
                    r.append("git init -q --bare -b main ~/dilna/server.git")
                    p = "git remote add origin ../server.git"
                p = p.replace("bash ~/kurz/cviceni/", 'bash "$KURZ"/')
                r.append(p.replace("ADRESA", "server.git").replace("git -c sequence.editor=notepad ", "git "))
    return "\n".join(r + ["hotovo"]) + "\n"


def cviceni_md():
    r = ["# Praktická část kurzu", "",
         "Jedno vlastní repo od kapitoly 1 do 12. Příkazy piš do **Git Bash**, po jednom. `ADRESA` nahraď adresou svého repa.", "",
         "Ztratil ses? `sh cviceni/dohnat.sh <číslo kapitoly>` vytvoří stav na začátku té kapitoly.", ""]
    for kapitola, bloky in sorted(KURZ.items()):
        r += [f"## Kapitola {kapitola}", ""]
        for blok in bloky:
            r += [f"### {blok['titul']}", ""]
            for krok in blok["kroky"]:
                uvidis = f" – uvidíš `{krok[2]}`" if len(krok) > 2 else ""
                r += [f"{krok[1]}{uvidis}", "", f"```\n{krok[0]}\n```", ""]
            r += [f"**Co se změnilo:** {blok['zmena']}", ""]
            if blok["jinak"]:
                r += [f"**Když to dopadne jinak:** {blok['jinak']}", ""]
        if kapitola == 2:
            r += ["### Postup pro GitHub", ""]
            for n, text, prikaz in GITHUB:
                r += [f"**{n}.** {text}", ""] + ([f"```\n{prikaz}\n```", ""] if prikaz else [])
    return "\n".join(r)


def praxe(kap, cislo):
    """Prida snimky Ted ty a vrati umisteni: [[za_ktery_snimek, [id, ...]], ...]."""
    mista = []
    vypisy = json.loads((TADY / "vypisy.json").read_text(encoding="utf-8"))
    for n, blok in enumerate(KURZ.get(cislo, []), 1):
        ids = [i for r in blok["rentgen"] for i in (r, r + "-obsah")]
        existuje = {s["id"] for s in kap.scenar}
        chybi = [r for r in blok["rentgen"] if r not in existuje]
        if chybi:
            raise SystemExit(f"kurz.py: neznámý rentgen {chybi}")
        ids = [i for i in ids if i in existuje]
        casti = [blok["kroky"][i:i + 8] for i in range(0, len(blok["kroky"]), 8)]
        for c, kroky in enumerate(casti, 1):
            ident = f"r{cislo}-ty{n}" + (f"-{c}" if c > 1 else "")
            posledni = c == len(casti)
            kap.ted_ty(ident, blok["titul"], kroky, blok["zmena"] if posledni else "pokračuje na dalším snímku.",
                       blok["jinak"] if posledni else "", c, len(casti))
            ids.append(ident)
        zaznam = vypisy[f"{cislo}-{n}"]
        if [z["prikaz"] for z in zaznam["kroky"]] != [k[0] for k in blok["kroky"]]:
            raise SystemExit("vypisy.json neodpovídá kurz.py: spusť nejdřív doplnky/test_kurz.py")
        od = len(kap.scenar)
        fotky = sorted((TADY / "screeny").glob(f"{cislo}-{n}-*.png"), key=lambda f: int(f.stem.split("-")[2]))
        kap.ukazka(f"r{cislo}-ty{n}", blok["titul"], zaznam, [f.name for f in fotky])
        ids += [s["id"] for s in kap.scenar[od:]]
        stejne = next((m for m in mista if m[0] == blok["po"]), None)
        if stejne:  # dva bloky za tymz snimkem: drzet poradi z kurz.py
            stejne[1] += ids
        else:
            mista.append([blok["po"], ids])
    return mista


def main():
    kapitoly = {}
    koren = Path(tempfile.mkdtemp(prefix="rentgen_"))
    for soubor in sorted(TADY.glob("lekce_*.py")):
        modul = importlib.import_module(soubor.stem)
        for cislo, funkce in modul.LEKCE.items():
            kap = Kapitola(cislo, koren / f"k{cislo}")
            funkce(kap)
            kapitoly[cislo] = kap
            print(f"kapitola {cislo}: {len(kap.snimky)} snímků", flush=True)
    for slozka in ("snimky", "scenar"):
        (TADY / slozka).mkdir(exist_ok=True)
        for stary in (TADY / slozka).glob("k*.*"):
            stary.unlink()  # zrusene kapitoly nesmi zustat
    protokol, umisteni = [], {}
    for cislo, kap in sorted(kapitoly.items()):
        umisteni[cislo] = praxe(kap, cislo)
        (TADY / "snimky" / f"k{cislo:02}.html").write_text("\n".join(kap.snimky), encoding="utf-8")
        (TADY / "scenar" / f"k{cislo:02}.json").write_text(
            json.dumps(kap.scenar, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        protokol.append(f"\n##### KAPITOLA {cislo} #####")
        text = "\n".join(kap.d.radky).replace("\r\n", "\n").replace("\r", "\n")
        for tvar in (str(kap.d.koren), kap.d.koren.as_posix()):
            text = text.replace(tvar, "C:/dilna")
        protokol.append(text)
    ids = [s["id"] for k in kapitoly.values() for s in k.scenar]
    if len(ids) != len(set(ids)):
        raise SystemExit("Opakující se id snímků: " + str({i for i in ids if ids.count(i) > 1}))
    (REPO / "priklad" / "vystupy5.txt").write_text("\n".join(protokol) + "\n", encoding="utf-8")
    (TADY / "umisteni.json").write_text(json.dumps(umisteni, indent=1) + "\n", encoding="utf-8")
    (REPO / "cviceni").mkdir(exist_ok=True)
    (REPO / "cviceni" / "dohnat.sh").write_bytes(dohnat_sh().encode("utf-8"))
    (REPO / "cviceni" / "dohnat.cmd").unlink(missing_ok=True)
    (REPO / "cviceni" / "cviceni.md").write_text(cviceni_md(), encoding="utf-8")
    (REPO / "cviceni" / "priprav.cmd").unlink(missing_ok=True)
    praktickych = sum(1 for k in kapitoly.values() for s in k.scenar if "-ty" in s["id"])
    print(f"celkem {len(ids)} snímků, z toho {praktickych} praktických; cvičná repa: {koren}")


if __name__ == "__main__":
    main()
