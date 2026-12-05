"""Cvicna dilna: spousti skutecny git nad cvicnymi soubory a zapisuje vystupy.

Git bezi bez uzivatelskeho a systemoveho nastaveni a s pevnymi daty,
takze otisky (SHA) vychazeji pri kazdem spusteni stejne.
"""
import hashlib
import os
import random
import re
import subprocess
from pathlib import Path

BASH = r"C:\Program Files\Git\bin\bash.exe"
VYPIS = Path(__file__).resolve().parent.parent / "cviceni" / "vypis.sh"
SKUTECNY_VZHLED = "C:/dilna"   # cesta k docasne slozce se ve vystupu nahradi timto


class Dilna:
    def __init__(self, koren):
        self.koren = Path(koren).resolve()
        self.radky = []
        self.cas = 0
        prazdny = self.koren / "prazdny.gitconfig"
        prazdny.write_text("", encoding="utf-8")
        self.env = dict(os.environ,
                        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=str(prazdny),
                        GIT_AUTHOR_NAME="Technik", GIT_AUTHOR_EMAIL="technik@dilna.local",
                        GIT_COMMITTER_NAME="Technik", GIT_COMMITTER_EMAIL="technik@dilna.local",
                        LANG="C", LC_ALL="C", GIT_PAGER="cat")

    def nadpis(self, text):
        self.radky.append(f"\n===== {text} =====")

    def text(self, text):
        self.radky.append(text)

    def git(self, slozka, *args, tise=False, smi_selhat=False):
        """Spusti git ve slozce (relativne ke koreni) a vrati vystup."""
        self.cas += 60
        datum = f"{1773475200 + self.cas} +0100"
        env = dict(self.env, GIT_AUTHOR_DATE=datum, GIT_COMMITTER_DATE=datum)
        r = subprocess.run(["git", *args], cwd=self.koren / slozka, env=env, capture_output=True)
        vystup = (r.stdout + r.stderr).decode("utf-8", "replace").rstrip()
        if r.returncode and not smi_selhat:
            raise RuntimeError(f"git {' '.join(args)} ve {slozka}: {vystup}")
        if not tise:
            ukazka = " ".join(f'"{a}"' if " " in a else a for a in args)
            self.radky.append(f"{slozka}> git {ukazka}")
            if vystup:
                self.radky.append(vystup)
        return vystup

    def zapis(self, cesta, data):
        c = self.koren / cesta
        c.parent.mkdir(parents=True, exist_ok=True)
        c.write_bytes(data)

    def vypis_slozku(self, slozka):
        """Obsah pracovni slozky (bez .git) skutecnym skriptem, ktery ma i ucastnik."""
        r = subprocess.run([BASH, VYPIS.as_posix()], cwd=self.koren / slozka, capture_output=True, check=True)
        self.radky.append(f"{slozka}> bash ~/kurz/cviceni/vypis.sh")
        self.radky.append(r.stdout.decode("utf-8").rstrip())

    def otisky(self, slozka):
        zaklad = self.koren / slozka
        return {c.relative_to(zaklad).as_posix(): hashlib.sha256(c.read_bytes()).hexdigest()
                for c in zaklad.rglob("*")
                if c.is_file() and ".git" not in c.relative_to(zaklad).parts}

    def uloz(self, cil):
        # git diff vraci radky souboru vcetne \r, ve vypisu by delaly prazdne radky
        text = ("\n".join(self.radky) + "\n").replace("\r\x1b[K", "\n").replace("\r", "")
        # novy git za "Rebasing (1/1)" neposila konec radku
        text = re.sub(r"(Rebasing \(\d+/\d+\))(?=Successfully)", r"\1\n", text)
        for tvar in (str(self.koren), self.koren.as_posix()):
            text = text.replace(tvar, SKUTECNY_VZHLED)
        Path(cil).write_text(text, encoding="utf-8")


def binarni(seminko, velikost, hlavicka=b"CoDeSys+\x00\x00\x00"):
    """Napodobenina binarniho souboru TwinCAT 2 (obsahuje nulove bajty)."""
    return hlavicka + random.Random(seminko).randbytes(velikost - len(hlavicka))


def upraveny(data, seminko, kolik=300):
    """Dalsi verze binarniho souboru: zmeni jen maly usek, jako pri uprave projektu."""
    r = random.Random(seminko)
    od = r.randrange(100, len(data) - kolik)
    return data[:od] + r.randbytes(kolik) + data[od + kolik:]


def tsm(rychlost, snimac=False):
    radky = ['<?xml version="1.0"?>', "<TcSmProject>", f'  <Axis Name="Dopravnik" Velo="{rychlost}"/>']
    if snimac:
        radky.append('  <Box Name="Snimac" Type="EL1008"/>')
    radky.append("</TcSmProject>")
    return ("\r\n".join(radky) + "\r\n").encode("ascii")
