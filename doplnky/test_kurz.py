"""Projde cely kurz v Git Bash tak, jak ho bude psat ucastnik, v docasne slozce.

  python doplnky/test_kurz.py            vsechny kapitoly za sebou + dohnat.sh
GitHub nahrazuje lokalni bare repo. Overuje, ze git opravdu vypise text uvedeny na snimku.
Nic mimo docasnou slozku nemeni.
"""
import json
import os
import re
import shutil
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
    shutil.copytree(REPO / "cviceni", tmp / "kurz" / "cviceni")  # ucastnik ma kurz v ~/kurz (dil 0)
    kde, chyby, pocet = str(tmp), [], 0
    zaznam = {}  # "kapitola-blok" -> kroky se skutecnym vystupem a obsah slozek po bloku
    domov = [str(tmp), tmp.as_posix(), "/" + tmp.as_posix().replace(":", "", 1), "/tmp/" + tmp.name]

    def uklid(text):
        for tvar in sorted(domov, key=len, reverse=True):
            text = re.sub(re.escape(tvar), "~", text, flags=re.I)
        return text.replace("\r\n", "\n").replace("\r", "\n").rstrip()

    def slozka(cesta):
        if not cesta.is_dir():
            return []
        return [x.name + ("/" if x.is_dir() else "") for x in sorted(cesta.iterdir(), key=lambda x: (x.is_file(), x.name))]
    for kapitola, bloky in sorted(KURZ.items()):
        for n, blok in enumerate(bloky, 1):
            radky = zaznam.setdefault(f"{kapitola}-{n}", {"kroky": []})["kroky"]
            for krok in blok["kroky"]:
                prikaz, ceka = krok[0], (krok[2] if len(krok) > 2 else None)
                if prikaz == "git remote add origin ADRESA":  # misto GitHubu
                    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(tmp / "dilna" / "server.git")],
                                   env=env, check=True)
                    prikaz = prikaz.replace("ADRESA", "../server.git")
                prikaz = prikaz.replace("ADRESA", "server.git")
                skript = f'cd "{kde}" || exit 9\n{prikaz}\necho "__CD__$(pwd -W)|$(git branch --show-current 2>/dev/null)"\n'
                r = subprocess.run([BASH, "-c", skript], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   timeout=120)
                vystup, _, nove = r.stdout.decode("utf-8", "replace").rpartition("__CD__")
                nove, _, vetev_po = nove.strip().partition("|")
                kde = nove or kde
                radky.append({"slozka": uklid(zaznam.get("_kde", "~")), "vetev": zaznam.get("_vetev", ""),
                              "prikaz": krok[0], "vystup": uklid(vystup)})
                zaznam["_kde"], zaznam["_vetev"] = kde, vetev_po
                pocet += 1
                spatne = ceka is not None and ceka not in vystup
                if "fatal:" in vystup or "command not found" in vystup:
                    spatne = True
                if spatne:
                    chyby.append(f"kap {kapitola} „{blok['titul']}“: {prikaz}\n    čekáno: {ceka}\n    "
                                 + vystup.strip().replace("\n", "\n    ")[:600])
            aktualni = Path(kde) if kde[1:2] == ":" else tmp
            zaznam[f"{kapitola}-{n}"].update(
                kde=uklid(kde), obsah=slozka(aktualni), kurz=slozka(tmp / "dilna"))
        print(f"kapitola {kapitola} hotová", flush=True)

    projekt = tmp / "dilna" / "pc"
    for popis, args in (("větve", ["branch"]), ("stav", ["status", "-sb"])):
        print(popis + ":", subprocess.run(["git", *args], cwd=projekt, env=env, capture_output=True,
                                          text=True).stdout.strip())

    dohnat = REPO / "cviceni" / "dohnat.sh"
    from generuj import dohnat_sh  # vzdy z aktualniho kurz.py
    dohnat.write_bytes(dohnat_sh().encode("utf-8"))
    for n in (2, 7, max(KURZ)):
        jinde = Path(tempfile.mkdtemp(prefix="dohnat_"))
        e = dict(env, USERPROFILE=str(jinde), HOME=str(jinde))
        e.pop("GIT_SEQUENCE_EDITOR")
        r = subprocess.run([BASH, dohnat.as_posix(), str(n)], env=e, capture_output=True, timeout=600)
        log = subprocess.run(["git", "log", "--oneline"], cwd=jinde / "dilna" / "pc", env=e,
                             capture_output=True, text=True).stdout.splitlines()
        print(f"dohnat {n}: návrat {r.returncode}, commitů {len(log)}")
        if r.returncode or not log:
            chyby.append(f"dohnat.sh {n} selhal: " + r.stderr.decode("utf-8", "replace")[-600:])

    print(f"\nkroků {pocet}, chyb {len(chyby)}")
    if not chyby:
        zaznam.pop("_kde", None)
        zaznam.pop("_vetev", None)
        (REPO / "doplnky" / "vypisy.json").write_text(json.dumps(zaznam, ensure_ascii=False, indent=1) + "\n",
                                                      encoding="utf-8")
        print("zapsáno doplnky/vypisy.json")
    print("\n".join(chyby))
    sys.exit(1 if chyby else 0)


if __name__ == "__main__":
    main()
