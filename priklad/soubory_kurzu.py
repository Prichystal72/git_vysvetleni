"""Vyrobi cviceni/soubory/verze1..3: bajt po bajtu stejne soubory linky, jake ukazuje pohadka.

  python priklad/soubory_kurzu.py          vygenerovat
  python priklad/soubory_kurzu.py test     overit, ze cviceni/priprav.sh v Git Bash da stejne otisky
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import scenare
from dilna import Dilna

CVICENI = Path(__file__).resolve().parent.parent / "cviceni"
SOUBORY = CVICENI / "soubory"
BASH = r"C:\Program Files\Git\bin\bash.exe"
# ve slozce kurzu se nesmi uplatnit jako skutecne .gitignore / .gitattributes
PREJMENOVAT = {".gitignore": "_gitignore", ".gitattributes": "_gitattributes"}


def pohadka(tmp):
    """Tri verze z pohadky: (dilna, [(sha commitu, {soubor: sha256})])."""
    d = Dilna(tmp)
    return d, scenare.zaklad(d)


def generuj():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        d, commity = pohadka(tmp)
        shutil.rmtree(SOUBORY, ignore_errors=True)
        for n, (sha, _) in enumerate(commity, 1):
            for jmeno in d.git("pc", "ls-tree", "-r", "--name-only", sha, tise=True).splitlines():
                data = subprocess.run(["git", "cat-file", "blob", f"{sha}:{jmeno}"], cwd=d.koren / "pc",
                                      env=d.env, capture_output=True, check=True).stdout
                cil = SOUBORY / f"verze{n}" / PREJMENOVAT.get(jmeno, jmeno)
                cil.parent.mkdir(parents=True, exist_ok=True)
                cil.write_bytes(data)
    (SOUBORY / ".gitattributes").write_bytes(b"* -text\n")
    print("zapsáno", SOUBORY)


def test():
    chyby = 0
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        d, commity = pohadka(tmp)
        cil = Path(tmp) / "ucastnik"
        cil.mkdir()
        for n, (_, otisky) in enumerate(commity, 1):
            subprocess.run([BASH, (CVICENI / "priprav.sh").as_posix(), str(n)], cwd=cil, check=True)
            moje = Dilna.otisky(type("D", (), {"koren": Path(tmp)}), "ucastnik")
            # linka.log je ignorovany, v otiscich pohadky je take
            for jmeno in sorted(set(otisky) | set(moje)):
                if otisky.get(jmeno) != moje.get(jmeno):
                    chyby += 1
                    print(f"verze {n}: {jmeno} nesedí")
    print(f"chyb {chyby}")
    return 1 if chyby else 0


if __name__ == "__main__":
    sys.exit(test() if sys.argv[1:] == ["test"] else generuj())
