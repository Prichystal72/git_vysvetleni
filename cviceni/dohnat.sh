#!/bin/sh
# Dohnani kurzu: sh dohnat.sh <cislo kapitoly>. Existujici ~/dilna neprepisuje ani nemaze.
[ -n "$1" ] || { echo "Pouziti: sh dohnat.sh cislo_kapitoly"; exit 1; }
[ -e ~/dilna ] && { echo "Slozka ~/dilna uz existuje. Prejmenuj ji a spust znovu."; exit 1; }
KURZ="$(cd "$(dirname "$0")" && pwd)"
export GIT_EDITOR=true GIT_PAGER=cat
export GIT_SEQUENCE_EDITOR="sed -i -e '2,\$s/^pick/fixup/'"
hotovo() { echo; echo "Hotovo. Remote je lokalni slozka ~/dilna/server.git. Pokracuj: cd ~/dilna/pc"; exit 0; }
[ "$1" -le 1 ] && hotovo
echo "=== kapitola 1 ==="
git --version
mkdir ~/dilna
cd ~/dilna
git init -b main pc
cd pc
git config user.name "Tvoje Jmeno"
git config user.email "ty@example.com"
git config core.autocrlf false
git config --list --local
bash "$KURZ"/priprav.sh 1
git status
git add .
git status
git commit -m "Prvni verze linky"
git log --oneline
git status
bash "$KURZ"/priprav.sh 2
git diff linka.tsm
git add .
git diff --staged --stat
git commit -m "Zrychlen dopravnik na 250"
bash "$KURZ"/priprav.sh 3
git add .
git commit -m "Pridan snimac a jeho knihovna"
echo "zapni vypinac" > poznamky.txt
git add poznamky.txt
git commit --amend --no-edit
git log --oneline
cd ~/dilna/pc
echo "omyl" > linka.tsm
git checkout -- linka.tsm
cat linka.tsm
git status
[ "$1" -le 2 ] && hotovo
echo "=== kapitola 2 ==="
cd ~/dilna/pc
git init -q --bare -b main ~/dilna/server.git
git remote add origin ../server.git
git remote -v
git push -u origin main
git status
cd ..
git clone -c core.autocrlf=false server.git stroj
cd stroj
git config user.name "Franta"
git config user.email "franta@example.com"
sed -b -i 's/Velo="[0-9]*"/Velo="400"/' linka.tsm
git commit -am "Franta: dopravnik 400"
git push
cd ../pc
git fetch
git status
cat linka.tsm
git log --oneline origin/main
git pull --ff-only
cat linka.tsm
cd ../stroj
git switch -c pokus
echo "zkouska" > pokus.txt
git add pokus.txt
git commit -m "Pokus"
git push -u origin pokus
cd ../pc
git fetch
git switch pokus
git switch main
cd ../stroj
git switch main
git branch -D pokus
git push origin --delete pokus
cd ../pc
git fetch --prune
git branch -vv
git branch -D pokus
cd ~/dilna/pc
git checkout -b postaru-2
git checkout main
git branch -d postaru-2
git status
[ "$1" -le 3 ] && hotovo
echo "=== kapitola 3 ==="
cd ~/dilna/pc
git switch -c rychlost
sed -b -i 's/Velo="[0-9]*"/Velo="450"/' linka.tsm
git commit -am "Rychlost 450"
git switch main
git merge rychlost
git switch -c navod
echo "zkontroluj tlak" >> poznamky.txt
git commit -am "Navod: tlak"
git switch main
echo "pas = 170" > pas.txt
git add pas.txt
git commit -m "Pas"
git merge --no-edit navod
git log --oneline --graph -5
git switch -c rychle
sed -b -i 's/Velo="[0-9]*"/Velo="500"/' linka.tsm
git commit -am "Rychle 500"
git switch main
sed -b -i 's/Velo="[0-9]*"/Velo="200"/' linka.tsm
git commit -am "Opatrne 200"
git merge rychle
cat linka.tsm
git status
git checkout --ours linka.tsm
sed -b -i 's/Velo="[0-9]*"/Velo="480"/' linka.tsm
git add linka.tsm
git commit --no-edit
git status
git switch -c rychle2
sed -b -i 's/Velo="[0-9]*"/Velo="600"/' linka.tsm
git commit -am "Rychle 600"
git switch main
sed -b -i 's/Velo="[0-9]*"/Velo="150"/' linka.tsm
git commit -am "Opatrne 150"
git merge rychle2
git merge --abort
git status
git merge -X theirs --no-edit rychle2
cat linka.tsm
git push
[ "$1" -le 4 ] && hotovo
echo "=== kapitola 4 ==="
cd ~/dilna/pc
git switch -c zkouska-rychlost
echo "filtr" > filtr.txt
git add filtr.txt
git commit -m "Filtr"
git switch main
ls
git switch zkouska-rychlost
ls
git switch main
git branch
git branch --merged
git branch -d rychlost navod rychle rychle2
git switch -
git switch -
git switch --detach HEAD~2
git status
cat linka.tsm
bash "$KURZ"/vypis.sh
git switch main
sed -b -i 's/Velo="[0-9]*"/Velo="999"/' linka.tsm
echo "nove" > nove.txt
git stash -u
git status
git stash list
git stash pop
git status --short
git restore linka.tsm
rm nove.txt
[ "$1" -le 5 ] && hotovo
echo "=== kapitola 5 ==="
cd ~/dilna/pc
echo "omyl" > linka.tsm
git restore linka.tsm
cat linka.tsm
echo "tajne" > heslo.txt
git add heslo.txt
git restore --staged heslo.txt
git status
rm heslo.txt
sed -b -i 's/Velo="[0-9]*"/Velo="900"/' linka.tsm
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
cd ~/dilna/pc
echo "omyl" > linka.tsm
git checkout -- linka.tsm
cat linka.tsm
git checkout HEAD~1 -- linka.tsm
git checkout HEAD -- linka.tsm
git status
[ "$1" -le 6 ] && hotovo
echo "=== kapitola 6 ==="
cd ~/dilna/pc
git switch zkouska-rychlost
echo "hlidat teplotu" > teplota.txt
git add teplota.txt
git commit -m "Teplota"
git switch main
git cherry-pick zkouska-rychlost
ls
cd ../stroj
git pull
echo "od Franty" > franta.txt
git add franta.txt
git commit -m "Franta: poznamka"
git push
cd ../pc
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
cd ~/dilna/pc
ls -1F .git
find .git/objects -type f
git cat-file -p HEAD
git ls-tree HEAD
git rev-parse HEAD:linka.tsm
git cat-file -p HEAD:linka.tsm
git count-objects -v
git gc
git count-objects -v
git fsck
sha256sum linka.tsm
git switch --detach v1.0
bash "$KURZ"/vypis.sh
git switch main
sha256sum linka.tsm
cd ~/dilna/pc
git checkout -b postaru-7
git checkout main
git branch -d postaru-7
echo "omyl" > linka.tsm
git checkout -- linka.tsm
cat linka.tsm
git status
[ "$1" -le 8 ] && hotovo
echo "=== kapitola 8 ==="
cd ~/dilna/pc
cat .gitignore
echo "zaznam" > beh.log
git status
git check-ignore -v beh.log
echo "docasne" > cache.tmp
git add cache.tmp
git commit -m "Omylem cache"
echo "*.tmp" >> .gitignore
git rm --cached cache.tmp
git add .gitignore
git commit -m "Cache ven"
ls
git mv poznamky.txt obsluha.txt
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
cd ../pc
git push
cd ~/dilna/pc
echo "omyl" > linka.tsm
git checkout -- linka.tsm
cat linka.tsm
git status
[ "$1" -le 9 ] && hotovo
echo "=== kapitola 9 ==="
cd ~/dilna/pc
git log --oneline v1.0..HEAD
git diff --stat v1.0..HEAD
git archive -o ../verze.zip v1.0
ls ..
git bundle create ../balik.bundle --all
cd ..
git clone balik.bundle zbalicku
cd pc
git blame linka.tsm
git log -S 'Velo="900"' --oneline
git log --diff-filter=D --oneline -- teplota.txt
git restore --source=v1.0 teplota.txt
git add teplota.txt
git commit -m "Teplota zpet"
git grep -n Dopravnik
git config alias.graf "log --oneline --graph --all"
git graf -5
git worktree add ../druhy-stul v1.0
ls ../druhy-stul
git worktree list
git worktree remove ../druhy-stul
git push
cd ~/dilna/pc
echo "omyl" > linka.tsm
git checkout -- linka.tsm
cat linka.tsm
git checkout HEAD~1 -- linka.tsm
git checkout HEAD -- linka.tsm
git status
[ "$1" -le 10 ] && hotovo
echo "=== kapitola 10 ==="
cd ~/dilna/pc
cd ../stroj
git pull
echo "z prace" > prace.txt
git add prace.txt
git commit -m "Z prace"
git push
cd ../pc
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
cd ~/dilna/pc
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
cd ~/dilna/pc
git checkout -b postaru-11
git checkout main
git branch -d postaru-11
git status
[ "$1" -le 12 ] && hotovo
echo "=== kapitola 12 ==="
cd ~/dilna
git init -b main knihovna
cd knihovna
git config user.name "Tvoje Jmeno"
git config user.email "ty@example.com"
echo "ventil" > ventil.txt
git add ventil.txt
git commit -m "Knihovna"
cd ..
git clone pc pokusy
cd pokusy
git config user.name "Tvoje Jmeno"
git config user.email "ty@example.com"
git -c protocol.file.allow=always submodule add ../knihovna lib
git commit -m "Pridana knihovna"
git submodule status
cd ~/dilna/pc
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
git clone --depth 1 --no-local pc melky
git -C melky log --oneline
cd pc
git push
cd ~/dilna/pc
git checkout -b postaru-12
git checkout main
git branch -d postaru-12
git status
hotovo
