"""Spusti lekce (lekce_*.py) nad skutecnym gitem a vygeneruje:

  snimky/kNN.html, scenar/kNN.json   (vklada je vloz.py)
  ../cviceni/priprav.cmd, cviceni.md
  ../priklad/vystupy5.txt            (protokol vsech spustenych prikazu)

Spusteni: python doplnky/generuj.py
"""
import importlib
import json
import tempfile
from pathlib import Path

from rentgen import Kapitola

TADY = Path(__file__).parent
REPO = TADY.parent


def priprav_cmd(cviceni):
    """Davka pro ucastnika kurzu: potrebuje jen git, vzdy zalozi novou slozku."""
    r = ["@echo off", "rem Cvicna repa ke kurzu. Nic existujiciho nemaze ani nemeni.", "setlocal",
         'if "%~1"=="" (echo Pouziti: priprav.cmd cislo_kapitoly & pause & exit /b 1)',
         "where git >nul 2>nul || (echo Chybi git. & pause & exit /b 1)",
         "findstr /x /c:\":kap%~1\" \"%~f0\" >nul || (echo Neznama kapitola %~1 & pause & exit /b 1)",
         'set "KDE=%USERPROFILE%\\git_cviceni\\kap%~1"', "set N=1", ":hledej",
         'if exist "%KDE%_%N%" (set /a N+=1 & goto hledej)', 'set "KDE=%KDE%_%N%"',
         'mkdir "%KDE%" || (echo Nelze vytvorit %KDE% & pause & exit /b 1)', 'cd /d "%KDE%"',
         "set GIT_AUTHOR_NAME=Ucastnik", "set GIT_AUTHOR_EMAIL=ucastnik@kurz.local",
         "set GIT_COMMITTER_NAME=Ucastnik", "set GIT_COMMITTER_EMAIL=ucastnik@kurz.local",
         "call :kap%~1", "echo.", "echo Cvicne repo je pripravene: %CD%",
         'if /i "%~2"=="test" (endlocal & cd /d "%KDE%" & exit /b 0)', "cmd /k", "exit /b 0", "",
         ":repo", "rem %1 = slozka", "git init -q -b main %1", "git -C %1 config core.autocrlf false",
         "git -C %1 config user.name Ucastnik", "git -C %1 config user.email ucastnik@kurz.local", "exit /b 0", ""]
    for c in cviceni:
        r += [f":kap{c['cislo']}", *c["priprava"], "exit /b 0", ""]
    return "\r\n".join(r)


def cviceni_md(cviceni):
    r = ["# Cvičení ke kurzu gitu", "",
         "Spusťte `cviceni\\priprav.cmd <číslo>`. Otevře příkazový řádek v nové cvičné složce "
         "(`%USERPROFILE%\\git_cviceni`). Příkazy pište do něj, ne do PowerShellu.", ""]
    for c in cviceni:
        r += [f"## {c['cislo']}. {c['nazev']}", "", *[f"{i}. {z}" for i, z in enumerate(c["zadani"], 1)], "",
              "<details><summary>Řešení</summary>", ""]
        for p, t in c["kroky"]:
            r += [f"```\n{p}\n```", f"{t}", ""]
        r += [f"**Kontrola:** {c['kontrola']}", "", "</details>", ""]
        if c.get("dodatek"):
            r += [c["dodatek"], ""]
    return "\n".join(r)


def main():
    kapitoly = {}
    koren = Path(tempfile.mkdtemp(prefix="rentgen_"))
    for soubor in sorted(TADY.glob("lekce_*.py")):
        modul = importlib.import_module(soubor.stem)
        for cislo, funkce in modul.LEKCE.items():
            kap = Kapitola(cislo, koren / f"k{cislo}")
            funkce(kap)
            kapitoly[cislo] = kap
            print(f"kapitola {cislo}: {len(kap.snimky)} snímků", flush=True)
    for slozka in ("snimky", "scenar"):
        (TADY / slozka).mkdir(exist_ok=True)
    protokol, cviceni = [], []
    for cislo, kap in sorted(kapitoly.items()):
        (TADY / "snimky" / f"k{cislo:02}.html").write_text("\n".join(kap.snimky), encoding="utf-8")
        (TADY / "scenar" / f"k{cislo:02}.json").write_text(
            json.dumps(kap.scenar, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        protokol.append(f"\n##### KAPITOLA {cislo} #####")
        text = "\n".join(kap.d.radky).replace("\r\n", "\n").replace("\r", "\n")
        for tvar in (str(kap.d.koren), kap.d.koren.as_posix()):
            text = text.replace(tvar, "C:/dilna")
        protokol.append(text)
        if kap.cviceni:
            cviceni.append(kap.cviceni)
    ids = [s["id"] for k in kapitoly.values() for s in k.scenar]
    if len(ids) != len(set(ids)):
        raise SystemExit("Opakující se id snímků: " + str({i for i in ids if ids.count(i) > 1}))
    (REPO / "priklad" / "vystupy5.txt").write_text("\n".join(protokol) + "\n", encoding="utf-8")
    (REPO / "cviceni").mkdir(exist_ok=True)
    (REPO / "cviceni" / "priprav.cmd").write_bytes(priprav_cmd(cviceni).encode("ascii"))
    (REPO / "cviceni" / "cviceni.md").write_text(cviceni_md(cviceni), encoding="utf-8")
    print(f"celkem {len(ids)} snímků, {len(cviceni)} cvičení; cvičná repa: {koren}")


if __name__ == "__main__":
    main()
