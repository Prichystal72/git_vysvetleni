"""Projde cely kurz v Git Bash tak, jak ho bude psat ucastnik, v docasne slozce.

  python doplnky/test_kurz.py            vsechny kapitoly za sebou + dohnat.sh
GitHub nahrazuje lokalni bare repo. Overuje, ze git opravdu vypise text uvedeny na snimku.
Nic mimo docasnou slozku nemeni.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from kurz import KURZ

REPO = Path(__file__).resolve().parent.parent
BASH = r"C:\Program Files\Git\bin\bash.exe"
EDITOR = "sed -i -e '2,$s/^pick/fixup/'"


def main():
    tmp = Path(tempfile.mkdtemp(prefix="kurz_"))
    env = dict(os.environ, USERPROFILE=str(tmp), HOME=str(tmp), GIT_PAGER="cat", GIT_EDITOR="true",
               GIT_SEQUENCE_EDITOR=EDITOR, LANG="C", LC_ALL="C")
    kde, chyby, pocet = str(tmp), [], 0
    for kapitola, bloky in sorted(KURZ.items()):
        for blok in bloky:
            for krok in blok["kroky"]:
                prikaz, ceka = krok[0], (krok[2] if len(krok) > 2 else None)
                if prikaz == "git remote add origin ADRESA":  # misto GitHubu
                    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(tmp / "git_kurz" / "hrad.git")],
                                   env=env, check=True)
                    prikaz = prikaz.replace("ADRESA", "../hrad.git")
                prikaz = prikaz.replace("ADRESA", "hrad.git")
                skript = f'cd "{kde}" || exit 9\n{prikaz}\necho "__CD__$(pwd)"\n'
                r = subprocess.run([BASH, "-c", skript], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   timeout=120)
                vystup, _, nove = r.stdout.decode("utf-8", "replace").rpartition("__CD__")
                kde = nove.strip() or kde
                pocet += 1
                spatne = ceka is not None and ceka not in vystup
                if "fatal:" in vystup or "command not found" in vystup:
                    spatne = True
                if spatne:
                    chyby.append(f"kap {kapitola} „{blok['titul']}“: {prikaz}\n    čekáno: {ceka}\n    "
                                 + vystup.strip().replace("\n", "\n    ")[:600])
        print(f"kapitola {kapitola} hotová", flush=True)

    projekt = tmp / "git_kurz" / "projekt"
    for popis, args in (("větve", ["branch"]), ("stav", ["status", "-sb"])):
        print(popis + ":", subprocess.run(["git", *args], cwd=projekt, env=env, capture_output=True,
                                          text=True).stdout.strip())

    dohnat = REPO / "cviceni" / "dohnat.sh"
    for n in (2, 7, max(KURZ)):
        jinde = Path(tempfile.mkdtemp(prefix="dohnat_"))
        e = dict(env, USERPROFILE=str(jinde), HOME=str(jinde))
        e.pop("GIT_SEQUENCE_EDITOR")
        r = subprocess.run([BASH, dohnat.as_posix(), str(n)], env=e, capture_output=True, timeout=600)
        log = subprocess.run(["git", "log", "--oneline"], cwd=jinde / "git_kurz" / "projekt", env=e,
                             capture_output=True, text=True).stdout.splitlines()
        print(f"dohnat {n}: návrat {r.returncode}, commitů {len(log)}")
        if r.returncode or not log:
            chyby.append(f"dohnat.sh {n} selhal: " + r.stderr.decode("utf-8", "replace")[-600:])

    print(f"\nkroků {pocet}, chyb {len(chyby)}")
    print("\n".join(chyby))
    sys.exit(1 if chyby else 0)


if __name__ == "__main__":
    main()
