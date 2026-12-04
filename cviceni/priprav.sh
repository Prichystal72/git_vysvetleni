#!/bin/bash
# Polozi do aktualni slozky soubory linky presne jako v pohadce. Pouziti (Git Bash):
#   bash priprav.sh 1     prvni verze (2 = zrychleny dopravnik, 3 = pridany snimac)
# Existujici soubory linky prepise, nic jineho nemaze a git nespousti.
zdroj="$(cd "$(dirname "$0")" && pwd)/soubory/verze$1"
[ -d "$zdroj" ] || { echo "Pouziti: bash priprav.sh 1|2|3" >&2; exit 1; }
cp -r "$zdroj"/. . || exit 1
mv -f _gitignore .gitignore && mv -f _gitattributes .gitattributes || exit 1
printf 'log z prekladu\r\n' > linka.log
echo "Hotovo: soubory verze $1 jsou ve slozce $(pwd)"
