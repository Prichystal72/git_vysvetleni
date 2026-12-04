"""Skutecne snimky okna Git Bash: otevre okno (mintty), projde v nem cely kurz a kazdou stranu vyfoti.

  python doplnky/screeny.py       -> doplnky/screeny/<kapitola>-<blok>-<strana>.png

Pred spustenim musi existovat vypisy.json (test_kurz.py). Bezi nekolik minut, okno nezavirej.
Pracuje v C:\\Users\\Public\\kurz_foto (na snimcich neni jmeno uzivatele) a po sobe ji smaze.
GitHub nahrazuje lokalni bare repo ../server.git. Jen Windows.
"""
import ctypes
import json
import os
import shlex
import shutil
import stat
import subprocess
import sys
import time
from ctypes import wintypes
from pathlib import Path

from PIL import Image

from kurz import KURZ

TADY = Path(__file__).resolve().parent
CIL = TADY / "screeny"
DOMOV = Path(r"C:\Users\Public\kurz_foto")
MINTTY = r"C:\Program Files\Git\usr\bin\mintty.exe"
SLOUPCE, RADKY = 104, 34
TITUL = "kurz-foto-git-bash"

u32, gdi = ctypes.windll.user32, ctypes.windll.gdi32
for fce, navrat in ((u32.FindWindowW, wintypes.HWND), (u32.GetWindowDC, wintypes.HDC),
                    (gdi.CreateCompatibleDC, wintypes.HDC), (gdi.CreateCompatibleBitmap, wintypes.HBITMAP),
                    (gdi.SelectObject, wintypes.HGDIOBJ)):
    fce.restype = navrat
u32.FindWindowExW.restype = wintypes.HWND
u32.FindWindowExW.argtypes = [wintypes.HWND, wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR]
u32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
u32.GetWindowDC.argtypes = [wintypes.HWND]
u32.PrintWindow.argtypes = [wintypes.HWND, wintypes.HDC, wintypes.UINT]
u32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
u32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
gdi.CreateCompatibleDC.argtypes = [wintypes.HDC]
gdi.CreateCompatibleBitmap.argtypes = [wintypes.HDC, ctypes.c_int, ctypes.c_int]
gdi.SelectObject.argtypes = [wintypes.HDC, wintypes.HGDIOBJ]
gdi.DeleteObject.argtypes = [wintypes.HGDIOBJ]
gdi.DeleteDC.argtypes = [wintypes.HDC]
gdi.GetDIBits.argtypes = [wintypes.HDC, wintypes.HBITMAP, wintypes.UINT, wintypes.UINT, ctypes.c_void_p,
                          ctypes.c_void_p, wintypes.UINT]


def vyfot(hwnd, cil):
    """Obsah okna i kdyz ho neco prekryva (PrintWindow)."""
    r = wintypes.RECT()
    u32.GetWindowRect(hwnd, ctypes.byref(r))
    sirka, vyska = r.right - r.left, r.bottom - r.top
    okno = u32.GetWindowDC(hwnd)
    dc = gdi.CreateCompatibleDC(okno)
    bmp = gdi.CreateCompatibleBitmap(okno, sirka, vyska)
    gdi.SelectObject(dc, bmp)
    u32.PrintWindow(hwnd, dc, 2)
    hlavicka = (ctypes.c_uint32 * 10)(40, sirka, ctypes.c_uint32(-vyska).value, 1 | (32 << 16), 0, 0, 0, 0, 0, 0)
    data = ctypes.create_string_buffer(sirka * vyska * 4)
    gdi.GetDIBits(dc, bmp, 0, vyska, data, hlavicka, 0)
    gdi.DeleteObject(bmp)
    gdi.DeleteDC(dc)
    u32.ReleaseDC(hwnd, okno)
    obr = Image.frombuffer("RGB", (sirka, vyska), data, "raw", "BGRX", 0, 1)
    # neviditelny okraj okna ve Windows 10
    obr.crop((7, 0, sirka - 7, vyska - 7)).save(cil, optimize=True)


