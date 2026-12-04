"""Sestaveni prezentace: snimky/*.html + scenar/*.json -> index.html, scenar.js a mp3.

Znacka <!--vystup SEKCE | zacatek radku | pocet radku--> ve snimku se nahradi
skutecnym vystupem z ../priklad/vystupy.txt.
Zvuk: edge-tts (hlas cs-CZ). Posila se na sluzbu Microsoft jen text komentare.
Spusteni: python sestav.py              (jen zmenene vety)
          python sestav.py --vse        (znovu vsechen zvuk)
          python sestav.py --bez-zvuku
"""
import asyncio
import hashlib
import html
import json
import re
import sys
from pathlib import Path

SLOZKA = Path(__file__).parent
PRIKLAD = SLOZKA.parent / "priklad"
# dil: (slozka snimku, slozka scenare, stranka, skript scenare, vystupy prikazu, titulek)
DILY = [
    ("snimky_k0", "scenar_k0", "kapitola0.html", "scenar_k0.js", "vystupy0.txt", "Git – díl 0: Než začneme"),
    ("snimky1", "scenar1", "index.html", "scenar1.js", "vystupy.txt", "Git – kapitola 1: O Pepovi a kouzelném albu"),
    ("snimky_k2", "scenar_k2", "kapitola2.html", "scenar_k2.js", "vystupy.txt", "Git – kapitola 2: O hradu na kopci"),
    ("snimky_k3", "scenar_k3", "kapitola3.html", "scenar_k3.js", "vystupy2.txt", "Git – kapitola 3: O svatbě a dvou kuchařích"),
    ("snimky_k4", "scenar_k4", "kapitola4.html", "scenar_k4.js", "vystupy.txt", "Git – kapitola 4: O ponkách a stroji času"),
    ("snimky_k5", "scenar_k5", "kapitola5.html", "scenar_k5.js", "vystupy.txt", "Git – kapitola 5: O gumě, protikouzlu a záchranném laně"),
    ("snimky_k6", "scenar_k6", "kapitola6.html", "scenar_k6.js", "vystupy2.txt", "Git – kapitola 6: O třešních, zipu a drtiči"),
    ("snimky_k7", "scenar_k7", "kapitola7.html", "scenar_k7.js", "vystupy.txt", "Git – kapitola 7: O Gitíkově kabele"),
    ("snimky_k8", "scenar_k8", "kapitola8.html", "scenar_k8.js", "vystupy3.txt", "Git – kapitola 8: O vyhazovači, celníkovi a šatně"),
    ("snimky_k9", "scenar_k9", "kapitola9.html", "scenar_k9.js", "vystupy4.txt", "Git – kapitola 9: O holubici a stopaři"),
    ("snimky_k10", "scenar_k10", "kapitola10.html", "scenar_k10.js", "vystupy.txt", "Git – kapitola 10: O dvou kronikách"),
    ("snimky_k11", "scenar_k11", "kapitola11.html", "scenar_k11.js", "vystupy.txt", "Git – kapitola 11: O přestěhované svatbě"),
    ("snimky_k12", "scenar_k12", "kapitola12.html", "scenar_k12.js", "vystupy.txt", "Git – kapitola 12: O pokročilých kouzlech"),
    ("snimky", "scenar", "bajt.html", "scenar.js", "vystupy.txt", "Git do posledního bajtu"),
    ("snimky2", "scenar2", "dil2.html", "scenar2.js", "vystupy2.txt", "Git – díl 2: Konflikty a finty"),
    ("snimky3", "scenar3", "dil3.html", "scenar3.js", "vystupy3.txt", "Git – díl 3: Pořádek"),
    ("snimky4", "scenar4", "dil4.html", "scenar4.js", "vystupy4.txt", "Git – díl 4: Detektiv a celník"),
    ("snimky5", "scenar5", "dil5.html", "scenar5.js", "vystupy4.txt", "Git – díl 5: Velké binárky"),
    ("snimky6", "scenar6", "dil6.html", "scenar6.js", "vystupy4.txt", "Git – díl 6: Finty do práce"),
]
HLAS = "cs-CZ-AntoninNeural"
RYCHLOST = "-12%"

