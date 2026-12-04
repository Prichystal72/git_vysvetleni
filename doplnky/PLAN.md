# Plán doplnění pohádky o gitu (2026-12-04, čeká na schválení)

## 1. Stav
- GitHub `main` = tento počítač = `44e513d` (4. 12. 01:52). Domácí neodeslaná práce tady **není**.
- Hotovo: kapitoly 1–9 (asi 44 min zvuku), přílohy `bajt.html` a `dil2–6.html`, skripty cvičných repozitářů se skutečnými výstupy.
- Na tomto PC chybí `edge-tts`, proto zvuk vznikne doma.

## 2. Co je špatně nebo slabé
| Kde | Problém |
|---|---|
| konce kapitol | shrnutí říká „jak si to ověřit“, ale není to technický rozbor příkazů |
| `k2-fetch`, `k2-pull`, `k3-*` | není vidět, co se změnilo ve složce a v `.git` a odkud se vzal nový obsah souboru |
| `k6-konec`, `k9-konec` | stejný nadpis „pohádky je konec“, po kapitole 6 ale pohádka pokračuje |
| `k6-mapa` | „všech šest kapitol“, je jich devět |
| `k6-prepinace`, `k6-pomlcky` | jsou až za shrnutím |
| `k7`, `k9-shrnuti` | k7 shrnutí nemá, k9 ho má bez ukázky výstupu |

## 3. Co chybí (hledáno v sestavených kapitolách 1–9)
- **Základ:** `commit --amend` (je jen v příloze).
- **Větve a server:** `branch -u` a upstream, `remote prune`, `fetch --prune/--all`, `push --delete`, `push --tags`, odeslání jiné větve, `--force-with-lease` důkladně, `ORIG_HEAD`, `packed-refs`, `refs/remotes`.
- **Spojování:** `rebase`, `rebase -i`, `rebase --onto`, `merge -X ours/theirs`, strategie, octopus, `merge-base`, `rerere`.
- **Denní práce:** `add -p`, `stash apply/drop/branch`, `mv`, `clean -n/-d/-x` důkladně, úrovně `config`.
- **Pokročilé:** `submodule`, `subtree`, `sparse-checkout`, `clone --depth/--filter`, `format-patch`/`am`/`apply`, `range-diff`, `notes`, `rev-parse`, `update-ref`, `filter-repo`, `maintenance`, podpisy.

**Tento seznam není úplný** (vznikl z paměti a hledáním vybraných výrazů). Git 2.48.1 má 176 příkazů, z toho 46 hlavních uživatelských, a jen ty od `add` po `grep` mají dohromady zhruba 400 přepínačů. Úplnost proto zajistí soupis vygenerovaný z gitu, viz 3.1.

### 3.1 Úplný soupis příkazů a přepínačů

- `priklad/soupis.py` načte z nainstalovaného gitu všechny příkazy a ke každému všechny přepínače (nápověda `-h` a dokumentace), nic se nepíše z paměti.
- `tahak.html`: každý příkaz a **každý přepínač** s českým popisem, hledání v prohlížeči, tisk.
- Každý příkaz dostane úroveň:

| Úroveň | Co dostane |
|---|---|
| 1 – denní práce | lekce, rentgen, karta, cvičení |
| 2 – pokročilé | lekce a karta s příkladem |
| 3 – vzácné a vnitřní (plumbing, servery, převody ze SVN apod.) | jen řádek v taháku |

- Kontrola: skript vypíše, který příkaz nebo přepínač nemá popis. Hotovo je, až je výpis prázdný.
- Ve videu a snímcích nebudou všechny přepínače, jen ty s praktickým významem. Všechny budou v taháku.

## 4. Jak to udělám

### 4.1 „Rentgen“ příkazu (hlavní novinka)
Skript v cvičném repu vyfotí stav, spustí příkaz, vyfotí znovu a ukáže rozdíl. Vše ze skutečného běhu.

