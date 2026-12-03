# Git do posledního bajtu

Animovaná prezentace se zvukem (díl 1: 55 snímků, asi 23 minut; celkem 6 dílů): jak git funguje, co fyzicky leží v `.git`,
jak objekty rozbalit a zachránit soubory (`priklad/vytahni.py` je vytáhne i bez gitu), proč se na stroj nenosí soubory na flashce a co se stane při návratu na starý commit (TwinCAT 2).

## Díly

| Díl | Soubor | Obsah |
|---|---|---|
| 1 | `prezentace/index.html` | základy, co je v `.git`, server, stroj, návrat v čase, záchrana |
| 2 | `prezentace/dil2.html` | konflikty textu a binárek, cherry-pick, soubor z větve, pull --rebase, štítky, amend, úklid, stash -u, historie |
| 3 | `prezentace/dil3.html` | vykopnout soubor (rm --cached), pravidla .gitignore, drcení commitů (squash), lokální a vzdálené repo |
| 4 | `prezentace/dil4.html` | bisect (ručně i se skriptem), hooky (pre-commit, commit-msg, proč necestují), binárka v hex editoru |
| 5 | `prezentace/dil5.html` | Git LFS: lístek v commitu, šatna `.git/lfs`, past na PC bez git-lfs, zámky |
| 6 | `prezentace/dil6.html` | finty do práce: co se změnilo od nahrání, describe, archive (ZIP), bundle pro stroj bez sítě, obnova smazaného, grep, aliasy |

Obrázky v `prezentace/obrazky/` jsou z lokální AI (`claude_zaklad/nastroje/ai.py obraz`).

## Spuštění

Otevřít `prezentace/index.html` (nebo `dil2.html`, `dil3.html`) v prohlížeči. Nic se neinstaluje.
Mezerník = pauza, šipky = ručně, nabídka dole = skok na snímek.

## Úpravy (potřeba Python)

| Složka | Co v ní je |
|---|---|
| `prezentace/snimky*/` | HTML snímků po kapitolách (`snimky2` = díl 2, `snimky3` = díl 3) |
| `prezentace/scenar*/` | komentář: jedna věta = jeden krok `data-k` |
| `prezentace/audio/` | vygenerovaný zvuk |
| `priklad/` | skripty cvičných repozitářů a jejich skutečné výstupy `vystupy.txt` |

```powershell
python priklad/vytvor_priklad.py        # cvicna repa v docasne slozce -> priklad/vystupy.txt, vystupy2.txt .. vystupy4.txt (dily 4-6)
python prezentace/sestav.py             # index.html, scenar.js a zmenene mp3
python prezentace/sestav.py --bez-zvuku
```

`index.html` a `scenar.js` jsou generované, neupravovat ručně. Zvuk potřebuje `pip install edge-tts`
a internet (na službu Microsoft se posílá jen text komentáře).
