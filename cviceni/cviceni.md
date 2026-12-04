# Praktická část kurzu

Jedno vlastní repo od kapitoly 1 do 12. Příkazy piš do **Git Bash**, po jednom. `ADRESA` nahraď adresou svého repa.

Ztratil ses? `sh cviceni/dohnat.sh <číslo kapitoly>` vytvoří stav na začátku té kapitoly.

## Kapitola 1

### Zkontroluj instalaci

verze gitu – uvidíš `git version`

```
git --version
```

**Co se změnilo:** Nic se nemění, jen čteš.

**Když to dopadne jinak:** <code>command not found</code>: Git for Windows není nainstalovaný.

### Založ si vlastní repo

složka na celý kurz

```
mkdir ~/dilna
```

vejdi do ní

```
cd ~/dilna
```

tvoje repo – uvidíš `Initialized empty Git repository`

```
git init -b main pc
```

vejdi do repa

```
cd pc
```

**Co se změnilo:** Vznikla složka <code>pc</code> a v ní skrytá složka <code>.git</code>.

**Když to dopadne jinak:** <code>mkdir</code> hlásí, že složka existuje: kurz už jsi začal. Starou složku přejmenuj.

### Řekni Gitíkovi, kdo jsi

svoje jméno

```
git config user.name "Tvoje Jmeno"
```

svůj e-mail

```
git config user.email "ty@example.com"
```

git nebude měnit konce řádků

```
git config core.autocrlf false
```

kontrola – uvidíš `user.name=Tvoje Jmeno`

```
git config --list --local
```

**Co se změnilo:** Zapsalo se do <code>.git/config</code>, jen pro tohle repo.

### Zeptej se na stav

soubory linky z pohádky – uvidíš `Hotovo`

```
bash ~/kurz/cviceni/priprav.sh 1
```

zeptej se – uvidíš `Untracked files`

```
git status
```

**Co se změnilo:** Soubory leží ve working tree. Git je vidí, ale nesleduje.

**Když to dopadne jinak:** <code>No such file</code>: stáhni soubory kurzu podle dílu 0.

### Přidej soubory do stage

všechno do stage

```
git add .
```

znovu se zeptej – uvidíš `Changes to be committed`

```
git status
```

**Co se změnilo:** Obsah je uložený v <code>.git</code> a zapsaný v indexu. <code>linka.log</code> tam není, je ignorovaný.

**Když to dopadne jinak:** Chceš soubor vyndat? <code>git rm --cached linka.tsm</code> a pak znovu <code>git add linka.tsm</code>.

### Udělej první commit

cvak – uvidíš `root-commit`

```
git commit -m "Prvni verze linky"
```

historie – uvidíš `Prvni verze linky`

```
git log --oneline
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** Vznikla branch <code>main</code> s prvním commitem. Tvoje číslo commitu bude jiné než na snímcích.

**Když to dopadne jinak:** <code>Author identity unknown</code>: vrať se ke jménu a e-mailu.

### Zrychli dopravník a porovnej

druhá verze z pohádky – uvidíš `Hotovo`

```
bash ~/kurz/cviceni/priprav.sh 2
```

working tree proti stage – uvidíš `Velo="250"`

```
git diff linka.tsm
```

do stage

```
git add .
```

stage proti commitu – uvidíš `linka.pro`

```
git diff --staged --stat
```

druhý commit

```
git commit -m "Zrychlen dopravnik na 250"
```

**Co se změnilo:** V historii jsou dva commity.

**Když to dopadne jinak:** Prázdný <code>git diff</code> po <code>add</code> je správně.

### Přidej snímač a oprav commit

třetí verze z pohádky – uvidíš `Hotovo`

```
bash ~/kurz/cviceni/priprav.sh 3
```

do stage

```
git add .
```

třetí commit

```
git commit -m "Pridan snimac a jeho knihovna"
```

zapomenutý návod

```
echo "zapni vypinac" > poznamky.txt
```

do stage

```
git add poznamky.txt
```

přibalit do posledního commitu

```
git commit --amend --no-edit
```

pořád tři commity – uvidíš `Pridan snimac a jeho knihovna`

```
git log --oneline
```

**Co se změnilo:** Poslední commit nahradil nový s jiným číslem a stejnou zprávou.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

zničený soubor

```
echo "omyl" > linka.tsm
```

totéž co git restore linka.tsm

```
git checkout -- linka.tsm
```

je zpátky – uvidíš `Dopravnik`

```
cat linka.tsm
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.

## Kapitola 2

### Založ si repo na GitHubu

vejdi do svého repa

```
cd ~/dilna/pc
```

ADRESA = tvoje repo, git@github.com:UZIVATEL/REPO.git

```
git remote add origin ADRESA
```

kontrola – uvidíš `origin`

```
git remote -v
```

**Co se změnilo:** Do <code>.git/config</code> se zapsala adresa. Nic se ještě neposlalo.