| Místo | Před → po |
|---|---|
| pracovní složka | soubory, velikost, otisk, u textu i obsah |
| index | `ls-files -s` |
| `.git` | `HEAD`, `refs/heads`, `refs/remotes`, `FETCH_HEAD`, `ORIG_HEAD`, nové objekty a balíky |
| server | jeho větve |
| graf | `log --graph --all` |

K tomu řetěz, který vysvětlí změnu obsahu: **větev → commit → tree → blob → rozbalený soubor na stole**.

### 4.2 Karta příkazu na konci lekce (technicky, postavy jen jako připomínka)
1. Co dělá a varianty. 2. Co čte a co zapisuje. 3. Co se stane se soubory. 4. Větve před a po. 5. Kdy odmítne. 6. Jak to vrátit.

### 4.3 Nové lekce (příběh pokračuje)
| Pořadí | Lekce | Kam |
|---|---|---|
| A | Rentgen: Ptalka, Kopírka, Bouchal (fetch, pull, push, remote, upstream) | kap. 2 |
| A | Rentgen: Svatba (merge všechny druhy, konflikt, `MERGE_HEAD`, stupně 1/2/3) | kap. 3 |
| A | Rentgen: Ponky a Guma (switch, restore, reset, revert, stash) | kap. 4, 5 |
| A | **Dvě kroniky:** jak spojit `main` doma a na GitHubu | nová kap. 10 |
| B | Přestěhovaná svatba (`rebase`, `-i`, `--onto`, `rerere`) | nová kap. 11 |
| B | Rentgen: init, add, commit, amend, clone, cherry-pick, tag | kap. 1, 6 |
| C | Pokročilá kouzla (zbytek bodu 3) | nová kap. 12 |
| C | Tahák: všechny příkazy a přepínače (viz 3.1) | `tahak.html` |

### 4.4 Co se doplní do každé stávající kapitoly
Každá kapitola 1–9 dostane na konec (před závěr): **rentgen → kartu příkazů → „Teď ty“**.

| Kap. | Rentgen a karta | Další doplnění | Cvičení „Teď ty“ | Pořadí |
|---|---|---|---|---|
| 1 | `init`, `status`, `add`, `commit` | `diff`, `diff --staged`, `commit --amend`, `add -p`, `config` | založit repo, dvě fotky, opravit zprávu | B |
| 2 | `remote`, `push`, `clone`, `fetch`, `pull` | upstream, `--prune`, `--all`, `push --delete`, `--tags` | „hrad“ jako složka na disku, dva klony, fetch a pull | A |
| 3 | `merge` (ff, no-ff, ff-only, abort) | `-X ours/theirs`, `merge-base` | vyvolat a vyřešit konflikt | A |
| 4 | `branch`, `switch`, `checkout`, `stash` | `stash apply/drop/branch` | větev, rozdělaná práce, šuplík | A |
| 5 | `restore`, `revert`, `reset`, `reflog` | `clean -n/-d/-x`, `ORIG_HEAD` | smazat commit a zachránit ho | A |
| 6 | `cherry-pick`, `pull --rebase`, squash, `tag`, `bisect` | přepínače přesunout před shrnutí, opravit závěr a mapu | najít vadný commit přes `bisect` | B |
| 7 | `cat-file`, `ls-tree`, `gc`, `fsck` | chybějící shrnutí | najít v `.git` objekt svého souboru | C |
| 8 | `.gitignore`, `rm --cached`, hooky, LFS | `check-ignore`, `.gitattributes` | ignorovat soubor, napsat hook | C |
| 9 | `archive`, `bundle`, `blame`, `log -S`, `worktree` | ukázka výstupu ve shrnutí | přenést repo přes bundle | C |
| 10–12 | nové lekce mají totéž od začátku | | | A–C |

