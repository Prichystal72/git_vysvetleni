# Pro domácího Clauda: jak doplňky zapracovat

Přečti i [STAV.md](STAV.md) (co je hotové) a [PLAN.md](PLAN.md) (záměr). Platí pravidla z `CLAUDE.md` v kořeni.

Tahle větev (`priprava/rentgen`) přidává **jen nové soubory**. Stávající snímky změní až `vloz.py`.

## 0. Spojení s domácí prací (dělej jako první)

1. `git status -sb` – domácí práce musí být commitnutá.
2. `git bundle create ../git_vysvetleni_zaloha.bundle --all` – záloha.
3. `git push origin main` – když selže, ukaž uživateli celé hlášení a vyřeš příčinu (v práci není známá).
4. `git fetch origin`
5. `git merge origin/priprava/rentgen`

Konflikt se nečeká. Kdyby nastal v `priklad/vystupy5.txt` (doma už takový soubor existuje), přejmenuj výstup v `generuj.py`.

## 1. Vložení do prezentace

```
python doplnky/generuj.py
python doplnky/vloz.py
python prezentace/sestav.py
python doplnky/kontrola.py
```

- `generuj.py` pouští skutečný git v dočasné složce. Mění jen `doplnky/snimky`, `doplnky/scenar`, `cviceni/` a `priklad/vystupy5.txt`.
- V cvičení 12 se používá `git am --keep-cr` (bez toho na Windows patch s CRLF neprojde). Varování `quoted CRLF detected` je v pořádku.
- `vloz.py` jde spouštět opakovaně. Upraví `sablona.html`, `prezentace.js`, `sestav.py` (nové kapitoly) a snímky kapitol. Když nenajde místo pro úpravu, skončí s hlášením – uprav ručně.
- `sestav.py` bez `--bez-zvuku` vyrobí zvuk nových vět (`edge-tts`).
- `kontrola.py` (`pip install playwright`, použije Chrome) musí hlásit `s problémem 0`.
- Pokud domácí práce mezitím přidala vlastní kapitolu 10–12, změň čísla v `lekce_*.py` a `NOVE` ve `vloz.py`. Totéž id snímků: nové začínají `r<číslo kapitoly>-`.

## 2. Potom

1. Poslechni nové věty. Špatnou výslovnost doplň do `VYSLOVNOST` v `sestav.py`.
2. Opravy starých snímků dělá `vloz.py` sám, viz [opravy.md](opravy.md); zkontroluj, že nevypsal `POZOR`.
3. Vygeneruj obrázky podle [obrazky.md](obrazky.md) (nepovinné).
4. Video: `python video/export.py 2 --sekund 60` na zkoušku, pak `python video/export.py` (hodiny; `--pokracovat` naváže po přerušení).
5. Tahák: `python doplnky/soupis.py` -> `doplnky/tahak.html`, popisy doplňuj do `popisy_cs.txt`.
6. Aktualizuj `README.md` a `CLAUDE.md`.

## Úpravy obsahu

Snímky neupravuj v `doplnky/snimky` (generují se). Uprav `doplnky/lekce_*.py` a spusť znovu kroky z bodu 1.
Komentář tvrdí, co se v tabulce změnilo – po úpravě lekce ho porovnej s `priklad/vystupy5.txt` a se snímkem.