**Když to dopadne jinak:** Bez GitHubu: <code>git init --bare -b main ../server.git</code> a místo ADRESA dej <code>../server.git</code>.

### Pošli svou práci na hrad

odeslat a nastavit upstream – uvidíš `set up to track`

```
git push -u origin main
```

kontrola – uvidíš `up to date`

```
git status
```

**Co se změnilo:** Na GitHubu obnov stránku repa: jsou tam tvoje soubory.

**Když to dopadne jinak:** <code>Permission denied (publickey)</code>: na GitHubu chybí SSH klíč.

### Naklonuj kolegu Frantu

do složky kurzu

```
cd ..
```

druhá kopie téhož repa – uvidíš `Cloning into 'stroj'`

```
git clone -c core.autocrlf=false ADRESA stroj
```

teď jsi Franta

```
cd stroj
```

jeho jméno

```
git config user.name "Franta"
```

jeho e-mail

```
git config user.email "franta@example.com"
```

**Co se změnilo:** Máš dvě samostatné kopie: <code>pc</code> a <code>stroj</code>.

**Když to dopadne jinak:** Bez GitHubu: místo ADRESA dej <code>server.git</code>.

### Franta něco opraví

změna u Franty

```
sed -b -i 's/Velo="[0-9]*"/Velo="400"/' linka.tsm
```

commit

```
git commit -am "Franta: dopravnik 400"
```

na hrad – uvidíš `main -> main`

```
git push
```

zpátky jsi to ty

```
cd ../pc
```

**Co se změnilo:** Hrad má commit, který tvoje <code>pc</code> ještě nemá.

### Zeptej se na novinky

stáhnout, nic nepřepsat

```
git fetch
```

jak jsi na tom – uvidíš `behind`

```
git status
```

soubor je pořád starý – uvidíš `250`

```
cat linka.tsm
```

co má hrad – uvidíš `Franta`

```
git log --oneline origin/main
```

**Co se změnilo:** Posunula se jen <code>origin/main</code>. Working tree je netknutý.

### Stáhni novinky i na stůl

stáhnout a posunout – uvidíš `Fast-forward`

```
git pull --ff-only
```

teď je nový – uvidíš `400`

```
cat linka.tsm
```

**Co se změnilo:** Posunula se <code>main</code> a přepsal se <code>linka.tsm</code>.

### Nová branch od kolegy

jsi Franta

```
cd ../stroj
```

nová branch

```
git switch -c pokus
```

soubor

```
echo "zkouska" > pokus.txt
```

do stage

```
git add pokus.txt
```

commit

```
git commit -m "Pokus"
```

na hrad – uvidíš `pokus -> pokus`

```
git push -u origin pokus
```

jsi to ty

```
cd ../pc
```

novinky – uvidíš `origin/pokus`

```
git fetch
```

přepni na ni – uvidíš `set up to track`

```
git switch pokus
```

a zpátky

```
git switch main
```

**Co se změnilo:** Máš vlastní branch <code>pokus</code> napojenou na <code>origin/pokus</code>.

### Kolega branch smaže

jsi Franta

```
cd ../stroj
```

pryč z pokus

```
git switch main
```

smaže svou

```
git branch -D pokus
```

smaže na hradě – uvidíš `[deleted]`

```
git push origin --delete pokus
```

jsi to ty

```
cd ../pc
```

ukliď přihrádky

```
git fetch --prune
```

tvoje pokus osiřela – uvidíš `gone`

```
git branch -vv
```

ukliď i ji – uvidíš `Deleted branch`

```
git branch -D pokus
```

**Co se změnilo:** Zbyla zase jen <code>main</code>.

**Když to dopadne jinak:** <code>[deleted]</code> už mohl uklidit sám push; to nevadí.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

totéž co git switch -c postaru-2 – uvidíš `Switched to a new branch`

```
git checkout -b postaru-2
```

totéž co git switch main – uvidíš `Switched to branch 'main'`

```
git checkout main
```

ukliď – uvidíš `Deleted branch`

```
git branch -d postaru-2
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.

### Postup pro GitHub

**1. Účet.** Založ si účet na github.com a přihlas se.

**2. Prázdné repo.** Na webu vpravo nahoře + a New repository. Zadej jméno, zvol Private. Nezaškrtávej README, .gitignore ani licenci – repo musí být prázdné.

**3. Klíč.** Jen když ještě žádný nemáš (na dotaz o přepsání odpověz n). Dotazy potvrď Enterem, heslo ke klíči je doporučené.

```
ssh-keygen -t ed25519 -C "tvuj@email"
```

**4. Veřejná část.** Vypiš a zkopíruj celý řádek. Soubor bez .pub nikomu neposílej.

```
cat ~/.ssh/id_ed25519.pub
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

## Kapitola 3

### Merge bez svatby

vejdi do svého repa

```
cd ~/dilna/pc
```

nová branch

```
git switch -c rychlost
```

změna

```
sed -b -i 's/Velo="[0-9]*"/Velo="450"/' linka.tsm
```

