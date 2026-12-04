# Stav doplňků (2026-12-04, večer)

Co dál: [START.md](START.md).

## Hotovo

- Rentgeny a technické karty pro kapitoly 1–9 a nové 10 (dvě kroniky), 11 (rebase), 12 (pokročilé).
- Praktická část `kurz.py`: jedno vlastní repo od kapitoly 1 do 12, bloky „Teď ty“ za probíranou věcí, Git Bash.
- `cviceni/cviceni.md` (tytéž kroky k tisku), `cviceni/dohnat.sh <kapitola>`.
- Postup pro GitHub v kapitole 2.
- `tahak.html`: všechny příkazy a přepínače, popisy česky (stručné, bez korektury).
- `video/export.py`, `vloz.py`, `opravy.py`, `kontrola.py`.

- Za každým „Teď ty“ snímek „Takhle to vypadá“: skutečné výpisy z Git Bash a obsah složek (`vypisy.json`).
- Instalace Git for Windows na začátku kapitoly 1.
- Náhledy kapitoly 1: `nahledy/`.

## Ověřeno

- `test_kurz.py`: 374 kroků v Git Bash, 0 chyb; `dohnat.sh` pro 2, 7 a 12 doběhl.
- `generuj.py` → `vloz.py` → `sestav.py --bez-zvuku` → `kontrola.py`: 273 nových snímků bez přetékání.
- `tahak.html`: 2566 přepínačů, žádný bez českého popisu.

## Neověřeno

- Kroky na GitHubu (účet, SSH klíč, push); test GitHub nahrazuje lokálním bare repem.
- Interaktivní `rebase -i` v Notepadu (test editor nahrazuje).
- Zvuk nových vět (v práci není `edge-tts`), celý export videa.
- Auto-zastavení přehrávače bylo zkoušeno jen na starší podobě cvičení.

## Známé nedostatky (zadání v START.md, bod 2)

- Pohádka (záměrně ponechaná) používá `pc`, `linka.pro`; rentgeny a praktická část `projekt`, `kolega`, `linka.txt`.
- Rentgeny mají jiný obsah souborů, zprávy commitů a čísla než praktická část.
- Fotky okna Git Bash: `screeny/` (`screeny.py`, jen Windows). Prompt `student@PC` vypisuje skript. Instalátor bez obrázků.
