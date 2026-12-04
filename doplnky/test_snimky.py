"""Porovna prikazy na snimcich kurzu (kapitoly 0-12) s tim, co ucastnik opravdu spousti (kurz.py).

  python doplnky/test_snimky.py            souhrn + podrobnosti do doplnky/nesrovnalosti.md
  python doplnky/test_snimky.py test       vlastni test rozboru
Cte sestavene stranky, takze po zmene snimku nejdriv spustit sestav.py. Nic nespousti.
Navratovy kod 1 = jsou nesrovnalosti.
"""
import html
import re
import shlex
import sys
from collections import Counter
from pathlib import Path

from kurz import KURZ

REPO = Path(__file__).resolve().parent.parent
STRANKY = {0: "kapitola0.html", 1: "index.html", **{n: f"kapitola{n}.html" for n in range(2, 13)}}
VYPIS = REPO / "doplnky" / "nesrovnalosti.md"
OTISK = re.compile(r"\b(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b")
SOUBOR = re.compile(r"\blinka\.(?:pro|tsm)\b")
VYZVA = re.compile(r"^[\w.~/-]+ \$ (.+)$")


def prikazy_snimku(stranka):
    """[(id snimku, prikaz)] ze vsech terminalu stranky."""
    vysledek = []
    for ident, telo in re.findall(r'<section class="slide[^"]*" id="([\w-]+)">(.*?)</section>', stranka, re.S):
        for pre in re.findall(r"<pre[^>]*>(.*?)</pre>", telo, re.S):
            for radek in html.unescape(re.sub(r"<[^>]+>", "", pre)).splitlines():
                m = VYZVA.match(radek.strip())
                if m:
                    vysledek.append((ident, m[1].strip()))
    return vysledek


def norma(prikaz):
    """Stejny prikaz bez komentare, s otisky nahrazenymi H a prepinaci v pevnem poradi."""
    try:
        slova = shlex.split(prikaz, comments=True)
    except ValueError:
        return prikaz
    slova = [OTISK.sub("H", s) for s in slova]
    return " ".join([s for s in slova if not s.startswith("-")] + sorted(s for s in slova if s.startswith("-")))


def tvar(prikaz):
    """Prikaz bez jmen a hodnot: 'git log --oneline -3' -> 'git log --oneline'."""
    slova = re.sub(r"\"[^\"]*\"|'[^']*'", "X", prikaz).split()
    if not slova:
        return ""
    zaklad = slova[:2] if slova[0] == "git" else slova[:1]
    prepinace = {s.split("=")[0] for s in slova[len(zaklad):] if s.startswith("-") and not re.fullmatch(r"-\d+", s)}
    return " ".join(zaklad + sorted(prepinace))


def bez_checkout(text):
    """Ktere z prikazu switch/restore jsou v textu bez odpovidajiciho checkout."""
    checkouty = re.findall(r"git checkout[^\n<\"]*", text)
    soubory = [c for c in checkouty if " -- " in c]
    chybi = []
    if "git switch" in text and len(checkouty) == len(soubory):
        chybi.append("switch")
    if "git restore" in text and not soubory:
        chybi.append("restore")
    return chybi


def rozbor():
    cvici = {k[0] for bloky in KURZ.values() for blok in bloky for k in blok["kroky"]}
    tvary = {tvar(p) for p in cvici}
    znama = {norma(p) for p in cvici}
    nespusti, checkout, soubory = [], {}, {}
    for kapitola, jmeno in STRANKY.items():
        stranka = (REPO / "prezentace" / jmeno).read_text(encoding="utf-8")
        nespusti += [(kapitola, i, p, tvar(p) in tvary) for i, p in prikazy_snimku(stranka) if norma(p) not in znama]
        if chybi := bez_checkout(html.unescape(stranka)):
            checkout[kapitola] = chybi
        soubory[kapitola] = set(SOUBOR.findall(stranka))
    cvicene, mam = {}, set()
    for k, bloky in sorted(KURZ.items()):  # ucastnik ma porad totez repo
        text = str(bloky)
        mam |= set(SOUBOR.findall(text)) | ({"linka.pro", "linka.tsm"} if "priprav.sh" in text else set())
        cvicene[k] = set(mam)
    jine = {k: sorted(s - cvicene.get(k, set())) for k, s in soubory.items() if k and s - cvicene.get(k, set())}
    return nespusti, checkout, jine


def vypis(nespusti, checkout, jine):
    nikdy = Counter(tvar(p) for _, _, p, znamy in nespusti if not znamy)
    radky = ["# Nesrovnalosti mezi snímky a cvičením", "", "Vyrábí `python doplnky/test_snimky.py`, neupravovat.",
             "", "## switch / restore bez checkout", ""]
    radky += [f"- kapitola {k}: {', '.join(v)}" for k, v in checkout.items()]
    radky += ["", "## Soubory na snímcích, které se v dané kapitole necvičí", ""]
    radky += [f"- kapitola {k}: {', '.join(v)}" for k, v in jine.items()]
    radky += ["", "## Tvary příkazů, které cvičení nespustí nikdy", ""]
    radky += [f"- `{t}` ({n}×)" for t, n in sorted(nikdy.items())]
    radky += ["", "## Příkazy ze snímků, které cvičení nespustí v tomto znění", "",
              "(* = ani tvar příkazu se necvičí)", ""]
    radky += [f"- kap. {k} `{i}`{'' if z else ' *'}: `{p}`" for k, i, p, z in nespusti]
    VYPIS.write_text("\n".join(radky) + "\n", encoding="utf-8")
    print(f"příkazů v jiném znění: {len(nespusti)}, tvarů nikdy necvičených: {len(nikdy)}")
    print(f"kapitol se switch/restore bez checkout: {len(checkout)}, kapitol s necvičeným souborem: {len(jine)}")
    print("podrobnosti:", VYPIS.relative_to(REPO).as_posix())
    return 1 if nespusti or checkout or jine else 0


def test():
    s = ('<section class="slide x" id="a-1"><pre><span class="p">pc $ git log --oneline -3</span>\n'
         "text\n~ $ echo &quot;x&quot;</pre></section>")
    assert prikazy_snimku(s) == [("a-1", "git log --oneline -3"), ("a-1", 'echo "x"')]
    assert tvar("git log --oneline -3") == "git log --oneline"
    assert tvar('git commit -m "a -b"') == "git commit -m"
    assert bez_checkout("git switch x\ngit checkout -- a") == ["switch"]
    assert bez_checkout("git restore a\ngit checkout main") == ["restore"]
    assert norma("git log --all --oneline  # x") == norma("git log --oneline --all")
    assert norma("git switch a621959") == norma("git switch 1234abc")
    assert not bez_checkout("git switch x\ngit restore a\ngit checkout x\ngit checkout -- a")
    print("test OK")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(test() if sys.argv[1:] == ["test"] else vypis(*rozbor()))