commit

```
git commit -am "Rychlost 450"
```

zpět

```
git switch main
```

sloučit – uvidíš `Fast-forward`

```
git merge rychlost
```

**Co se změnilo:** <code>main</code> se jen posunula, nový commit nevznikl.

### Opravdová svatba

nová branch

```
git switch -c navod
```

doplnit návod

```
echo "zkontroluj tlak" >> poznamky.txt
```

commit

```
git commit -am "Navod: tlak"
```

zpět

```
git switch main
```

jiný soubor

```
echo "pas = 170" > pas.txt
```

do stage

```
git add pas.txt
```

linie se rozjely

```
git commit -m "Pas"
```

sloučit – uvidíš `Merge made`

```
git merge --no-edit navod
```

podívej se na uzel

```
git log --oneline --graph -5
```

**Co se změnilo:** Vznikl merge commit se dvěma rodiči.

**Když to dopadne jinak:** Otevřel se editor <code>vim</code>: napiš <code>:wq</code> a Enter.

### Vyvolej konflikt

nová branch

```
git switch -c rychle
```

Franta chce rychle

```
sed -b -i 's/Velo="[0-9]*"/Velo="500"/' linka.tsm
```

commit

```
git commit -am "Rychle 500"
```

zpět

```
git switch main
```

ty chceš pomalu

```
sed -b -i 's/Velo="[0-9]*"/Velo="200"/' linka.tsm
```

commit

```
git commit -am "Opatrne 200"
```

střet – uvidíš `CONFLICT`

```
git merge rychle
```

značky v souboru – uvidíš `<<<<<<< HEAD`

```
cat linka.tsm
```

co se po tobě chce – uvidíš `both modified`

```
git status
```

**Co se změnilo:** Merge stojí v půlce. Commit ještě nevznikl.

**Když to dopadne jinak:** Nic nepanikař, na dalším kroku ho vyřešíš.

### Rozhodni konflikt

vezmi svou verzi (bez značek)

```
git checkout --ours linka.tsm
```

tvoje rozhodnutí

```
sed -b -i 's/Velo="[0-9]*"/Velo="480"/' linka.tsm
```

vyřešeno

```
git add linka.tsm
```

dokončit merge

