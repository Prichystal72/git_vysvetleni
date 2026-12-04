"""Tahak: vsechny prikazy a prepinace z dokumentace nainstalovaneho gitu -> doplnky/tahak.html.

  python doplnky/soupis.py            vytvori tahak a vypise, kolik popisu chybi
  python doplnky/soupis.py commit     navic vypise neprelozene prepinace prikazu commit

Zadny git prikaz s -h se nespousti (gui a spol. by otevrely okno), cte se jen HTML dokumentace.
Ceske popisy jsou v popisy_cs.txt; kde chybi, zustava puvodni anglicky.
"""
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path

TADY = Path(__file__).parent


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", check=True).stdout.strip()


def cisty(text):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", text)).split())


def klic(tvar):
    """'--[no-]verify=<x>' -> '--verify', '-m <msg>' -> '-m'."""
    return re.split(r"[ =\[<]", tvar.replace("[no-]", ""))[0]


def stranka(soubor):
    text = soubor.read_text(encoding="utf-8")
    m = re.search(r'<h2 id="_name">NAME</h2>.*?<p>(.*?)</p>', text, re.S)
    popis = cisty(m.group(1)).split(" - ", 1)[-1] if m else ""
    prepinace, skupina, videno = [], [], set()
    for kus in text.split('<dt class="hdlist1">')[1:]:
        tvar, _, zbytek = kus.partition("</dt>")
        tvar = cisty(tvar)
        if tvar.startswith("-"):
            skupina.append(tvar)
        if "<dd>" in zbytek:
            if skupina and tuple(skupina) not in videno:
                videno.add(tuple(skupina))
                p = re.search(r"<p>(.*?)</p>", zbytek, re.S)
                prepinace.append((skupina, cisty(p.group(1))[:240] if p else ""))
            skupina = []
    return popis, prepinace


def otisk(anglicky):
    return hashlib.sha1(anglicky.encode("utf-8")).hexdigest()[:6]


def preklady():
    """preklad/*.txt: "otisk anglickeho popisu|cesky" nebo "=prikaz|cesky"."""
    vysledek = {}
    for soubor in sorted((TADY / "preklad").glob("*.txt")):
        for r in soubor.read_text(encoding="utf-8").splitlines():
            if "|" in r:
                k, text = r.split("|", 1)
                vysledek[k] = text
    return vysledek


def main():
    doku = Path(git("--html-path"))
    cs = {}
    for r in (TADY / "popisy_cs.txt").read_text(encoding="utf-8").splitlines():
        if r and not r.startswith("#"):
            p, prep, popis = r.split("|", 2)
            cs[p, prep] = popis
    dle_otisku = preklady()
    hlavni = set(git("--list-cmds=list-mainporcelain").split())
    prikazy = sorted(git("--list-cmds=main,nohelpers").split())
    celkem = prelozeno = prelozene_prikazy = 0
    chybi, bloky = {}, []
    for jmeno in prikazy:
        soubor = doku / f"git-{jmeno}.html"
        if not soubor.exists():
            continue
        popis, prepinace = stranka(soubor)
        cesky = cs.get((jmeno, "")) or dle_otisku.get("=" + jmeno)
        prelozene_prikazy += bool(cesky)
        radky = []
        for tvary, anglicky in prepinace:
            text = next((cs[jmeno, klic(t)] for t in tvary if (jmeno, klic(t)) in cs), None) or dle_otisku.get(otisk(anglicky))
            celkem += 1
            if text:
                prelozeno += 1
            else:
                chybi.setdefault(jmeno, []).append(tvary[0])
            radky.append(f'<tr class="{"cs" if text else "en"}"><td><code>{html.escape(", ".join(tvary))}</code></td>'
                         f"<td>{html.escape(text or anglicky)}</td></tr>")
        bloky.append((jmeno not in hlavni, jmeno,
                      f'<details data-h="{int(jmeno in hlavni)}"><summary><b>git {jmeno}</b> '
                      f"{html.escape(cesky or popis)} <i>{len(prepinace)}</i></summary>"
                      f'<table>{"".join(radky)}</table></details>'))
    stranka_html = f"""<!DOCTYPE html>
<html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Git – tahák</title><style>
body {{ background:#12141a; color:#e8eaf0; font:16px "Segoe UI",sans-serif; max-width:1100px; margin:auto; padding:16px; }}
summary {{ cursor:pointer; padding:6px 0; border-bottom:1px solid #343a4b; }} summary b, code {{ color:#f5c58a; font-family:Consolas,monospace; }}
summary i {{ color:#8f98ac; font-size:13px; }} td {{ vertical-align:top; padding:3px 12px 3px 0; }} tr.en td+td {{ color:#8f98ac; }}
input {{ width:100%; font-size:18px; padding:8px; background:#1b1e27; color:#e8eaf0; border:1px solid #343a4b; }}
@media print {{ body {{ background:#fff; color:#000; }} input {{ display:none; }} summary b, code {{ color:#000; }} }}
</style></head><body>
<h1>Git – tahák</h1>
<p>{git("--version")}. Příkazů: {len(bloky)}, přepínačů: {celkem}, z toho s českým popisem {prelozeno}.
Příkazy, přepínače a pojmy gitu (commit, branch, merge…) zůstávají anglicky. Nahoře jsou hlavní příkazy.</p>
<input id="q" placeholder="Hledat příkaz, přepínač nebo slovo…">
{"".join(b for _, _, b in sorted(bloky))}
<script>
const q = document.getElementById('q'), d = [...document.querySelectorAll('details')];
q.oninput = () => {{ const s = q.value.toLowerCase(); for (const e of d) {{
  let n = 0; for (const r of e.querySelectorAll('tr')) {{ const ok = !s || r.textContent.toLowerCase().includes(s); r.hidden = !ok; n += ok; }}
  const vsum = e.querySelector('summary').textContent.toLowerCase().includes(s);
  if (vsum) e.querySelectorAll('tr').forEach(r => r.hidden = false);
  e.hidden = !!s && !n && !vsum; e.open = s.length > 2 && !e.hidden; }} }};
window.onbeforeprint = () => d.forEach(e => e.open = true);
</script></body></html>
"""
    (TADY / "tahak.html").write_text(stranka_html, encoding="utf-8")
    print(f"tahak.html: {len(bloky)} příkazů ({prelozene_prikazy} s českým popisem), "
          f"{celkem} přepínačů ({prelozeno} česky, {celkem - prelozeno} chybí)")
    for jmeno in sys.argv[1:]:
        print(f"\nBez českého popisu u {jmeno}: " + " ".join(chybi.get(jmeno, ["nic"])))


if __name__ == "__main__":
    main()
