# Předání domácímu Claudovi

Jediný soubor, od kterého začít. Když uživatel po sloučení řekne **„pracuj“**, proveď body 1 až 3.
Hotové věci **nepřepisuj od nuly**, navazuj na ně. Platí i pravidla z `CLAUDE.md` v kořeni.

## Uživatel nedělá nic ručně

Všechny příkazy spouštíš ty. Uživateli nedávej seznamy kroků k opsání. Ptej se jen tehdy, když:
sloučení skončí konfliktem, který nejde rozhodnout, push selže na přihlášení, nebo by se měla něčí práce zahodit.
Nic nemaž a nepřepisuj historii (`reset --hard`, `push --force`).

## 0. Sloučení (jako první)

1. `git status -sb` – necommitnutou domácí práci commitni (nejdřív se podívej, co v ní je).
2. `git bundle create ../git_vysvetleni_zaloha.bundle --all` – záloha celého repa.
3. `git push origin main` – když selže, zjisti příčinu z hlášení a oprav ji (v práci není známá).
4. `git fetch origin`
5. `git merge origin/priprava/rentgen`

Větev proti `main` z práce jen přidává soubory. Staré snímky mění až `vloz.py`.

Potřebné nástroje, chybějící doinstaluj: Git for Windows (s Git LFS), Python, `pip install edge-tts playwright numpy pillow`,
Chrome, `ffmpeg` v PATH.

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

Po úspěšné kontrole commitni výsledek (včetně `prezentace/screeny` a zvuku), pushni `main` a řekni uživateli,
co je hotové a co ne.

Náhledy všech snímků nejsou v gitu (jen kapitola 1); vyrobíš je snímkováním sestavených stránek.

## 2. Co uživatel chce a ještě to není (dodělat ve všech kapitolách)

Zadání uživatele z 2026-12-04:

1. **Stejný příklad všude.** Účastník musí mít na svém PC tytéž příkazy, jména a hlášky, jaké vidí na snímcích.
   Jména jsou sjednocená s pohádkou (pohádka beze změny).
   Zbývá: obsah souborů, zprávy commitů a čísla v rentgenech se od praktické části liší.

   | Kde | Složky | Server | Soubory | Výzva |
   |---|---|---|---|---|
   | původní pohádka | `pc`, `stroj`, `album` | `server.git`, `hrad.git` | `linka.pro`, `linka.tsm` | `pc>` |
   | rentgeny (`lekce_*.py`) | `pc`, `stroj` | `server.git` | `linka.tsm` | `pc $`, `~/dilna` |
   | praktická část (`kurz.py`) | `pc`, `stroj` | GitHub / `server.git` | `linka.tsm` | Git Bash, `~/dilna` |

   Návrh: rentgeny generovat z běhu téhož řetězu jako `kurz.py`.
   Fotky okna Git Bash jsou hotové v `screeny/`. Po změně `kurz.py`: `test_kurz.py`, `screeny.py`, `generuj.py`.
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