```
git commit --no-edit
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** Konflikt je uzavřený merge commitem.

### Uteč z konfliktu

nová branch

```
git switch -c rychle2
```

změna

```
sed -b -i 's/Velo="[0-9]*"/Velo="600"/' linka.tsm
```

commit

```
git commit -am "Rychle 600"
```

zpět

```
git switch main
```

jiná změna

```
sed -b -i 's/Velo="[0-9]*"/Velo="150"/' linka.tsm
```

commit

```
git commit -am "Opatrne 150"
```

střet – uvidíš `CONFLICT`

```
git merge rychle2
```

útěk

```
git merge --abort
```

jako před merge – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** Všechno je jako před pokusem o merge.

### Nech vyhrát druhou stranu

sporná místa vyhraje rychle2 – uvidíš `Merge made`

```
git merge -X theirs --no-edit rychle2
```

výsledek vždy zkontroluj – uvidíš `600`

```
cat linka.tsm
```

odeslat vše – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Hrad má celou kapitolu 3.

## Kapitola 4

### Nový ponk

vejdi do svého repa

```
cd ~/dilna/pc
```

nová branch – uvidíš `Switched to a new branch`

```
git switch -c zkouska-rychlost
```

nový soubor

```
echo "filtr" > filtr.txt
```

do stage

```
git add filtr.txt
```

commit

```
git commit -m "Filtr"
```

**Co se změnilo:** Commit je jen v <code>zkouska-rychlost</code>.

### Sleduj, jak se mění složka

na main

```
git switch main
```

filtr.txt tu není

```
ls
```

na zkouska-rychlost

```
git switch zkouska-rychlost
```

a je zpátky – uvidíš `filtr.txt`

```
ls
```

zůstaň na main

```
git switch main
```

**Co se změnilo:** Přepnutí branch přepisuje soubory ve working tree.

### Ukliď ponky

seznam – uvidíš `zkouska-rychlost`

```
git branch
```

co už je sloučené – uvidíš `rychlost`

```
git branch --merged
```

smazat sloučené – uvidíš `Deleted branch`

```
git branch -d rychlost navod rychle rychle2
```

**Co se změnilo:** Zbyly <code>main</code> a <code>zkouska-rychlost</code>. Commity se smazáním branch neztratily.

### Tlačítko zpět

na předchozí branch

```
git switch -
```

a zase zpět – uvidíš `Switched to branch 'main'`

```
git switch -
```

**Co se změnilo:** Pomlčka znamená „kde jsem byl předtím“.

### Cesta do minulosti

o dva commity zpět – uvidíš `HEAD is now at`

```
git switch --detach HEAD~2
```

odpojená hlava – uvidíš `HEAD detached`

```
git status
```

starý obsah

```
cat linka.tsm
```

co teď leží ve složce – uvidíš `sha256`

```
bash ~/kurz/cviceni/vypis.sh
```

zpátky do přítomnosti

```
git switch main
```

**Co se změnilo:** Nic se neztratilo, jen ses díval jinam.

### Schovej rozdělanou práci

rozdělaná změna

```
sed -b -i 's/Velo="[0-9]*"/Velo="999"/' linka.tsm
```

nový soubor

```
echo "nove" > nove.txt
```

všechno do stash – uvidíš `Saved working directory`

```
git stash -u
```

čisto – uvidíš `working tree clean`

```
git status
```

co je ve stash – uvidíš `stash@{0}`

```
git stash list
```

**Co se změnilo:** Working tree je čistý, změny leží ve stash.

### Vytáhni ji zpátky

obnovit a vyhodit ze stash – uvidíš `Dropped`

```
git stash pop
```

změny jsou zpět – uvidíš `linka.tsm`

```
git status --short
```

ukliď změnu

```
git restore linka.tsm
```

a nový soubor

```
rm nove.txt
```

**Co se změnilo:** Stash je prázdný a working tree čistý.

## Kapitola 5

### Guma

vejdi do svého repa

```
cd ~/dilna/pc
```

zničený soubor

```
echo "omyl" > linka.tsm
```

vrátit z indexu

```
git restore linka.tsm
```

je zpátky – uvidíš `Dopravnik`

```
cat linka.tsm
```

**Co se změnilo:** Neuložená změna je nenávratně pryč.

### Vyndej ze stage

tohle commitnout nechceš

```
echo "tajne" > heslo.txt
```

omylem do stage

```
git add heslo.txt
```

vyndat

```
git restore --staged heslo.txt
```

jen untracked – uvidíš `Untracked files`

```
git status
```

ukliď

```
rm heslo.txt
```

**Co se změnilo:** Soubor na disku zůstal, zmizel jen ze stage.

### Protikouzlo

chyba

```
sed -b -i 's/Velo="[0-9]*"/Velo="900"/' linka.tsm
```

commit

```
git commit -am "Chyba 900"
```

opačný commit – uvidíš `Revert`

```
git revert --no-edit HEAD
```

chyba i oprava – uvidíš `Chyba 900`

```
git log --oneline -3
```

**Co se změnilo:** Historie zůstala celá, soubor je opravený.

### Tři síly resetu

soubor

```
echo "pokus" > reset.txt
```

do stage

```
git add reset.txt
```

commit

```
git commit -m "Reset pokus"
```

commit zrušen

```
git reset --soft HEAD~1
```

soubor ve stage – uvidíš `Changes to be committed`

```
git status
```

znovu

```
git commit -m "Reset pokus"
```

commit i stage

```
git reset --mixed HEAD~1
```

soubor untracked – uvidíš `Untracked files`

```
git status
```

**Co se změnilo:** <code>soft</code> nechá stage, <code>mixed</code> jen working tree.

### Smaž a zachraň

do stage

```
git add reset.txt
```

commit

```
git commit -m "Reset pokus"
```

smazat i ze složky – uvidíš `HEAD is now at`

```
git reset --hard HEAD~1
```

reset.txt je pryč

```
ls
```

ale reflog si pamatuje – uvidíš `reset: moving`

```
git reflog -3
```

zpátky – uvidíš `HEAD is now at`

```
git reset --hard ORIG_HEAD
```

reset.txt je tady – uvidíš `reset.txt`

```
ls
```

**Co se změnilo:** Commitnutá práce se dá zachránit, necommitnutá ne.

### Vymeť smetí

nepořádek

```
echo "smeti" > smeti.tmp
```

nejdřív nanečisto – uvidíš `Would remove smeti.tmp`

```
git clean -n
```

teprve teď doopravdy – uvidíš `Removing smeti.tmp`

```
git clean -f
```

odeslat – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Co smaže <code>clean</code>, git nevrátí.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

zničený soubor

```
echo "omyl" > linka.tsm
```

totéž co git restore linka.tsm

```
git checkout -- linka.tsm
```

je zpátky – uvidíš `Dopravnik`

```
cat linka.tsm
```

jako git restore --source=HEAD~1 --staged --worktree linka.tsm

```
git checkout HEAD~1 -- linka.tsm
```

a zpátky z posledního commitu

```
git checkout HEAD -- linka.tsm
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.

## Kapitola 6

### Utrhni třešeň

vejdi do svého repa

```
cd ~/dilna/pc
```

na zkouska-rychlost

```
git switch zkouska-rychlost
```

oprava

```
echo "hlidat teplotu" > teplota.txt
```

do stage

```
git add teplota.txt
```

commit

```
git commit -m "Teplota"
```

na main

```
git switch main
```

jen poslední commit – uvidíš `Teplota`

```
git cherry-pick zkouska-rychlost
```

teplota ano, filtr ne – uvidíš `teplota.txt`

```
ls
```

**Co se změnilo:** Do <code>main</code> se zkopíroval jeden commit.

