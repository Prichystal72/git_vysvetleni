"""Postavi cvicne repozitare a ulozi skutecne vystupy prikazu do priklad/vystupy.txt.

Spusteni: python priklad/vytvor_priklad.py [slozka]
Bez parametru pracuje v docasne slozce. Zadne jine repozitare nemeni.
"""
import sys
import tempfile
from pathlib import Path

import dil2_finty
import dil3
import dil4
import kapitoly
import shrnuti
import dil2_konflikty
import scenare
import zachrana
from dilna import Dilna

CIL = Path(__file__).parent / "vystupy.txt"
CIL2 = Path(__file__).parent / "vystupy2.txt"
CIL3 = Path(__file__).parent / "vystupy3.txt"
CIL4 = Path(__file__).parent / "vystupy4.txt"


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
    zachrana.rozbaleni(d, commity)
    zachrana.zbyla_slozka_git(d)
    zachrana.zbyly_jen_objekty(d)
    zachrana.bez_gitu(d, commity)
    d.uloz(CIL)
    spust_dil2(koren / "dil2")
    spust_dil3(koren / "dil3")
    spust_dil4(koren / "dil4")
    print(f"hotovo: {CIL}\ncvičná repa: {d.koren}")


def spust_dil2(koren):
    """Dil 2 ma vlastni dilnu, aby nemenil otisky (SHA) dilu 1."""
    koren.mkdir()
    d = Dilna(koren)
    dil2_konflikty.zaklad(d)
    dil2_konflikty.text_bez_konfliktu(d)
    dil2_konflikty.text_konflikt(d)
    dil2_konflikty.binarni_konflikt(d)
    dil2_konflikty.prevence(d)
    dil2_finty.cherry_pick(d)
    dil2_finty.rebase(d)
    dil2_finty.stitky(d)
    dil2_finty.amend(d)
    dil2_finty.uklid(d)
    dil2_finty.stash_u(d)
    dil2_finty.historie(d)
    kapitoly.moznosti_merge(d)
    kapitoly.vetve(d)
    kapitoly.tri_resety(d)
    kapitoly.rozjeta_linie(d)
    shrnuti.vse(d)
    d.uloz(CIL2)


def spust_dil3(koren):
    koren.mkdir()
    d = Dilna(koren)
    dil3.vykopnout(d)
    dil3.ignorovani(d)
    dil3.rozdrtit(d)
    dil3.vzdalene(d)
    d.uloz(CIL3)


def spust_dil4(koren):
    koren.mkdir()
    (koren / "flashka").mkdir()
    d = Dilna(koren)
    dil4.bisect(d)
    dil4.hooky(d)
    dil4.lfs(d)
    dil4.prace(d)
    dil4.binarka_hex(d)
    d.uloz(CIL4)


if __name__ == "__main__":
    main()
