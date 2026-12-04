# Předání domácímu Claudovi

Jediný soubor, od kterého začít. Když uživatel po sloučení řekne **„pracuj“**, proveď body 1 až 3.
Hotové věci **nepřepisuj od nuly**, navazuj na ně. Platí i pravidla z `CLAUDE.md` v kořeni.

## 0. Sloučení (jako první)

1. `git status -sb` – domácí práce musí být commitnutá.
2. `git bundle create ../git_vysvetleni_zaloha.bundle --all` – záloha.
3. `git push origin main` – když selže, ukaž uživateli celé hlášení (v práci příčina není známá).
4. `git fetch origin`
5. `git merge origin/priprava/rentgen`

Větev proti `main` z práce jen přidává soubory. Staré snímky mění až `vloz.py`.

## 1. Sestavit, co je hotové

```
python doplnky/generuj.py
python doplnky/test_kurz.py
python doplnky/vloz.py
python prezentace/sestav.py
python doplnky/kontrola.py
```

- `generuj.py` vyrobí snímky z `lekce_*.py` (rentgeny, karty) a z `kurz.py` (praktická část).
- Po změně `kurz.py` spusť nejdřív `test_kurz.py` (zapíše `vypisy.json`), potom `generuj.py`.
- `test_kurz.py` projde celý kurz v Git Bash v dočasné složce. Musí hlásit `chyb 0`. Trvá několik minut.
- `vloz.py` vloží bloky za jejich snímky (`umisteni.json`) a opraví staré snímky (`opravy.py`). `POZOR` = zkontroluj.
- `sestav.py` vyrobí i zvuk (`edge-tts`). `kontrola.py` potřebuje `playwright` a Chrome, hlásí `s problémem 0`.

## 2. Co uživatel chce a ještě to není (dodělat ve všech kapitolách)

Zadání uživatele z 2026-12-04:

1. **Stejný příklad všude.** Účastník musí mít na svém PC tytéž příkazy, jména a hlášky, jaké vidí na snímcích.
   Jména rentgenů a praktické části jsou sjednocená; pohádku uživatel chce ponechat.
   Zbývá: obsah souborů, zprávy commitů a čísla v rentgenech se od praktické části liší.

   | Kde | Složky | Server | Soubory | Výzva |
   |---|---|---|---|---|
   | původní pohádka | `pc`, `stroj`, `album` | `server.git`, `hrad.git` | `linka.pro`, `linka.tsm` | `pc>` |
   | rentgeny (`lekce_*.py`) | `projekt`, `kolega` | `hrad.git` | `linka.txt` | `projekt $`, `~/git_kurz` |
   | praktická část (`kurz.py`) | `projekt`, `kolega` | GitHub / `hrad.git` | `linka.txt` | Git Bash, `~/git_kurz` |

   Návrh: rentgeny generovat z běhu téhož řetězu jako `kurz.py`.
   Snímky jako skutečné fotky okna Git Bash zatím nejsou (text je skutečný, okno kreslí prezentace).
2. Snímky „Takhle to vypadá“ se skutečnými výpisy: **hotovo** (`vypisy.json` z `test_kurz.py`).
3. Co je v adresáři po každém kroku: **hotovo** jen jako seznam souborů; obsah změněných souborů ne.
4. Instalace: **hotovo** textově; obrázky instalátoru ne.
5. **Git Bash**, ne `cmd` ani PowerShell.
6. **Krok po kroku:** hned po probrané věci „Teď ty“ a hned jak na to. Jedno vlastní repo přes celý kurz.
7. Příkazy a pojmy gitu nepřekládat. Příběhu se držet.

## 3. Potom

1. Poslechnout nové věty, výslovnost doplnit do `VYSLOVNOST` v `sestav.py`.
2. Obrázky podle [obrazky.md](obrazky.md) (nepovinné).
3. Video: `python video/export.py 2 --sekund 60` na zkoušku, pak `python video/export.py` (hodiny; `--pokracovat`).
4. Aktualizovat `README.md` a `CLAUDE.md` (i zmínky o Gitea: používá se GitHub).

## Mapa souborů

| Soubor | Co dělá |
|---|---|
| `kurz.py` | kroky účastníka: příkaz, popis, text, který git opravdu vypíše; za který snímek |
| `lekce_a/b/c.py`, `rentgen.py` | rentgeny před/po a technické karty |
| `generuj.py` | -> `snimky/`, `scenar/`, `umisteni.json`, `../cviceni/` |
| `vloz.py`, `opravy.py` | zapracování do prezentace |
| `test_kurz.py`, `kontrola.py` | ověření kurzu a vzhledu |
| `soupis.py`, `popisy_cs.txt`, `preklad/` | `tahak.html` (všechny příkazy a přepínače česky) |
| `STAV.md` | co je ověřené a co ne |
| `PLAN.md` | původní plán (část o cvičeních na konci kapitol už neplatí) |

Snímky ve `snimky/` neupravuj ručně, generují se.
