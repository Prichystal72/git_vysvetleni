"""Opravy puvodnich snimku a komentare; vola je vloz.py. Jde spoustet opakovane.

Kdyz puvodni text nikde neni (a novy take ne), jen to nahlasi: snimky se mezitim zmenily.
"""
import json
import re
from pathlib import Path

PREZ = Path(__file__).parent.parent / "prezentace"

# (soubory, puvodni, nove)
TEXTY = [
    # pouzivame GitHub, ne Gitea
    ("snimky_k2/*.html", "hrad = server (Gitea)", "hrad = server (GitHub)"),
    ("scenar_k2/*.json", "u nás se jmenuje Gitea.", "u nás je to GitHub."),
    ("snimky/*.html", "git · TwinCAT 2 · Gitea · stroj", "git · TwinCAT 2 · GitHub · stroj"),
    ("snimky/*.html", "server (Gitea)</div>", "server (GitHub)</div>"),
    ("snimky/*.html", "na serveru (u nás Gitea)", "na serveru (u nás GitHub)"),
    ("snimky/*.html", "Na serveru (Gitea → chráněné větve)", "Na serveru (GitHub → chráněné větve)"),
    ("snimky5/*.html", "(Gitea, GitHub). Cvičný server ve složce ho nemá. <b>Na naší Gitea neověřeno.</b>",
     "(například GitHub). Cvičný server ve složce ho nemá. <b>U nás neověřeno.</b>"),
    ("scenar5/*.json", "Gitea zámky podporuje, ale na našem serveru", "GitHub zámky podporuje, ale u nás"),
    ("snimky_k8/*.html", "na naší Gitea neověřeno", "na našem GitHubu neověřeno"),
    ("scenar_k8/*.json", "Na naší gitýa je to zatím neověřené.", "Na našem GitHubu je to zatím neověřené."),
    # pohadka po kapitole 6 a 9 pokracuje, kapitol je vic nez sest
    ("snimky_k6/*.html", "všech šest kapitol", "prvních šest kapitol"),
    ("scenar_k6/*.json", "Kouzelná mapa všech šesti kapitol.", "Kouzelná mapa prvních šesti kapitol."),
    ("snimky_k6/*.html", 'Zazvonil zvonec <span class="grad">a pohádky je konec</span>',
     'Kapitola končí, <span class="grad">pohádka pokračuje</span>'),
    ("scenar_k6/*.json", "Zazvonil zvonec a pohádky je konec.", "Šestá kapitola končí, ale pohádka pokračuje."),
    ("snimky_k9/*.html", 'Zazvonil zvonec <span class="grad">a pohádky je konec</span>',
     'Kapitola končí, <span class="grad">pohádka pokračuje</span>'),
    ("scenar_k9/*.json", "Zazvonil zvonec a pohádky je konec.", "Devátá kapitola končí, ale pohádka pokračuje."),
]
PRESUN = ("snimky_k6", "scenar_k6", ["k6-prepinace", "k6-pomlcky"], "k6-shrnuti")  # pred shrnuti


def texty():
    for vzor, stare, nove in TEXTY:
        nalezeno = False
        for soubor in PREZ.glob(vzor):
            t = soubor.read_text(encoding="utf-8")
            if stare in t:
                soubor.write_text(t.replace(stare, nove), encoding="utf-8")
                nalezeno = True
            elif nove in t:
                nalezeno = True
        if not nalezeno:
            print(f"POZOR oprava neprovedena ({vzor}): {stare}")


def presun():
    adr_s, adr_t, ids, pred = PRESUN
    for html in (PREZ / adr_s).glob("*.html"):
        t = html.read_text(encoding="utf-8")
        bloky = {m.group(1): m.group(0) for m in re.finditer(
            r'[ \t]*<section class="slide[^"]*" id="([\w-]+)">.*?</section>\n+', t, re.S)}
        cesta = PREZ / adr_t / f"{html.stem}.json"
        if not all(i in bloky for i in [*ids, pred]):
            print("POZOR přesun přepínačů neproveden: snímky nenalezeny.")
            return
        if t.index(bloky[ids[0]]) < t.index(bloky[pred]):
            return
        for i in ids:
            t = t.replace(bloky[i], "")
        t = t.replace(bloky[pred], "".join(bloky[i] for i in ids) + bloky[pred])
        html.write_text(t, encoding="utf-8")
        s = json.loads(cesta.read_text(encoding="utf-8"))
        presouvane = [x for x in s if x["id"] in ids]
        s = [x for x in s if x["id"] not in ids]
        kde = next(n for n, x in enumerate(s) if x["id"] == pred)
        cesta.write_text(json.dumps(s[:kde] + presouvane + s[kde:], ensure_ascii=False, indent=1) + "\n",
                         encoding="utf-8")


def oprav():
    texty()
    presun()
