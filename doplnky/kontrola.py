"""Projde sestavene stranky v prohlizeci a vypise snimky, kde neco pretyka. Nic nemeni.

  python doplnky/kontrola.py [slozka_na_obrazky]     (potrebuje: pip install playwright)
Kontroluje nove snimky (id r...). S parametrem ulozi i jejich obrazky.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PREZ = Path(__file__).parent.parent / "prezentace"

JS = """(i) => {
  jdi(i, SC[i].vety.length - 1);
  const st = document.getElementById('stage');
  st.style.transform = 'none'; st.style.left = '0px'; st.style.top = '0px';
  const el = slides[i];
  el.querySelectorAll('*').forEach(e => { e.style.animation = 'none'; e.style.transition = 'none'; });
  el.style.transition = 'none';
  const t = document.getElementById('titulek');
  const nej = Math.max(...SC[i].vety.map(v => { t.textContent = v; return t.offsetHeight; }));
  const mez = 1080 - 112 - nej, chyby = [];
  const h2 = el.querySelector('h2');
  const horni = h2 ? h2.getBoundingClientRect().bottom : 0;
  const logo = document.querySelector('.logo').getBoundingClientRect();
  if (h2) { const r = h2.getBoundingClientRect(); if (r.height > 100 || r.right > logo.left) chyby.push('dlouhý nadpis'); }
  for (const b of el.querySelectorAll(':scope > .blok')) {
    const r = b.getBoundingClientRect();
    if (r.bottom > mez + 2) chyby.push('dole o ' + Math.round(r.bottom - mez) + ' px');
    if (r.top < horni - 2) chyby.push('přes nadpis o ' + Math.round(horni - r.top) + ' px');
    if (r.left < 0 || r.right > 1920) chyby.push('do strany');
  }
  for (const e of el.querySelectorAll('.rb, .term, .obsah'))
    if (e.scrollWidth > e.clientWidth + 2) chyby.push('uříznutý text: ' + e.textContent.slice(0, 40));
  return [...new Set(chyby)];
}"""


def main():
    cil = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if cil:
        cil.mkdir(parents=True, exist_ok=True)
    spatne = celkem = 0
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        strana = b.new_page(viewport={"width": 1920, "height": 1080})
        for stranka in sorted(PREZ.glob("*.html")):
            if stranka.name == "sablona.html":
                continue
            strana.goto(stranka.as_uri())
            ids = strana.evaluate("SC.map(s => s.id)")
            strana.evaluate("document.getElementById('start').style.display = 'none'")
            for i, ident in enumerate(ids):
                if not (ident.startswith("r") and ident[1:2].isdigit()):
                    continue
                celkem += 1
                chyby = strana.evaluate(JS, i)
                if chyby:
                    spatne += 1
                    print(f"{stranka.name}#{ident}: {'; '.join(chyby)}")
                if cil:
                    strana.wait_for_timeout(600)
                    strana.screenshot(path=str(cil / f"{ident}.png"))
        b.close()
    print(f"zkontrolováno {celkem} nových snímků, s problémem {spatne}")


if __name__ == "__main__":
    main()
