# Cvičení ke kurzu gitu

Spusťte `cviceni\priprav.cmd <číslo>`. Otevře příkazový řádek v nové cvičné složce (`%USERPROFILE%\git_cviceni`). Příkazy pište do něj, ne do PowerShellu.

## 2. Hrad na vlastním disku

1. Ve složce <code>pc</code> zjisti, kde bydlí hrad.
2. Zeptej se na novinky a <b>nic</b> si nenech přepsat. Zkontroluj, že <code>linka.txt</code> je pořád stará.
3. Teprve potom novinky stáhni na stůl.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do svého repa

```
git remote -v
```
origin ukazuje na ../hrad.git

```
git fetch
```
stáhne Frantovu fotku

```
git status
```
behind 'origin/main' by 1 commit

```
type linka.txt
```
pořád 300

```
git pull --ff-only
```
Fast-forward

```
type linka.txt
```
teď 350

**Kontrola:** <code>git status -sb</code> ukazuje <code>## main...origin/main</code> bez čísel.

</details>

## 3. Vyvolej a vyřeš konflikt

1. Spoj větev <code>rychle</code> do <code>main</code>.
2. Podívej se na značky v souboru a pak spojení zruš.
3. Spoj znovu, nech v souboru <code>dopravnik = 400</code> a svatbu dokonči.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git merge rychle
```
CONFLICT (content)

```
type linka.txt
```
obě verze a značky

```
git merge --abort
```
všechno zpátky

```
git merge rychle
```
znovu konflikt

```
echo dopravnik = 400> linka.txt
```
přepíše soubor tvým rozhodnutím

```
git add linka.txt
```
konflikt je vyřešen

```
git commit --no-edit
```
vznikne svatební commit

**Kontrola:** <code>git log --oneline --graph</code> ukazuje uzel se dvěma větvemi a <code>git status</code> hlásí čistý strom.

</details>

## 4. Ponk a šuplík

1. Založ větev <code>pokus</code> a udělej v ní commit s novým souborem.
2. Vrať se na <code>main</code> a ověř, že nový soubor zmizel.
3. Rozdělej změnu v <code>linka.txt</code>, schovej ji do šuplíku a zase vytáhni.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git switch -c pokus
```
Switched to a new branch

```
echo filtr> filtr.txt
```
nový soubor

```
git add filtr.txt
```
do krabice

```
git commit -m "Filtr"
```
cvak

```
git switch main
```
a pak dir: filtr.txt tu není

```
echo dopravnik = 999> linka.txt
```
rozdělaná práce

```
git stash
```
čistý stůl

```
git stash pop
```
změna je zpátky

**Kontrola:** <code>git status --short</code> ukazuje <code> M linka.txt</code> a <code>git stash list</code> nic.

</details>

## 5. Ztrať a najdi

1. Smaž poslední commit tvrdým resetem.
2. Ověř, že <code>linka.txt</code> je stará.
3. Zachraň commit zpátky.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git log --oneline
```
dva commity

```
git reset --hard HEAD~1
```
jeden zmizel

```
type linka.txt
```
300

```
git reflog
```
zmizelý commit je tu pořád

```
git reset --hard ORIG_HEAD
```
zpátky

**Kontrola:** <code>git log --oneline</code> ukazuje zase dva commity a v souboru je 350.

</details>

## 10. Spoj dvě kroniky

1. Ve složce <code>pc</code> zkus push a přečti si, proč neprošel.
2. Zjisti, o kolik jsi napřed a pozadu.
3. Spoj obě práce a odešli.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git push
```
rejected (fetch first)

```
git fetch
```
stáhne cizí commit

```
git status -sb
```
[ahead 1, behind 1]

```
git merge --no-edit origin/main
```
spojovací commit

```
git push
```
projde

**Kontrola:** <code>git status -sb</code> je bez čísel a <code>git log --oneline --graph</code> ukazuje obě práce.

</details>
