# Git jako pohádka

Animovaná prezentace se zvukem: git vysvětlený jako dětská pohádka (Pepa, Gitík a kouzelné album), se skutečnými výstupy
gitu, českým překladem toho, co git píše, shrnutím „jak si to ověřit“ a vtipnými zvukovými efekty.

## Kapitoly

| Kapitola | Soubor | Obsah |
|---|---|---|
| 0 | `prezentace/kapitola0.html` | instalace, Git Bash, GitHub, SSH klíč, stažení kurzu |
| 1 | `prezentace/index.html` | init, status, add, commit |
| 2 | `prezentace/kapitola2.html` | remote, push, clone, fetch, pull, odmítnutý push |
| 3 | `prezentace/kapitola3.html` | merge a jeho možnosti, rozjetá linie (ahead/behind), konflikty textu i binárek |
| 4 | `prezentace/kapitola4.html` | checkout vs. switch (Git 2.23), větve, detached HEAD, stash |
| 5 | `prezentace/kapitola5.html` | restore, revert, reset soft/mixed/hard, reflog |
| 6 | `prezentace/kapitola6.html` | cherry-pick, pull --rebase, squash, tag, bisect, přepínače (`.`, `-`, `--`, `~`, `..`) |
| 7 | `prezentace/kapitola7.html` | v reálu: TwinCAT, flashka, bajty v `.git`, důkaz SHA-256, záchrana |
| 8 | `prezentace/kapitola8.html` | .gitignore, rm --cached, hooky, LFS |
| 9 | `prezentace/kapitola9.html` | tag..HEAD, archive, bundle, blame, log -S, worktree |

Příloha (původní podrobné díly): `bajt.html` (do posledního bajtu), `dil2.html` až `dil6.html`.

Obrázky v `prezentace/obrazky/` jsou z lokální AI (`claude_zaklad/nastroje/ai.py obraz`).

## Spuštění

Otevřít `prezentace/index.html` v prohlížeči, další kapitoly jsou odkazem na konci každé. Nic se neinstaluje.
Mezerník = pauza, šipky = ručně, nabídka dole = skok na snímek.

## Úpravy (potřeba Python)

| Složka | Co v ní je |
|---|---|
| `prezentace/snimky1/`, `snimky_k2/` … `snimky_k9/` | HTML snímků kapitol 1–9 (`snimky`, `snimky2`–`6` = příloha) |
| `prezentace/scenar*/` | komentář: jedna věta = jeden krok `data-k` |
| `prezentace/audio/` | vygenerovaný zvuk; `audio/efekty/` = zvukové efekty z `prezentace/efekty.py` |
| `priklad/` | skripty cvičných repozitářů a jejich skutečné výstupy `vystupy.txt` |

```powershell
python priklad/vytvor_priklad.py        # cvicna repa v docasne slozce -> priklad/vystupy.txt, vystupy2.txt .. vystupy4.txt (dily 4-6)
python prezentace/sestav.py             # vsechny stranky, scenare a zmenene mp3
python prezentace/efekty.py             # zvukove efekty (numpy + ffmpeg)
python prezentace/sestav.py --bez-zvuku
```

`index.html` a `scenar.js` jsou generované, neupravovat ručně. Zvuk potřebuje `pip install edge-tts`
a internet (na službu Microsoft se posílá jen text komentáře).
