"""Dil 0: skutecne vystupy z Git Bash pro snimky pred kurzem -> priklad/vystupy0.txt.

Spusteni: python priklad/dil0.py   (pracuje v docasne slozce s vlastnim HOME, na tvoje nastaveni nesaha)
"""
import os
import subprocess
import tempfile
from pathlib import Path

BASH = r"C:\Program Files\Git\bin\bash.exe"
SEKCE = {
    "VERZE": ["git --version"],
    "OKNO": ["pwd", "mkdir pokus", "cd pokus", "pwd", "echo 'ahoj' > prvni.txt", "ls", "cat prvni.txt", "cd ..", "ls"],
    "JMENO": ['git config --global user.name "Pepa"', 'git config --global user.email "pepa@example.com"',
              "git config --global init.defaultBranch main", "git config --global --list"],
    # (co vidi ucastnik, co se spousti): bez dotazu a mimo skutecne ~/.ssh
    "KLIC": [('ssh-keygen -t ed25519 -C "pepa@example.com"',
              'mkdir -p ~/.ssh && ssh-keygen -t ed25519 -C "pepa@example.com" -N "" -f "$HOME/.ssh/id_ed25519"'),
             ("ls ~/.ssh", "ls ~/.ssh"), ("cat ~/.ssh/id_ed25519.pub", "cat ~/.ssh/id_ed25519.pub")],
    "AGENT": [('eval "$(ssh-agent -s)"\n~> ssh-add ~/.ssh/id_ed25519',
               'eval "$(ssh-agent -s)"; ssh-add "$HOME/.ssh/id_ed25519" 2>&1; ssh-agent -k >/dev/null')],
}


def main():
    radky = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        env = dict(os.environ, HOME=tmp, USERPROFILE=tmp, GIT_CONFIG_NOSYSTEM="1", LANG="C", LC_ALL="C")
        for nazev, prikazy in SEKCE.items():
            radky.append(f"\n===== {nazev} =====")
            kde, vyzva = "cd ~", "~"
            for polozka in prikazy:
                videt, p = polozka if isinstance(polozka, tuple) else (polozka, polozka)
                r = subprocess.run([BASH, "-c", f'{kde}\n{p}\necho "__CD__$PWD|${{PWD/#$HOME/\\~}}"'], env=env, capture_output=True,
                                   check=True, timeout=60)
                vystup, _, slozka = r.stdout.decode("utf-8").rpartition("__CD__")
                radky.append(f"{vyzva}> {videt}")
                if vystup.strip():
                    # docasna slozka -> to, co uvidi ucastnik
                    radky.append(vystup.rstrip().replace("/tmp/" + Path(tmp).name, "/c/Users/pepa"))
                cesta, _, vyzva = slozka.strip().partition("|")
                kde = f'cd "{cesta}"'
    cil = Path(__file__).parent / "vystupy0.txt"
    cil.write_text("\n".join(radky) + "\n", encoding="utf-8")
    print(cil.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