# vyslovnost: co je v titulku -> co ma precist hlas (poradi rozhoduje)
VYSLOVNOST = [
    (r"\.gitattributes", "tečka git atribjůts"), (r"\.gitignore", "tečka git ignór"),
    (r"\.git\b", "tečka git"), (r"\.pro\b", "tečka pro"), (r"\.tsm\b", "tečka té es em"),
    (r"\.ri\b", "tečka er í"), (r"\.ci\b", "tečka cé í"), (r"\.lib\b", "tečka lib"),
    (r"TwinCAT", "Tvinket"), (r"PLC Control", "pé el cé kontrol"), (r"System Manager", "systém menedžr"),
    (r"PLC", "pé el cé"), (r"SHA-1", "šá jedna"), (r"HEAD", "hed"), (r"Gitea", "gitýa"),
    (r"GitHub", "githab"), (r"[Cc]ommit", "komit"), (r"[Pp]ush", "puš"), (r"[Pp]ull", "pul"),
    (r"cat-file", "ket fajl"), (r"ls-tree", "el es trí"), (r"unpack-objects", "anpek obdžekts"),
    (r"[Ff]etch", "feč"), (r"[Mm]erge", "mérdž"), (r"[Ss]tash", "steš"), (r"[Rr]ebase", "ríbejs"),
    (r"[Ss]witch", "svič"), (r"[Rr]eset", "rízet"), (r"[Rr]evert", "rivért"), (r"[Rr]estore", "ristór"),
    (r"[Rr]eflog", "reflog"), (r"[Ww]orktree", "vorktrí"), (r"[Cc]lone", "klón"), (r"[Ff]orce", "fórs"),
    (r"[Bb]lob", "blob"), (r"[Tt]ree\b", "trí"), (r"autocrlf", "auto cé er el ef"),
    (r"online change", "onlajn čejndž"),
]


def vyslovnost(text):
    for vzor, nahrada in VYSLOVNOST:
        text = re.sub(vzor, nahrada, text)
    return text


def sekce_vystupu(vystupy):
    sekce, jmeno = {}, None
    for radek in (PRIKLAD / vystupy).read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"===== (.+) =====", radek)
        if m:
            jmeno = m.group(1)
            sekce[jmeno] = []
        elif jmeno:
            sekce[jmeno].append(radek)
    return sekce


def obarvi(radek):
    text = html.escape(radek.expandtabs(4))
    if re.match(r"[\w.~/-]+ \$ ", radek):
        return f'<span class="p">{text}</span>'
    if re.search(r"CONFLICT|rejected|error|Aborting|forced|ROZDIL|missing|corrupt", radek):
        return f'<span class="c">{text}</span>'
    if re.search(r"SHODA|clean|up to date", radek):
        return f'<span class="z">{text}</span>'
    return text


def vloz_vystupy(text, sekce):
    def nahrad(m):
        jmeno, zacatek, pocet = (c.strip() for c in m.group(1).split("|"))
        # "2:SEKCE" = sekce z vystupy2.txt (jina cvicna dilna nez ta, kterou ma dil nastavenou)
        cislo = re.match(r"(\d):(.+)", jmeno)
        radky = (sekce_vystupu("vystupy.txt" if cislo.group(1) == "1" else f"vystupy{cislo.group(1)}.txt").get(cislo.group(2)) if cislo
                 else sekce.get(jmeno))
        if radky is None:
            raise SystemExit(f"Ve vystupy.txt chybí sekce '{jmeno}'.")
        od = next((i for i, r in enumerate(radky) if r.startswith(zacatek)), None)
        if od is None:
            raise SystemExit(f"V sekci '{jmeno}' chybí řádek začínající '{zacatek}'.")
        # jedna vyzva v celem kurzu (Git Bash): "pc> prikaz" -> "pc $ prikaz"
        return "\n".join(obarvi(re.sub(r"^([\w.~/-]+)> ", r"\1 $ ", r)) for r in radky[od:od + int(pocet)])

    return re.sub(r"<!--vystup (.+?)-->", nahrad, text)


