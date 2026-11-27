"""Postavi cvicne repozitare a ulozi skutecne vystupy prikazu do priklad/vystupy.txt.

Spusteni: python priklad/vytvor_priklad.py [slozka]
Bez parametru pracuje v docasne slozce. Zadne jine repozitare nemeni.
"""
import sys
import tempfile
from pathlib import Path

import scenare
from dilna import Dilna

CIL = Path(__file__).parent / "vystupy.txt"


def main():
    if len(sys.argv) > 1:
        koren = Path(sys.argv[1])
        koren.mkdir(parents=True, exist_ok=True)
        if any(koren.iterdir()):
            sys.exit(f"Složka {koren} není prázdná, cvičná repa by se v ní míchala s cizími soubory.")
    else:
        koren = Path(tempfile.mkdtemp(prefix="dilna_"))
    d = Dilna(koren)
    commity = scenare.zaklad(d)
    scenare.uvnitr_git(d)
    scenare.server_a_stroj(d)
    scenare.navrat_v_case(d, commity)
    scenare.poruseni_linie(d)
    scenare.opravy(d)
    scenare.konce_radku(d)
    d.uloz(CIL)
    print(f"hotovo: {CIL}\ncvičná repa: {d.koren}")


if __name__ == "__main__":
    main()