### Zip na silnici

jsi Franta

```
cd ../stroj
```

nejdřív dorovnat

```
git pull
```

jeho práce

```
echo "od Franty" > franta.txt
```

do stage

```
git add franta.txt
```

commit

```
git commit -m "Franta: poznamka"
```

na hrad – uvidíš `main -> main`

```
git push
```

jsi to ty

```
cd ../pc
```

tvoje práce

```
echo "ode mne" > ja.txt
```

do stage

```
git add ja.txt
```

commit

```
git commit -m "Moje poznamka"
```

tvůj commit nahoru – uvidíš `Successfully rebased`

```
git pull --rebase
```

rovná linie

```
git log --oneline --graph -3
```

odeslat – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Historie je bez merge commitu.

### Drtič

nová branch

```
git switch -c drtic
```

první krok

```
echo "krok prvni" > drt.txt
```

do stage

```
git add drt.txt
```

commit

```
git commit -m "Drt prvni"
```

druhý krok

```
echo "krok druhy" >> drt.txt
```

commit

```
git commit -am "Drt druhy"
```

zpět

```
git switch main
```

jen změny – uvidíš `Squash commit`

```
git merge --squash drtic
```

jeden commit

```
git commit -m "Drtic hotovo"
```

ukliď – uvidíš `Deleted branch`

```
git branch -D drtic
```

**Co se změnilo:** Dva commity se slily do jednoho.

### Zlatá hvězda

anotovaný tag

```
git tag -a v1.0 -m "Prvni vydani"
```

seznam – uvidíš `v1.0`

```
git tag
```

tag se posílá zvlášť – uvidíš `new tag`

```
git push origin v1.0
```

**Co se změnilo:** Na GitHubu je tag vidět u repa v části Tags.

### Detektiv půlí

dobrý stav

```
echo "v poradku" > denik.txt
```

do stage

```
git add denik.txt
```

commit

```
git commit -m "Denik dobry"
```

tady vznikne vada

```
echo "CHYBA" >> denik.txt
```

commit

```
git commit -am "Denik vadny"
```

a práce pokračuje

```
echo "dalsi zapis" >> denik.txt
```

commit

```
git commit -am "Denik dalsi"
```

špatný je teď, dobrý před dvěma – uvidíš `Bisecting`

```
git bisect start HEAD HEAD~2
```

je tu vada? – uvidíš `CHYBA`

```
grep CHYBA denik.txt
```

ano, je – uvidíš `is the first`

```
git bisect bad
```

konec pátrání

```
git bisect reset
```

**Co se změnilo:** Git ukázal na commit <code>Denik vadny</code>.

**Když to dopadne jinak:** Kdyby <code>grep</code> nic nevypsal, odpovídá se <code>git bisect good</code>.

### Přepínače v praxi

poslední tři – uvidíš `Denik dalsi`

```
git log --oneline -3
```

co změnil poslední commit – uvidíš `denik.txt`

```
git diff HEAD~1 --stat
```

nechtěná změna

```
echo "omyl" >> denik.txt
```

tečka = všechno v této složce

```
git restore .
```

čisto – uvidíš `working tree clean`

```
git status
```

odeslat – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Hrad je zase aktuální.

## Kapitola 7

### Podívej se do kabely

vejdi do svého repa

```
cd ~/dilna/pc
```

co Gitík nosí – uvidíš `objects/`

```
ls -1F .git
```

uložené objekty

```
find .git/objects -type f
```

commit zevnitř – uvidíš `tree`

```
git cat-file -p HEAD
```

seznam souborů – uvidíš `blob`

```
git ls-tree HEAD
```

**Co se změnilo:** Jen čteš, nic se nemění.

### Obsah přímo z objektu

číslo obsahu

```
git rev-parse HEAD:linka.tsm
```

celý soubor – uvidíš `Dopravnik`

```
git cat-file -p HEAD:linka.tsm
```

**Co se změnilo:** V <code>.git</code> je uložený celý soubor, ne rozdíl.

### Ukliď kabelu

před – uvidíš `count:`

```
git count-objects -v
```

zabalit

```
git gc
```

po – uvidíš `in-pack:`

```
git count-objects -v
```

**Co se změnilo:** Objekty se přesunuly do balíku. Historie je stejná.

### Zkontroluj zdraví

kontrola všech objektů

```
git fsck
```

**Co se změnilo:** Žádné <code>error</code> ani <code>missing</code> = repo je v pořádku. Řádky <code>dangling</code> nevadí.

### Stroj času a důkaz

otisk teď, opiš si začátek – uvidíš `linka.tsm`

```
sha256sum linka.tsm
```

do minulosti – uvidíš `HEAD is now at`

```
git switch --detach v1.0
```

tehdejší soubory, velikosti a otisky – uvidíš `sha256`

```
bash ~/kurz/cviceni/vypis.sh
```

zpátky

```
git switch main
```

stejný otisk jako na začátku – uvidíš `linka.tsm`

