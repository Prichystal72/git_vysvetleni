#!/bin/bash
# Obsah slozky bez .git: jmeno, velikost, zacatek otisku SHA-256. Pouziti: bash ~/kurz/cviceni/vypis.sh
find . -type f ! -name .git ! -path '*/.git/*' -printf '%P\n' | LC_ALL=C sort | while IFS= read -r f; do
  otisk=$(sha256sum < "$f")
  printf '  %-28s %7d B  sha256 %s\n' "$f" "$(stat -c %s "$f")" "${otisk:0:16}"
done