def strany():
    """Rozdeli kroky bloku na obrazovky podle poctu radku ze skutecneho behu."""
    vypisy = json.loads((TADY / "vypisy.json").read_text(encoding="utf-8"))
    for kapitola, bloky in sorted(KURZ.items()):
        for n, blok in enumerate(bloky, 1):
            strana, vysek, cislo = [], 0, 1
            for krok, z in zip(blok["kroky"], vypisy[f"{kapitola}-{n}"]["kroky"]):
                radku = 3 + sum(1 + len(r) // SLOUPCE for r in z["vystup"].splitlines())
                if strana and vysek + radku > RADKY - 1:
                    yield f"{kapitola}-{n}-{cislo}", strana
                    strana, vysek, cislo = [], 0, cislo + 1
                strana.append(krok[0])
                vysek += radku
            yield f"{kapitola}-{n}-{cislo}", strana


def skript(vsechny):
    r = ["export GIT_PAGER=cat GIT_EDITOR=true LANG=C LC_ALL=C",
         "export GIT_SEQUENCE_EDITOR=\"sed -i -e '2,\\$s/^pick/fixup/'\"", "cd ~",
         r"""vyzva() { local v; v=$(git branch --show-current 2>/dev/null); printf '\n\033[32mstudent@PC \033[35mMINGW64 \033[33m%s' "${PWD/#$HOME/\~}"; [ -n "$v" ] && printf '\033[36m (%s)' "$v"; printf '\033[0m\n$ %s\n' "$1"; }""",
         'foto() { sleep 0.4; : > ~/../hotovo_$1; while [ -e ~/../hotovo_$1 ]; do sleep 0.2; done; }']
    for jmeno, prikazy in vsechny:
        r.append("printf '\\033c'")
        for p in prikazy:
            skutecny = p
            if p == "git remote add origin ADRESA":
                r.append("git init -q --bare -b main ~/dilna/server.git")
                skutecny = "git remote add origin ../server.git"
            skutecny = skutecny.replace("ADRESA", "server.git").replace("git -c sequence.editor=notepad ", "git ")
            r.append(f"vyzva {shlex.quote(p if 'sequence.editor' in p else skutecny)}")
            r.append(skutecny)
        r.append(f"foto {jmeno}")
    r.append(": > ~/../konec")
    return "\n".join(r) + "\n"


def smaz(cesta):
    def povol(fce, p, _):
        os.chmod(p, stat.S_IWRITE)
        fce(p)
    shutil.rmtree(cesta, onexc=povol)


def main():
    u32.SetProcessDPIAware()
    if DOMOV.exists():
        sys.exit(f"{DOMOV} už existuje (předchozí běh?). Zkontroluj ji a smaž.")
    vsechny = list(strany())
    domov = DOMOV / "home"
    domov.mkdir(parents=True)
    shutil.copytree(TADY.parent / "cviceni", domov / "kurz" / "cviceni")  # ucastnik ma kurz v ~/kurz
    CIL.mkdir(exist_ok=True)
    for stary in CIL.glob("*.png"):
        stary.unlink()
    (DOMOV / "kurz.sh").write_text(skript(vsechny), encoding="utf-8", newline="\n")
    env = dict(os.environ, HOME=str(domov), USERPROFILE=str(domov), MSYSTEM="MINGW64", CHERE_INVOKING="1")
    env["PATH"] = r"C:\Program Files\Git\mingw64\bin;C:\Program Files\Git\usr\bin;" + env["PATH"]
    okno = subprocess.Popen([MINTTY, "-t", TITUL, "-o", f"Columns={SLOUPCE}", "-o", f"Rows={RADKY}",
                             "-o", "FontHeight=11", "-o", "Scrollbar=none", "-h", "always",
                             "-e", "/usr/bin/bash", (DOMOV / "kurz.sh").as_posix()], env=env)
    try:
        for i, (jmeno, _) in enumerate(vsechny, 1):
            znacka = DOMOV / f"hotovo_{jmeno}"
            konec = time.time() + 180
            while not znacka.exists():
                if time.time() > konec:  # mintty.exe muze skoncit driv nez okno
                    raise SystemExit(f"Okno nedošlo k obrazovce {jmeno}.")
                time.sleep(0.2)
            hwnd = u32.FindWindowW("mintty", None)
            nazev = ctypes.create_unicode_buffer(200)
            while hwnd:
                u32.GetWindowTextW(hwnd, nazev, 200)
                if nazev.value.strip() == TITUL:  # novy mintty titulek doplnuje mezerami
                    break
                hwnd = u32.FindWindowExW(None, hwnd, "mintty", None)
            if not hwnd:
                raise SystemExit("Nenašel jsem okno Git Bash.")
            time.sleep(0.3)
            vyfot(hwnd, CIL / f"{jmeno}.png")
            znacka.unlink()
            print(f"{i}/{len(vsechny)} {jmeno}", flush=True)
    finally:
        okno.kill()
        subprocess.run(["taskkill", "/F", "/T", "/FI", f"WINDOWTITLE eq {TITUL}"], capture_output=True)
        time.sleep(1)
        try:
            smaz(DOMOV)
        except OSError as e:
            print(f"POZOR: {DOMOV} se nepodařilo smazat: {e}")


if __name__ == "__main__":
    main()
