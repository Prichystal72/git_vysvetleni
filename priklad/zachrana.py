"""Rozbaleni objektu a zachrana souboru, kdyz z repa zbyla jen cast.

Pracuje jen s kopiemi ve slozce dilny 'zachrana'. Spousti se az po ostatnich scenarich.
"""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

VYTAHNI = Path(__file__).parent / "vytahni.py"
ROZBAL = "import zlib,sys; sys.stdout.buffer.write(zlib.decompress(open(sys.argv[1],'rb').read()))"


def _spust(d, slozka, ukazka, prikaz):
    """Spusti prikaz mimo git (cmd, powershell, python) a zapise ho pod nazvem 'ukazka'."""
    r = subprocess.run(prikaz, cwd=d.koren / slozka, env=d.env, capture_output=True)
    vystup = (r.stdout + r.stderr).decode("utf-8", "replace").rstrip()
    if r.returncode:
        raise RuntimeError(f"{ukazka}: {vystup}")
    d.text(f"{slozka.split('/')[-1]}> {ukazka}")
    return vystup


def _porovnej(d, popis, soubor, ocekavany):
    data = (d.koren / soubor).read_bytes()
    shoda = hashlib.sha256(data).hexdigest() == ocekavany
    d.text(f"{popis:26} {len(data):>7} B  {'SHODA' if shoda else 'ROZDIL - poskozeno'}")


def rozbaleni(d, commity):
    prvni, otisky = commity[0]
    d.nadpis("ROZBALENI: BALIK NA JEDNOTLIVE OBJEKTY")
    d.zapis("zachrana/.keep", b"")
    d.git("zachrana", "clone", "-q", "--bare", "--no-local", "../server.git", "zdroj.git", tise=True)
    balik = next((d.koren / "zachrana/zdroj.git/objects/pack").glob("*.pack"))
    shutil.copy(balik, d.koren / "zachrana/kopie.pack")
    d.git("zachrana", "init", "-q", "-b", "main", "prazdne")
    prikaz = r"git unpack-objects -q < ..\kopie.pack"
    _spust(d, "zachrana/prazdne", prikaz, ["cmd", "/c", prikaz])
    d.git("zachrana/prazdne", "count-objects", "-v")

    d.nadpis("ROZBALENI: PRES GIT")
    sha = d.git("zachrana/prazdne", "rev-parse", f"{prvni}:linka.tsm", tise=True)
    for prepinac in ("-t", "-s", "-p"):
        d.git("zachrana/prazdne", "cat-file", prepinac, sha[:7])

    d.nadpis("ROZBALENI: RUCNE BEZ GITU")
    cesta = f".git\\objects\\{sha[:2]}\\{sha[2:]}"
    ukazka = f'python -c "{ROZBAL}"\n         {cesta}'
    d.text(_spust(d, "zachrana/prazdne", ukazka,
                  [sys.executable, "-c", ROZBAL, str(d.koren / "zachrana/prazdne" / cesta.replace("\\", "/"))]))

    d.nadpis("ROZBALENI: BINARKA DO SOUBORU")
    blob = d.git("zachrana/prazdne", "rev-parse", f"{prvni}:linka.pro", tise=True)[:7]
    prikaz = f"git cat-file blob {blob} > ..\\cmd.pro"
    _spust(d, "zachrana/prazdne", prikaz + "      (cmd)", ["cmd", "/c", prikaz])
    prikaz = f"git cat-file blob {blob} > ..\\ps.pro"
    _spust(d, "zachrana/prazdne", prikaz + "       (PowerShell 5.1)",
           ["powershell", "-NoProfile", "-Command", prikaz])
    d.text("porovnani s puvodnim linka.pro:")
    _porovnej(d, "cmd.pro (z cmd)", "zachrana/cmd.pro", otisky["linka.pro"])
    _porovnej(d, "ps.pro (z PowerShellu)", "zachrana/ps.pro", otisky["linka.pro"])


def zbyla_slozka_git(d):
    """Pracovni soubory zmizely, .git zustala."""
    d.nadpis("ZACHRANA: ZBYLA JEN SLOZKA .git")
    cil = d.koren / "zachrana/jen_git"
    shutil.copytree(d.koren / "pc/.git", cil / ".git")
    d.git("zachrana/jen_git", "status", "--short")
    d.git("zachrana/jen_git", "restore", ".")
    d.git("zachrana/jen_git", "status", "-sb")
    pocet = len(d.otisky("zachrana/jen_git"))
    d.text(f"obnoveno {pocet} souboru")


def zbyly_jen_objekty(d):
    """Chybi HEAD, refs, index, config i logs. Zustala jen slozka objects."""
    d.nadpis("ZACHRANA: ZBYLA JEN SLOZKA objects")
    hlava = d.git("pc", "rev-parse", "HEAD", tise=True)
    d.git("zachrana", "init", "-q", "-b", "main", "novy")
    shutil.copytree(d.koren / "pc/.git/objects", d.koren / "zachrana/novy/.git/objects", dirs_exist_ok=True)
    d.text(r"(zachranena slozka objects zkopirovana do novy\.git\objects)")
    vystup = d.git("zachrana/novy", "fsck", "--lost-found", tise=True)
    commity = [r.split()[2] for r in vystup.splitlines() if r.startswith("dangling commit")]
    d.text("novy> git fsck --lost-found")
    d.text("\n".join(r for r in vystup.splitlines() if r.startswith("dangling")))
    d.git("zachrana/novy", "log", "--no-walk=sorted", "--date=iso", "--format=%h %ad %s", *commity)
    if hlava not in commity:
        raise RuntimeError("fsck nenasel posledni commit")
    d.git("zachrana/novy", "branch", "zachrana", hlava[:7])
    d.git("zachrana/novy", "switch", "zachrana")
    d.git("zachrana/novy", "log", "--oneline", "-3")
    shoda = d.otisky("zachrana/novy") == d.otisky("zachrana/jen_git")
    d.text(f"porovnani vsech souboru s obnovou z cele .git: {'SHODA' if shoda else 'ROZDIL'}")


def bez_gitu(d, commity):
    """Na pocitaci neni git: soubory ze samostatnych objektu vytahne vytahni.py."""
    d.nadpis("ZACHRANA: BEZ GITU")
    prvni, otisky = commity[0]
    ukazka = f"python vytahni.py .git\\objects {prvni}\n         ..\\vytazeno"
    d.text(_spust(d, "zachrana/prazdne", ukazka,
                  [sys.executable, "-B", str(VYTAHNI), ".git/objects", prvni, "../vytazeno"]))
    ted = d.otisky("zachrana/vytazeno")
    ocekavane = {j: o for j, o in otisky.items() if not j.endswith(".log")}
    shoda = sum(ted.get(j) == o for j, o in ocekavane.items())
    d.text(f"shodnych SHA-256 {shoda} z {len(ocekavane)} -> {'SHODA' if ted == ocekavane else 'ROZDIL'}")