```
sha256sum linka.tsm
```

**Co se změnilo:** Po návratu jsou soubory bajt po bajtu stejné.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

totéž co git switch -c postaru-7 – uvidíš `Switched to a new branch`

```
git checkout -b postaru-7
```

totéž co git switch main – uvidíš `Switched to branch 'main'`

```
git checkout main
```

ukliď – uvidíš `Deleted branch`

```
git branch -d postaru-7
```

zničený soubor

```
echo "omyl" > linka.tsm
```

totéž co git restore linka.tsm

```
git checkout -- linka.tsm
```

je zpátky – uvidíš `Dopravnik`

```
cat linka.tsm
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.

## Kapitola 8

### Vyhazovač

vejdi do svého repa

```
cd ~/dilna/pc
```

pravidla z pohádky – uvidíš `*.log`

```
cat .gitignore
```

nezvaný host

```
echo "zaznam" > beh.log
```

beh.log tu není – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>beh.log</code> je na disku, ale git ho nevidí.

### Proč ho vyhodil

které pravidlo – uvidíš `.gitignore:1`

```
git check-ignore -v beh.log
```

**Co se změnilo:** Vypíše soubor, řádek a pravidlo.

### Už je uvnitř

dočasný soubor

```
echo "docasne" > cache.tmp
```

omylem

```
git add cache.tmp
```

commit

```
git commit -m "Omylem cache"
```

pravidlo nestačí

```
echo "*.tmp" >> .gitignore
```

přestat sledovat – uvidíš `rm 'cache.tmp'`

```
git rm --cached cache.tmp
```

pravidlo

```
git add .gitignore
```

commit

```
git commit -m "Cache ven"
```

soubor na disku zůstal – uvidíš `cache.tmp`

```
ls
```

**Co se změnilo:** Git soubor nesleduje, disk si ho nechal.

### Přejmenuj a smaž

přejmenovat

```
git mv poznamky.txt obsluha.txt
```

git to pozná – uvidíš `poznamky.txt -> obsluha.txt`

```
git status --short
```

commit

```
git commit -m "Prejmenovani"
```

smazat ze složky i ze sledování – uvidíš `rm 'teplota.txt'`

```
git rm teplota.txt
```

commit

```
git commit -m "Bez teploty"
```

**Co se změnilo:** Obě změny jsou v historii a jdou vrátit.

### Postav celníka

hook, který vždy odmítne

```
printf '#!/bin/sh\nexit 1\n' > .git/hooks/pre-commit
```

soubor

```
echo "zkouska" > celnik.txt
```

do stage

```
git add celnik.txt
```

neprojde

```
git commit -m "Zakazano"
```

pořád jen ve stage – uvidíš `A  celnik.txt`

```
git status --short
```

celník domů

```
rm .git/hooks/pre-commit
```

teď projde – uvidíš `Povoleno`

```
git commit -m "Povoleno"
```

**Co se změnilo:** Hook je jen u tebe, klonováním se nepřenáší.

**Když to dopadne jinak:** Commit „Zakazano“ prošel: zkontroluj příkaz printf.

### Šatna na velké kufry

bokem, ať nezatížíš hlavní repo

```
cd ..
```

cvičné repo

```
git init -b main satna
```

vejdi

```
cd satna
```

jméno

```
git config user.name "Tvoje Jmeno"
```

e-mail

```
git config user.email "ty@example.com"
```

zapnout LFS – uvidíš `initialized`

```
git lfs install --local
```

co patří do šatny – uvidíš `Tracking`

```
git lfs track "*.bin"
```

kufr

```
echo "velka data" > kufr.bin
```

do stage

```
git add .gitattributes kufr.bin
```

commit

```
git commit -m "Kufr"
```

v gitu je jen lísteček – uvidíš `git-lfs`

```
git cat-file -p HEAD:kufr.bin
```

zpět

```
cd ../pc
```

odeslat hlavní repo – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Skutečný obsah drží LFS, v historii je ukazatel.

**Když to dopadne jinak:** <code>git: 'lfs' is not a git command</code>: chybí Git LFS.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

zničený soubor

```
echo "omyl" > linka.tsm
```

totéž co git restore linka.tsm

```
git checkout -- linka.tsm
```

je zpátky – uvidíš `Dopravnik`

```
cat linka.tsm
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.

## Kapitola 9

### Co se změnilo od vydání

vejdi do svého repa

```
cd ~/dilna/pc
```

commity po v1.0 – uvidíš `Povoleno`

```
git log --oneline v1.0..HEAD
```

dotčené soubory – uvidíš `changed`

```
git diff --stat v1.0..HEAD
```

**Co se změnilo:** Jen čteš.

### Zabal verzi

zip bez historie

```
git archive -o ../verze.zip v1.0
```

je vedle repa – uvidíš `verze.zip`

```
ls ..
```

**Co se změnilo:** Zip obsahuje jen soubory verze v1.0.

### Holubice

