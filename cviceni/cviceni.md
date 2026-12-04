# Cvičení ke kurzu gitu

Spusťte `cviceni\priprav.cmd <číslo>`. Otevře příkazový řádek v nové cvičné složce (`%USERPROFILE%\git_cviceni`). Příkazy pište do něj, ne do PowerShellu.

## 1. První fotky

1. V prázdném repu vytvoř soubor a vyfoť ho.
2. Změň ho a podívej se na rozdíl.
3. Vyfoť změnu a pak oprav zprávu posledního commitu.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
echo ahoj> pozdrav.txt
```
nový soubor

```
git add pozdrav.txt
```
do krabice

```
git commit -m "Pozdrav"
```
cvak

```
echo nazdar> pozdrav.txt
```
změna

```
git diff
```
-ahoj +nazdar

```
git commit -am "Zmena"
```
druhá fotka

```
git commit --amend -m "Jiny pozdrav"
```
opravená zpráva

**Kontrola:** <code>git log --oneline</code> ukazuje dva commity, horní se jmenuje Jiny pozdrav.

</details>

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

## 6. Najdi vadný commit

1. Repo má šest commitů. V jednom se do <code>linka.txt</code> dostalo <code>CHYBA</code>.
2. Najdi ho pomocí <code>git bisect</code>.
3. Bisect ukonči.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git bisect start HEAD HEAD~5
```
špatná je teď, dobrá první

```
type linka.txt
```
je tam CHYBA?

```
git bisect good  /  git bisect bad
```
odpovídej, dokud nenajde viníka

```
git bisect reset
```
zpátky na main

**Kontrola:** Git napíše <code>... is the first bad commit</code> a pod tím <code>Verze 4</code>.

</details>

## 7. Najdi svůj soubor v kabele

1. Zjisti číslo seznamu a obsahu souboru <code>linka.txt</code>.
2. Vypiš obsah přímo z objektu.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git cat-file -p HEAD
```
řádek tree

```
git ls-tree HEAD
```
řádek blob

```
git rev-parse HEAD:linka.txt
```
číslo obsahu

```
git cat-file -p HEAD:linka.txt
```
dopravnik = 300

**Kontrola:** Číslo z <code>rev-parse</code> je stejné jako u řádku blob v <code>ls-tree</code>.

</details>

## 8. Vyhoď nezvaného hosta

1. Zjisti, proč git sleduje <code>tmp.log</code>, i když je v gitignore.
2. Přestaň ho sledovat, ale nesmaž ho.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git ls-files
```
tmp.log je sledovaný

```
git rm --cached tmp.log
```
vyřadit

```
git commit -m "Log ven"
```
cvak

```
dir
```
soubor na disku je

```
git status --short
```
nic

**Kontrola:** <code>git ls-files</code> už <code>tmp.log</code> neukazuje, ale <code>dir</code> ano.

</details>

## 9. Přenes repo bez sítě

1. Zabal repo do jednoho souboru.
2. Naklonuj ho do složky <code>kopie</code>.

<details><summary>Řešení</summary>

```
cd pc
```
vejdi do repa

```
git bundle create ../balik.bundle --all
```
zabalit

```
cd ..
```
o složku výš

```
git clone balik.bundle kopie
```
obnovit

```
git -C kopie log --oneline
```
stejná historie

**Kontrola:** Číslo commitu v <code>kopie</code> je stejné jako v <code>pc</code>.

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

## 11. Přestěhuj větev

1. Přenes větev <code>navod</code> na konec <code>main</code>.
2. Prohlédni graf před a po.
3. Vrať to zpátky.

<details><summary>Řešení</summary>

```
cd pc
```
stojíš na větvi navod

```
git log --oneline --graph --all
```
rozcestí

```
git rebase main
```
Successfully rebased

```
git log --oneline --graph --all
```
rovná linie

```
git reset --keep ORIG_HEAD
```
zpátky

```
git log --oneline --graph --all
```
zase rozcestí

**Kontrola:** Po posledním kroku má commit Navod stejné číslo jako na začátku.

</details>

## 12. Změna na flashce

1. Z commitu ve větvi <code>oprava</code> udělej soubor.
2. Použij ho na <code>main</code>.

<details><summary>Řešení</summary>

```
cd pc
```
stojíš na main

```
git format-patch -1 oprava -o ../posta
```
vznikne 0001-Oprava.patch

```
git am --keep-cr ../posta/0001-Oprava.patch
```
Applying: Oprava

```
type linka.txt
```
dopravnik = 320

**Kontrola:** <code>git log --oneline</code> na main ukazuje commit Oprava.

</details>

## 13. Od prázdné složky po vlastní remote

1. Založ repo <code>projekt</code>, nastav jméno a udělej první commit.
2. Založ vlastní remote <code>muj-hrad.git</code>, připoj ho a pošli tam commit.
3. Naklonuj ho jako <code>druhy-pc</code>, udělej tam změnu a v <code>projekt</code> ji stáhni.

<details><summary>Řešení</summary>

```
git init -b main projekt
```
nové repo

```
cd projekt
```
vejdi do něj

```
git config user.name "Jan Novak"
```
svoje jméno

```
git config user.email "jan@example.com"
```
svůj e-mail

```
echo ahoj> readme.txt
```
první soubor

```
git add readme.txt
```
do stage

```
git commit -m "Prvni verze"
```
první commit

```
cd ..
```
o složku výš

```
git init --bare -b main muj-hrad.git
```
vlastní remote

```
cd projekt
```
zpět do repa

```
git remote add origin ../muj-hrad.git
```
adresa

```
git push -u origin main
```
odeslat

```
cd ..
```
o složku výš

```
git clone muj-hrad.git druhy-pc
```
druhý počítač

```
cd druhy-pc
```
vejdi

```
git config user.name "Jan Novak"
```
svoje jméno

```
git config user.email "jan@example.com"
```
svůj e-mail

```
echo navic>> readme.txt
```
změna

```
git commit -am "Z druheho PC"
```
commit

```
git push
```
odeslat

```
cd ..\projekt
```
zpět na první

```
git pull
```
stáhnout

**Kontrola:** <code>type readme.txt</code> v <code>projekt</code> ukáže oba řádky.

</details>

### Pokračování: vlastní repo na GitHubu

Dělej ve složce `projekt`. Na veřejný ani soukromý GitHub nenahrávej firemní data bez svolení.

**1. Účet.** Založ si účet na github.com a přihlas se.

**2. Prázdné repo.** Na webu vpravo nahoře + a New repository. Zadej jméno, zvol Private. Nezaškrtávej README, .gitignore ani licenci – repo musí být prázdné.

**3. Klíč.** Jen když ještě žádný nemáš (na dotaz o přepsání odpověz n). Dotazy potvrď Enterem, heslo ke klíči je doporučené.

```
ssh-keygen -t ed25519 -C "tvuj@email"
```

**4. Veřejná část.** Vypiš a zkopíruj celý řádek. Soubor bez .pub nikomu neposílej.

```
type %USERPROFILE%\.ssh\id_ed25519.pub
```

**5. Vložit na GitHub.** Settings → SSH and GPG keys → New SSH key, vlož řádek a ulož.

**6. Ověřit.** Poprvé potvrď yes. Správná odpověď začíná Hi a tvým jménem.

```
ssh -T git@github.com
```

**7. Adresa.** Ve složce svého repa. Místo UZIVATEL a REPO dej svoje.

```
git remote add github git@github.com:UZIVATEL/REPO.git
```

**8. Odeslat.** Potom obnov stránku repa na webu a uvidíš své soubory.

```
git push -u github main
```