def nacti_kapitoly(snimky_dir, scenar_dir, vystupy):
    """Vrati (html vsech snimku, seznam snimku scenare) a zkontroluje, ze sedi k sobe."""
    sekce = sekce_vystupu(vystupy)
    kusy, scenar = [], []
    for soubor in sorted((SLOZKA / snimky_dir).glob("*.html")):
        kus = vloz_vystupy(soubor.read_text(encoding="utf-8"), sekce)
        cesta = SLOZKA / scenar_dir / f"{soubor.stem}.json"
        texty = json.loads(cesta.read_text(encoding="utf-8"))
        snimky = re.findall(r'<section class="slide[^"]*" id="([\w-]+)">(.*?)</section>', kus, re.S)
        if [i for i, _ in snimky] != [t["id"] for t in texty]:
            raise SystemExit(f"{soubor.name}: pořadí snímků nesedí se {cesta.name}.")
        for (ident, telo), t in zip(snimky, texty):
            # titulek do vyberu snimku: kdyz ho scenar nema, vezme se nadpis snimku bez znacek
            nadpis = re.search(r"<h[12][^>]*>(.*?)</h[12]>", telo, re.S)
            t.setdefault("titul", re.sub(r"<span class=\"mute\">.*?</span>|<[^>]+>", "", nadpis.group(1)).strip()
                         if nadpis else ident)
            kroky = max(int(k) for k in re.findall(r'data-k="(\d+)"', telo)) + 1
            if kroky != len(t["vety"]):
                raise SystemExit(f"{ident}: {kroky} kroků data-k, ale {len(t['vety'])} vět.")
        kusy.append(kus)
        scenar += texty
    return "\n".join(kusy), scenar


def zapis_stranku(snimky, scenar, stranka, skript, titul):
    sablona = (SLOZKA / "sablona.html").read_text(encoding="utf-8")
    sablona = sablona.replace('src="scenar.js"', f'src="{skript}"').replace(
        "<title>Git do posledního bajtu</title>", f"<title>{titul}</title>")
    (SLOZKA / stranka).write_text(sablona.replace("<!--SNIMKY-->", snimky), encoding="utf-8")
    js = "window.SCENAR = " + json.dumps(scenar, ensure_ascii=False, indent=1) + ";\n"
    (SLOZKA / skript).write_text(js, encoding="utf-8")


async def vyrob_audio(scenar, vse):
    import edge_tts

    audio = SLOZKA / "audio"
    audio.mkdir(exist_ok=True)
    soubor_hash = audio / "hashe.json"
    hashe = {}
    if soubor_hash.exists() and not vse:
        hashe = json.loads(soubor_hash.read_text(encoding="utf-8"))
    potreba = {f"{s['id']}_{k}.mp3": vyslovnost(v) for s in scenar for k, v in enumerate(s["vety"])}
    for nazev, rec in potreba.items():
        cil = audio / nazev
        h = hashlib.sha1((HLAS + RYCHLOST + rec).encode("utf-8")).hexdigest()
        if cil.exists() and hashe.get(nazev) == h:
            continue
        print("audio", nazev, flush=True)
        await edge_tts.Communicate(rec, HLAS, rate=RYCHLOST).save(str(cil))
        hashe[nazev] = h
        soubor_hash.write_text(json.dumps(hashe, indent=1), encoding="utf-8")
    for stary in audio.glob("*.mp3"):
        if stary.name not in potreba and stary.name != "znelka.mp3":
            stary.unlink()


def main():
    vse = []
    for snimky_dir, scenar_dir, stranka, skript, vystupy, titul in DILY:
        snimky, scenar = nacti_kapitoly(snimky_dir, scenar_dir, vystupy)
        zapis_stranku(snimky, scenar, stranka, skript, titul)
        print(f"{stranka}: {len(scenar)} snímků, {sum(len(s['vety']) for s in scenar)} vět")
        vse += scenar
    dvojite = {s["id"] for s in vse if [x["id"] for x in vse].count(s["id"]) > 1}
    if dvojite:
        raise SystemExit(f"Id snímků se opakují mezi díly (sdílí složku audio): {dvojite}")
    if "--bez-zvuku" not in sys.argv:
        asyncio.run(vyrob_audio(vse, "--vse" in sys.argv))


if __name__ == "__main__":
    main()