celé repo do souboru

```
git bundle create ../balik.bundle --all
```

o složku výš

```
cd ..
```

obnovit ze souboru – uvidíš `Cloning into 'zbalicku'`

```
git clone balik.bundle zbalicku
```

zpět

```
cd pc
```

**Co se změnilo:** Takhle se repo přenese na stroj bez sítě.

### Stopař

kdo změnil řádek – uvidíš `Dopravnik`

```
git blame linka.tsm
```

kde se hodnota objevila a zmizela – uvidíš `Chyba 900`

```
git log -S 'Velo="900"' --oneline
```

**Co se změnilo:** Jen čteš.

### Vrať smazaný soubor

kdy zmizel – uvidíš `Bez teploty`

```
git log --diff-filter=D --oneline -- teplota.txt
```

vzít z v1.0

```
git restore --source=v1.0 teplota.txt
```

do stage

```
git add teplota.txt
```

commit

```
git commit -m "Teplota zpet"
```

**Co se změnilo:** Smazaný soubor je zpátky jako nový commit.

### Hledání a zkratky

hledat v souborech – uvidíš `linka.tsm`

```
git grep -n Dopravnik
```

vlastní zkratka

```
git config alias.graf "log --oneline --graph --all"
```

a použít ji – uvidíš `Teplota zpet`

```
git graf -5
```

**Co se změnilo:** Zkratka je v <code>.git/config</code>.

### Dva stoly naráz

druhá složka – uvidíš `HEAD is now at`

```
git worktree add ../druhy-stul v1.0
```

stará verze vedle – uvidíš `linka.tsm`

```
ls ../druhy-stul
```

obě složky – uvidíš `druhy-stul`

```
git worktree list
```

ukliď

```
git worktree remove ../druhy-stul
```

odeslat – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Hlavní složka se po celou dobu nezměnila.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

zničený soubor

```
echo "omyl" > linka.tsm
```

totéž co git restore linka.tsm

```
git checkout -- linka.tsm
```

je zpátky – uvidíš `Dopravnik`

```
cat linka.tsm
```

jako git restore --source=HEAD~1 --staged --worktree linka.tsm

```
git checkout HEAD~1 -- linka.tsm
```

a zpátky z posledního commitu

```
git checkout HEAD -- linka.tsm
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.

## Kapitola 10

### Vyrob dvě kroniky

vejdi do svého repa

```
cd ~/dilna/pc
```

jsi Franta (práce)

```
cd ../stroj
```

dorovnat

```
git pull
```

změna v práci

```
echo "z prace" > prace.txt
```

do stage

```
git add prace.txt
```

commit

```
git commit -m "Z prace"
```

na hrad – uvidíš `main -> main`

```
git push
```

jsi doma

```
cd ../pc
```

změna doma

```
echo "z domova" > domov.txt
```

do stage

```
git add domov.txt
```

commit

```
git commit -m "Z domova"
```

pošťák se vrací – uvidíš `rejected`

```
git push
```

**Co se změnilo:** Odmítnutý push nic nezměnil ani u tebe, ani na hradě.

### Nejdřív záloha

vše do souboru

```
git bundle create ../zaloha.bundle --all
```

ověřit – uvidíš `is okay`

```
git bundle verify ../zaloha.bundle
```

**Co se změnilo:** Kdyby se spojování nepovedlo, máš z čeho obnovit.

### Podívej se na rozcestí

stáhnout

```
git fetch
```

obě strany – uvidíš `ahead 1, behind 1`

```
git status -sb
```

**Co se změnilo:** Posunula se jen <code>origin/main</code>.

### Spoj a odešli

sloučit – uvidíš `Merge made`

```
git merge --no-edit origin/main
```

teď projde – uvidíš `main -> main`

```
git push
```

bez ahead i behind – uvidíš `## main...origin/main`

```
git status -sb
```

**Co se změnilo:** Obě práce jsou v jedné historii.

**Když to dopadne jinak:** Konflikt: vyřeš ho jako v kapitole 3.

## Kapitola 11

### Přestěhuj branch

vejdi do svého repa

```
cd ~/dilna/pc
```

nová branch

```
git switch -c prestavba
```

první krok

```
echo "krok A" > kroky.txt
```

do stage

```
git add kroky.txt
```

commit

```
git commit -m "Krok A"
```

druhý krok

```
echo "krok B" >> kroky.txt
```

commit

```
git commit -am "Krok B"
```

zpět

```
git switch main
```

main jde dál

```
echo "jina prace" > jine.txt
```

do stage

```
git add jine.txt
```

commit

```
git commit -m "Jina prace"
```

na branch

```
git switch prestavba
```

přenést na konec main – uvidíš `Successfully rebased`

```
git rebase main
```

**Co se změnilo:** Commity A a B mají nová čísla a stojí nad <code>main</code>.

### Slij dva commity

v Notepadu přepiš u druhého řádku pick na fixup, ulož, zavři – uvidíš `Successfully rebased`

