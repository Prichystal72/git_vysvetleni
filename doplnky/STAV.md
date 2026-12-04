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

## Ověřeno (2026-12-04, Git 2.56.1)

- `test_kurz.py`: 425 kroků v Git Bash, 0 chyb; `dohnat.sh` 2, 7 a 12 doběhl.
- `kontrola.py`: 293 nových snímků, 0 s problémem; `otisky.py` 0 neznámých.
- Cvičení, rentgeny i pohádka používají soubory z `cviceni/soubory` (`pc`, `stroj`, `linka.tsm`).
- Zvuk (`edge-tts`) odpovídá textům.

## Neověřeno

- Kroky na GitHubu (účet, SSH klíč, push); test GitHub nahrazuje lokálním bare repem.
- Interaktivní `rebase -i` v Notepadu (test editor nahrazuje).
- Poslech zvuku a znělky, export videa.
- Auto-zastavení přehrávače bylo zkoušeno jen na starší podobě cvičení.

## Známé nedostatky

- `test_snimky.py` končí chybou: část příkazů ze snímků cvičení nespustí (`nesrovnalosti.md`).
  Rozhodnout: doplnit do cvičení, nebo na snímku označit jako ukázku (mění zadání „vše si vyzkouší“).
- Fotky instalátoru Git chybí (díl 0). Prompt `student@PC` na fotkách vypisuje `screeny.py`.
