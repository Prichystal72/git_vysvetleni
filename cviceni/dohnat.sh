#!/bin/sh
# Dohnani kurzu: sh dohnat.sh <cislo kapitoly>. Existujici ~/git_kurz neprepisuje ani nemaze.
[ -n "$1" ] || { echo "Pouziti: sh dohnat.sh cislo_kapitoly"; exit 1; }
[ -e ~/git_kurz ] && { echo "Slozka ~/git_kurz uz existuje. Prejmenuj ji a spust znovu."; exit 1; }
export GIT_EDITOR=true GIT_PAGER=cat
export GIT_SEQUENCE_EDITOR="sed -i -e '2,\$s/^pick/fixup/'"
hotovo() { echo; echo "Hotovo. Remote je lokalni slozka ~/git_kurz/hrad.git. Pokracuj: cd ~/git_kurz/projekt"; exit 0; }
[ "$1" -le 1 ] && hotovo
echo "=== kapitola 1 ==="
git --version
mkdir ~/git_kurz
cd ~/git_kurz
git init -b main projekt
cd projekt
git config user.name "Tvoje Jmeno"
git config user.email "ty@example.com"
git config core.autocrlf false
git config --list --local
echo "dopravnik = 300" > linka.txt
git status
git add linka.txt
git status
git commit -m "Prvni verze"
git log --oneline
git status
echo "dopravnik = 350" > linka.txt
git diff
git add linka.txt
git diff --staged
git commit -m "Dopravnik 350"
echo "zapni vypinac" > navod.txt
git add navod.txt
git commit --amend -m "Dopravnik 350 a navod"
git log --oneline
[ "$1" -le 2 ] && hotovo
echo "=== kapitola 2 ==="
cd ~/git_kurz/projekt
git init -q --bare -b main ~/git_kurz/hrad.git
git remote add origin ../hrad.git
git remote -v
git push -u origin main
git status
cd ..
git clone -c core.autocrlf=false hrad.git kolega
cd kolega
git config user.name "Franta"
git config user.email "franta@example.com"
echo "dopravnik = 400" > linka.txt
git commit -am "Franta: dopravnik 400"
git push
cd ../projekt
git fetch
git status
cat linka.txt
git log --oneline origin/main
git pull --ff-only
cat linka.txt
cd ../kolega
git switch -c pokus
echo "zkouska" > pokus.txt
git add pokus.txt
git commit -m "Pokus"
git push -u origin pokus
cd ../projekt
git fetch
git switch pokus
git switch main
cd ../kolega
git switch main
git branch -D pokus
git push origin --delete pokus
cd ../projekt
git fetch --prune
git branch -vv
git branch -D pokus
[ "$1" -le 3 ] && hotovo
echo "=== kapitola 3 ==="
cd ~/git_kurz/projekt
git switch -c rychlost
echo "dopravnik = 450" > linka.txt
git commit -am "Rychlost 450"
git switch main
git merge rychlost
git switch -c navod
echo "zkontroluj tlak" >> navod.txt
git commit -am "Navod: tlak"
git switch main
echo "pas = 170" > pas.txt
git add pas.txt
git commit -m "Pas"
git merge --no-edit navod
git log --oneline --graph -5
git switch -c rychle
echo "dopravnik = 500" > linka.txt
git commit -am "Rychle 500"
git switch main
echo "dopravnik = 200" > linka.txt
git commit -am "Opatrne 200"
git merge rychle
cat linka.txt
git status
echo "dopravnik = 480" > linka.txt
git add linka.txt
git commit --no-edit
git status
git switch -c rychle2
echo "dopravnik = 600" > linka.txt
git commit -am "Rychle 600"
git switch main
echo "dopravnik = 150" > linka.txt
git commit -am "Opatrne 150"
git merge rychle2
git merge --abort
git status
git merge -X theirs --no-edit rychle2
cat linka.txt
git push
[ "$1" -le 4 ] && hotovo
echo "=== kapitola 4 ==="
cd ~/git_kurz/projekt
git switch -c experiment
echo "filtr" > filtr.txt
git add filtr.txt
git commit -m "Filtr"
git switch main
ls
git switch experiment
ls
git switch main
git branch
git branch --merged
git branch -d rychlost navod rychle rychle2
git switch -
git switch -
git switch --detach HEAD~2
git status
cat linka.txt
git switch main
echo "dopravnik = 999" > linka.txt
echo "nove" > nove.txt
git stash -u
git status
git stash list
git stash pop
git status --short
git restore linka.txt
rm nove.txt
[ "$1" -le 5 ] && hotovo
echo "=== kapitola 5 ==="
cd ~/git_kurz/projekt
echo "omyl" > linka.txt
git restore linka.txt
cat linka.txt
echo "tajne" > heslo.txt
git add heslo.txt
git restore --staged heslo.txt
git status
rm heslo.txt
echo "dopravnik = 900" > linka.txt
git commit -am "Chyba 900"
git revert --no-edit HEAD
git log --oneline -3
echo "pokus" > reset.txt
git add reset.txt
git commit -m "Reset pokus"
git reset --soft HEAD~1
git status
git commit -m "Reset pokus"
git reset --mixed HEAD~1
git status
git add reset.txt
git commit -m "Reset pokus"
git reset --hard HEAD~1
ls
git reflog -3
git reset --hard ORIG_HEAD
ls
echo "smeti" > smeti.tmp
git clean -n
git clean -f
git push
[ "$1" -le 6 ] && hotovo
echo "=== kapitola 6 ==="
cd ~/git_kurz/projekt
git switch experiment
echo "hlidat teplotu" > teplota.txt
git add teplota.txt
git commit -m "Teplota"
git switch main
git cherry-pick experiment
ls
cd ../kolega
git pull
echo "od Franty" > franta.txt
git add franta.txt
git commit -m "Franta: poznamka"
git push
cd ../projekt
echo "ode mne" > ja.txt
git add ja.txt
git commit -m "Moje poznamka"
git pull --rebase
git log --oneline --graph -3
git push
git switch -c drtic
echo "krok prvni" > drt.txt
git add drt.txt
git commit -m "Drt prvni"
echo "krok druhy" >> drt.txt
git commit -am "Drt druhy"
git switch main
git merge --squash drtic
git commit -m "Drtic hotovo"
git branch -D drtic
git tag -a v1.0 -m "Prvni vydani"
git tag
git push origin v1.0
echo "v poradku" > denik.txt
git add denik.txt
git commit -m "Denik dobry"
echo "CHYBA" >> denik.txt
git commit -am "Denik vadny"
echo "dalsi zapis" >> denik.txt
git commit -am "Denik dalsi"
git bisect start HEAD HEAD~2
grep CHYBA denik.txt
git bisect bad
git bisect reset
git log --oneline -3
git diff HEAD~1 --stat
echo "omyl" >> denik.txt
git restore .
git status
git push
[ "$1" -le 7 ] && hotovo
echo "=== kapitola 7 ==="
cd ~/git_kurz/projekt
ls .git
git cat-file -p HEAD
git ls-tree HEAD
git rev-parse HEAD:linka.txt
git cat-file -p HEAD:linka.txt
git count-objects -v
git gc
git count-objects -v
git fsck
sha256sum linka.txt
git switch --detach v1.0
ls
git switch main
sha256sum linka.txt
[ "$1" -le 8 ] && hotovo
echo "=== kapitola 8 ==="
cd ~/git_kurz/projekt
echo "*.log" > .gitignore
echo "zaznam" > beh.log
git status
git add .gitignore
git commit -m "Ignorovat logy"
git check-ignore -v beh.log
echo "docasne" > cache.tmp
git add cache.tmp
git commit -m "Omylem cache"
echo "*.tmp" >> .gitignore
git rm --cached cache.tmp
git add .gitignore
git commit -m "Cache ven"
ls
git mv navod.txt obsluha.txt
git status --short
git commit -m "Prejmenovani"
git rm teplota.txt
git commit -m "Bez teploty"
printf '#!/bin/sh\nexit 1\n' > .git/hooks/pre-commit
echo "zkouska" > celnik.txt
git add celnik.txt
git commit -m "Zakazano"
git status --short
rm .git/hooks/pre-commit
git commit -m "Povoleno"
cd ..
git init -b main satna
cd satna
git config user.name "Tvoje Jmeno"
git config user.email "ty@example.com"
git lfs install --local
git lfs track "*.bin"
echo "velka data" > kufr.bin
git add .gitattributes kufr.bin
git commit -m "Kufr"
git cat-file -p HEAD:kufr.bin
cd ../projekt
git push
[ "$1" -le 9 ] && hotovo
echo "=== kapitola 9 ==="
cd ~/git_kurz/projekt
git log --oneline v1.0..HEAD
git diff --stat v1.0..HEAD
git archive -o ../verze.zip v1.0
ls ..
git bundle create ../balik.bundle --all
cd ..
git clone balik.bundle zbalicku
cd projekt
git blame linka.txt
git log -S "dopravnik = 900" --oneline
git log --diff-filter=D --oneline -- teplota.txt
git restore --source=v1.0 teplota.txt
git add teplota.txt
git commit -m "Teplota zpet"
git grep -n dopravnik
git config alias.graf "log --oneline --graph --all"
git graf -5
git worktree add ../druhy-stul v1.0
ls ../druhy-stul
git worktree list
git worktree remove ../druhy-stul
git push
[ "$1" -le 10 ] && hotovo
echo "=== kapitola 10 ==="
cd ~/git_kurz/projekt
cd ../kolega
git pull
echo "z prace" > prace.txt
git add prace.txt
git commit -m "Z prace"
git push
cd ../projekt
echo "z domova" > domov.txt
git add domov.txt
git commit -m "Z domova"
git push
git bundle create ../zaloha.bundle --all
git bundle verify ../zaloha.bundle
git fetch
git status -sb
git merge --no-edit origin/main
git push
git status -sb
[ "$1" -le 11 ] && hotovo
echo "=== kapitola 11 ==="
cd ~/git_kurz/projekt
git switch -c prestavba
echo "krok A" > kroky.txt
git add kroky.txt
git commit -m "Krok A"
echo "krok B" >> kroky.txt
git commit -am "Krok B"
git switch main
echo "jina prace" > jine.txt
git add jine.txt
git commit -m "Jina prace"
git switch prestavba
git rebase main
git rebase -i main
git log --oneline -2
git switch -c spodni main
echo "spodek" > spodek.txt
git add spodek.txt
git commit -m "Spodek"
git switch -c horni
echo "vrsek" > vrsek.txt
git add vrsek.txt
git commit -m "Vrsek"
git rebase --onto main spodni horni
ls
git switch main
git merge horni
git branch -D prestavba spodni horni
git push
[ "$1" -le 12 ] && hotovo
echo "=== kapitola 12 ==="
cd ~/git_kurz
git init -b main knihovna
cd knihovna
git config user.name "Tvoje Jmeno"
git config user.email "ty@example.com"
echo "ventil" > ventil.txt
git add ventil.txt
git commit -m "Knihovna"
cd ..
git clone projekt dilna
cd dilna
git config user.name "Tvoje Jmeno"
git config user.email "ty@example.com"
git -c protocol.file.allow=always submodule add ../knihovna lib
git commit -m "Pridana knihovna"
git submodule status
cd ~/git_kurz/projekt
git notes add -m "Overeno na stroji"
git log -1
git switch -c oprava
echo "oprava" > oprava.txt
git add oprava.txt
git commit -m "Oprava"
git format-patch -1 -o ../posta
git switch main
git am --keep-cr ../posta/0001-Oprava.patch
git update-ref refs/heads/zalozni HEAD~1
git branch
git branch -D zalozni oprava
cd ..
git clone --depth 1 --no-local projekt melky
git -C melky log --oneline
cd projekt
git push
hotovo
