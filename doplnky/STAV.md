# Stav doplňků (2026-12-04)

## Hotovo

- 114 snímků: rentgeny, karty a cvičení pro kapitoly 1–9 a nové 10 (dvě kroniky), 11 (rebase), 12 (pokročilé).
- 12 cvičení: `cviceni/priprav.cmd`, `cviceni/cviceni.md`.
- `video/export.py` – export pro YouTube.
- `doplnky/tahak.html` – 151 příkazů, 2566 přepínačů z dokumentace gitu 2.48.1, všechny popisy česky (stručné překlady,
  neprošly korekturou; příkazy a pojmy gitu zůstávají anglicky). Překlady: `popisy_cs.txt`, `preklad/`.
  S jinou verzí gitu spusť `python doplnky/soupis.py` a zkontroluj počet chybějících.
- `vloz.py`, `kontrola.py`, `opravy.md`, `obrazky.md`, `START.md`.

- Kapitola 13 (`lekce_d.py`): od prázdné složky po vlastní remote + postup pro GitHub, cvičení 13.
  Kroky na GitHubu (účet, web, SSH klíč) nejsou vyzkoušené.

## Vyzkoušeno (na kopii repa)

- `generuj.py` → `vloz.py` (i dvakrát) → `sestav.py --bez-zvuku` → `kontrola.py` bez problému.
- Všech 12 cvičení prošlo v `cmd.exe`.
- Přehrávač se na cvičení zastaví a mezerník pokračuje na řešení.
- Export zkoušen jen na krátkých úsecích, celé video ne. Rychlost asi 2,3× délka videa.

## Zbývá

- Zvuk nových vět (na pracovním PC není `edge-tts`) a poslech výslovnosti.
- Obrázky z `obrazky.md`.
- Bez rentgenu, jen v kartě nebo přehledu: `add -p`, `rerere`, strategie mimo `-X theirs`, `sparse-checkout`,
  `subtree`, `filter-repo`, podpisy, `maintenance`, hooky a LFS (ty mají kapitoly 8 už z dřívějška).
- Před zveřejněním videa ověřit licenci `znelka.mp3` (nebo `--bez-znelky`), podmínky hlasu `edge-tts`, logo EPT.

## Nezkoušeno

- Přehrávání a export se skutečným zvukem nových vět.