```
git -c sequence.editor=notepad rebase -i main
```

z A a B je jeden – uvidíš `Krok A`

```
git log --oneline -2
```

**Co se změnilo:** Zůstal commit „Krok A“ s obsahem obou kroků.

**Když to dopadne jinak:** Chceš to zrušit? Smaž v Notepadu všechny řádky.

### Vezmi jen kus

spodní branch

```
git switch -c spodni main
```

soubor

```
echo "spodek" > spodek.txt
```

do stage

```
git add spodek.txt
```

commit

```
git commit -m "Spodek"
```

nad ní další

```
git switch -c horni
```

soubor

```
echo "vrsek" > vrsek.txt
```

do stage

```
git add vrsek.txt
```

commit

```
git commit -m "Vrsek"
```

jen horní commit na main – uvidíš `Successfully rebased`

```
git rebase --onto main spodni horni
```

vrsek ano, spodek ne – uvidíš `vrsek.txt`

```
ls
```

zpět

```
git switch main
```

převzít – uvidíš `Fast-forward`

```
git merge horni
```

ukliď – uvidíš `Deleted branch`

```
git branch -D prestavba spodni horni
```

odeslat – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Do <code>main</code> se dostal jen „Vrsek“.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

totéž co git switch -c postaru-11 – uvidíš `Switched to a new branch`

```
git checkout -b postaru-11
```

totéž co git switch main – uvidíš `Switched to branch 'main'`

```
git checkout main
```

ukliď – uvidíš `Deleted branch`

```
git branch -d postaru-11
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.

## Kapitola 12

### Cizí knihovna uvnitř

do složky kurzu

```
cd ~/dilna
```

repo knihovny

```
git init -b main knihovna
```

vejdi

```
cd knihovna
```

jméno

```
git config user.name "Tvoje Jmeno"
```

e-mail

```
git config user.email "ty@example.com"
```

soubor knihovny

```
echo "ventil" > ventil.txt
```

do stage

```
git add ventil.txt
```

commit

```
git commit -m "Knihovna"
```

zpět

```
cd ..
```

cvičná kopie – uvidíš `Cloning into 'pokusy'`

```
git clone pc pokusy
```

vejdi

```
cd pokusy
```

jméno

```
git config user.name "Tvoje Jmeno"
```

e-mail

```
git config user.email "ty@example.com"
```

vložit knihovnu – uvidíš `Cloning into`

```
git -c protocol.file.allow=always submodule add ../knihovna lib
```

commit

```
git commit -m "Pridana knihovna"
```

na jakém je commitu – uvidíš `lib`

```
git submodule status
```

**Co se změnilo:** V historii je jen číslo commitu knihovny, ne její soubory.

### Lísteček ke commitu

zpět do hlavního repa

```
cd ~/dilna/pc
```

poznámka

```
git notes add -m "Overeno na stroji"
```

je u commitu – uvidíš `Overeno na stroji`

```
git log -1
```

**Co se změnilo:** Číslo commitu se nezměnilo.

### Změna na flashce

nová branch

```
git switch -c oprava
```

soubor

```
echo "oprava" > oprava.txt
```

do stage

```
git add oprava.txt
```

commit

```
git commit -m "Oprava"
```

commit do souboru – uvidíš `0001-Oprava.patch`

```
git format-patch -1 -o ../posta
```

na main

```
git switch main
```

ze souboru commit – uvidíš `Applying: Oprava`

```
git am --keep-cr ../posta/0001-Oprava.patch
```

**Co se změnilo:** Commit se přenesl jako soubor.

**Když to dopadne jinak:** <code>patch does not apply</code>: <code>git am --abort</code>.

### Jmenovka ručně

zapsat ref

```
git update-ref refs/heads/zalozni HEAD~1
```

je tam – uvidíš `zalozni`

```
git branch
```

ukliď – uvidíš `Deleted branch`

```
git branch -D zalozni oprava
```

**Co se změnilo:** Branch je jen soubor s číslem commitu.

### Mělký klon

o složku výš

```
cd ..
```

jen poslední commit – uvidíš `Cloning into 'melky'`

```
git clone --depth 1 --no-local pc melky
```

jeden řádek – uvidíš `Oprava`

```
git -C melky log --oneline
```

zpět

```
cd pc
```

a naposledy odeslat – uvidíš `main -> main`

```
git push
```

**Co se změnilo:** Máš za sebou celý kurz na vlastním repu.

### Totéž postaru: checkout

do svého repa

```
cd ~/dilna/pc
```

totéž co git switch -c postaru-12 – uvidíš `Switched to a new branch`

```
git checkout -b postaru-12
```

totéž co git switch main – uvidíš `Switched to branch 'main'`

```
git checkout main
```

ukliď – uvidíš `Deleted branch`

```
git branch -d postaru-12
```

čisto – uvidíš `working tree clean`

```
git status
```

**Co se změnilo:** <code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. <code>switch</code> a <code>restore</code> jsou od gitu 2.23.