### 4.5 Cvičení „Teď ty“ na vlastním PC
- Snímek **„Zastav a vyzkoušej“**: zadání, příkazy po jednom, co má účastník vidět.
- Potom snímek s řešením a kontrolou („tvůj `git status` má říkat…“).
- Prezentace se na zadání **sama zastaví** a pokračuje až po stisku mezerníku. Ve videu zazní „zastav si video“ a zadání zůstane stát 10 s.
- `cviceni/priprav.cmd <číslo kapitoly>` připraví na účastníkově PC čisté cvičné repo v nové složce. Potřebuje jen git, na existující repa nesahá a jde spustit znovu.
- `cviceni/cviceni.md`: všechna zadání a řešení pro tisk.
- Zadání i příkazy před předáním projdu skutečným během.

## 5. Co dostane domácí Claude
Jen **nové soubory**, existující neměním:

```
doplnky/
  START.md        postup pro domácího Clauda krok za krokem
  STAV.md         co je hotové, co zbývá, další vývoj
  snimky/         nové snímky
  scenar/         komentář (jedna věta = jeden krok)
  obrazky.md      zadání obrázků pro lokální AI (do té doby náhradní emoji)
  vloz.py         vloží snímky do kapitol podle id (před závěr), doplní auto-pauzu do přehrávače, jde spustit opakovaně
cviceni/          priprav.cmd a cviceni.md pro účastníky
  opravy.md       opravy z bodu 2
priklad/rentgen.py   nová cvičná repa -> priklad/vystupy5.txt (staré otisky se nezmění)
video/export.py      export pro YouTube
```

Doma pak: `vloz.py` → vygenerovat obrázky → `sestav.py` (zvuk) → `export.py`.
Před předáním tady vše vyzkouším na **kopii** repa (`sestav.py --bez-zvuku`, kontrola přetékání snímků).

## 6. Export na YouTube (`video/export.py`)
- Snímá prezentaci po krocích v prohlížeči (včetně animací), skládá přes `ffmpeg`.
- Výstup: MP4 1920×1080, 30 fps, H.264 + AAC, hlas i zvukové efekty ve správném čase.
- Navíc: titulky `.srt`, časy kapitol do popisu videa, náhledový obrázek.
- Volby: jedna kapitola / vše. Nahrání na YouTube uděláte ručně.
- Potřebuje Python, `playwright`, `ffmpeg`. Dlouhý export (odhad hodiny pro vše).

**Před zveřejněním ověřit:** licence modelu, kterym vznikla `znelka.mp3` (lokalni AI, `ai.py hudba`, varianta hrad), podmínky použití hlasu z `edge-tts`, zda smí být ve videu logo EPT a firemní reálie.

## 7. Spojení GitHub a domácího `main`
- Pracuji ve větvi `priprava/rentgen`, na `main` nesahám. Domácí push tím nic nezablokuje.

**Doma, krok 1** – zjistit stav:
```
git status -sb
```
**Krok 2** – záloha celého repa do jednoho souboru (mimo složku repa):
```
git bundle create ../git_vysvetleni_zaloha.bundle --all
```
**Krok 3** – odeslat domácí práci (pokud zase selže, uložit celé chybové hlášení):
```
git push origin main
```
**Krok 4** – stáhnout moji přípravu:
```
git fetch origin
```
**Krok 5** – spojit:
```
git merge origin/priprava/rentgen
```
Přidávám jen nové soubory, konflikt se proto nečeká. Kroky 4 a 5 fungují i tehdy, když krok 3 selže.

Proč push neprošel, nevím. Rozhodne chybové hlášení z kroku 3.

## 8. Pořadí práce po „pracuj“
1. `START.md` a `STAV.md` (aby šlo kdykoli přerušit a pokračovat doma).
2. `rentgen.py`, lekce A včetně karet a cvičení.
3. `vloz.py`, test na kopii.
4. `export.py`, zkušební video jedné kapitoly.
5. Lekce B, pak C.
6. Commit do `priprava/rentgen` a push větve.

Po každém bodu commit a aktualizace `STAV.md`.

## 9. K odsouhlasení
- Plán a pořadí A → B → C.
- Push větve `priprava/rentgen` na GitHub (bez něj se to domů nedostane).
- Opravy z bodu 2 provede domácí Claude (doporučuji), ne já tady.
