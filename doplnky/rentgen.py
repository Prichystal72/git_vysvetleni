"""Rentgen prikazu: snimek stavu cvicneho repa pred a po, z rozdilu se skladaji snimky.

Lekce popisuji soubory lekce_*.py, spousti je generuj.py. Vsechny vystupy jsou ze skutecneho gitu.
"""
import hashlib
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "priklad"))
from dilna import Dilna  # noqa: E402

E = html.escape


def obsah_linky(**zmeny):
    hodnoty = dict(dopravnik=300, otoc=95, pas=160)
    hodnoty.update(zmeny)
    return "".join(f"{k} = {v}\n" for k, v in hodnoty.items()).encode()


class Kapitola:
    """Jedna kapitola: vlastni dilna, nasbirane snimky, scenar a cviceni."""

    def __init__(self, cislo, koren):
        self.cislo = cislo
        koren = Path(koren)
        koren.mkdir(parents=True)
        self.d = Dilna(koren)
        self.d.env.update(GIT_EDITOR="true", GIT_MERGE_AUTOEDIT="no", GIT_CONFIG_COUNT="1",
                          GIT_CONFIG_KEY_0="protocol.file.allow", GIT_CONFIG_VALUE_0="always")
        self.snimky = []
        self.scenar = []
        self.cviceni = None

    # ---------- cvicna repa ----------
    def g(self, repo, *args, **kw):
        """Tichy git (priprava stavu)."""
        kw.setdefault("tise", True)
        return self.d.git(repo, *args, **kw)

    def zapis(self, cesta, data):
        self.d.zapis(cesta, data if isinstance(data, bytes) else data.encode())

    def commit(self, repo, zprava, **soubory):
        for jmeno, data in soubory.items():
            self.zapis(f"{repo}/{jmeno.replace('__', '.')}", data)
        self.g(repo, "add", "-A")
        self.g(repo, "commit", "-qm", zprava)

    def repo(self, jmeno="pc"):
        (self.d.koren / jmeno).mkdir()
        self.g(jmeno, "init", "-q", "-b", "main")

    def zaklad(self, server=True, franta=False):
        """pc se dvema commity, volitelne server hrad.git a druhy klon franta."""
        self.repo("pc")
        self.commit("pc", "Prvni verze linky", linka__txt=obsah_linky())
        self.commit("pc", "Pridan navod", navod__txt="1. zapni hlavni vypinac\n")
        if server:
            self.g(".", "init", "-q", "--bare", "-b", "main", "hrad.git")
            self.g("pc", "remote", "add", "origin", "../hrad.git")
            self.g("pc", "push", "-q", "-u", "origin", "main")
        if franta:
            self.g(".", "clone", "-q", "hrad.git", "franta")

    # ---------- snimek stavu ----------
    def _git(self, repo, *args):
        return self.d.git(repo, *args, tise=True, smi_selhat=True)

    def stav(self, repo, server):
        koren = self.d.koren / repo
        if not (koren / ".git").exists() and not (koren / "HEAD").exists():
            return {"mista": {}, "soubory": {}}
        soubory = {}
        for c in sorted(koren.rglob("*")):
            rel = c.relative_to(koren)
            if c.is_file() and ".git" not in rel.parts:
                soubory[rel.as_posix()] = c.read_bytes()
        gitdir = koren / ".git"

        def radky(*args):
            return [r for r in self._git(repo, *args).splitlines()
                    if r and not r.startswith(("fatal", "error", "warning"))]

        def refs(prefix, odkud=repo):
            vystup = self._git(odkud, "for-each-ref", "--format=%(refname:short) → %(objectname:short=7)", prefix)
            return [r for r in vystup.splitlines() if r]

        mista = {}
        mista["🧑‍🔧 stůl (soubory)"] = [f"{n}  {len(b)} B  #{hashlib.sha1(b).hexdigest()[:6]}" for n, b in soubory.items()]
        index = []
        for r in radky("ls-files", "-s"):
            meta, jmeno = r.split("\t", 1)
            rezim, blob, stupen = meta.split()
            druh = "commit" if rezim == "160000" else "blob"
            index.append(f"{jmeno}  {druh} {blob[:7]}" + (f"  stupeň {stupen}" if stupen != "0" else ""))
        mista["📦 krabice (index)"] = index
        mista["📍 HEAD"] = [(gitdir / "HEAD").read_text().strip()] if (gitdir / "HEAD").exists() else []
        mista["🔖 moje větve (refs/heads)"] = refs("refs/heads")
        mista["📥 přihrádky (refs/remotes)"] = [r for r in refs("refs/remotes") if not r.startswith("origin →")]
        zvlastni = []
        for jmeno in ("FETCH_HEAD", "ORIG_HEAD", "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "REBASE_HEAD", "BISECT_LOG"):
            c = gitdir / jmeno
            if c.exists():
                zvlastni.append(f"{jmeno}  {c.read_text(errors='replace')[:7]}" if jmeno != "BISECT_LOG" else jmeno)
        mista["📝 poznámky v .git"] = zvlastni
        mista["🗄️ šuplík (stash)"] = radky("stash", "list")
        mista["⭐ štítky (tagy)"] = refs("refs/tags")
        objekty = dict(r.split(": ") for r in radky("count-objects", "-v"))
        mista["🧱 objekty v .git"] = [f"volných {objekty.get('count', 0)}, v balících {objekty.get('in-pack', 0)}"]
        if server:
            mista["🏰 hrad (server)"] = refs("refs/heads", server) + refs("refs/tags", server)
        return {"mista": mista, "soubory": soubory}

    # ---------- skladani snimku ----------
    def snimek(self, ident, nadpis, mute, kroky, vety, trida="pohadka"):
        """kroky = HTML bloky; blok i se objevi s vetou i."""
        if len(kroky) != len(vety):
            raise SystemExit(f"{ident}: {len(kroky)} bloků, ale {len(vety)} vět.")
        telo = "\n".join(f'    <div class="blok" data-k="{i}">{b}</div>' for i, b in enumerate(kroky))
        znacka = f' <span class="mute">{E(mute)}</span>' if mute else ""
        self.snimky.append(f'  <section class="slide {trida}" id="{ident}">\n    <h2>{E(nadpis)}{znacka}</h2>\n'
                           f"{telo}\n  </section>\n")
        self.scenar.append({"id": ident, "titul": nadpis, "vety": list(vety)})

    def terminal(self, radky, trida="male", limit=9):
        if len(radky) > limit:
            radky = radky[:limit - 1] + ["…"]
        out = []
        for r in radky:
            r = r.expandtabs(4)
            barva = "p" if r.split(" ")[0].endswith(">") else "c" if any(
                s in r for s in ("CONFLICT", "rejected", "error", "fatal", "Aborting")) else ""
            out.append(f'<span class="{barva}">{E(r[:118])}</span>' if barva else E(r[:118]))
        return f'<div class="term {trida}"><pre>' + "\n".join(out) + "</pre></div>"

    def rentgen(self, ident, nadpis, prikazy, vety, repo="pc", server=None, soubor=None, mute=None, vety2=None,
                limit=7):
        """Spusti prikazy (seznam seznamu argumentu) a vyrobi snimek pred/po; s vety2 i snimek obsahu."""
        if server is None and (self.d.koren / "hrad.git").exists():
            server = "hrad.git"
        pred = self.stav(repo, server)
        od = len(self.d.radky)
        for p in prikazy:
            self.d.git(repo, *p, smi_selhat=True)
        vystup = "\n".join(self.d.radky[od:]).replace(str(self.d.koren), "C:/dilna").replace(
            self.d.koren.as_posix(), "C:/dilna").replace("\r\n", "\n").replace("\r", "\n").splitlines()
        po = self.stav(repo, server)

        zmenena, stejna = [], []
        for misto in po["mista"] or pred["mista"]:
            a, b = pred["mista"].get(misto, []), po["mista"].get(misto, [])
            if a != b:
                zmenena.append((misto, a, b))
            elif a:
                stejna.append(misto)

        def bunka(hodnoty, druhe, trida):
            if not hodnoty:
                return '<div class="rb prazdne">nic</div>'
            radky = [f'<span class="{trida if h not in druhe else ""}">{E(h[:58])}</span>' for h in hodnoty[:4]]
            if len(hodnoty) > 4:
                radky.append(f"<span>… ještě {len(hodnoty) - 4}</span>")
            return f'<div class="rb">{"".join(radky)}</div>'

        tab = ['<div class="rtab"><div class="rh">místo</div><div class="rh">PŘED</div><div class="rh">PO</div>']
        for misto, a, b in zmenena:
            tab.append(f'<div class="rm">{misto}</div>{bunka(a, b, "pryc")}{bunka(b, a, "nove")}')
        tab.append("</div>")
        tabulka = "".join(tab) if zmenena else '<div class="potreba"><b>V repozitáři se nezměnilo nic.</b></div>'
        beze = '<div class="pozn">Beze změny: <b>' + (", ".join(stejna) or "—") + "</b></div>"
        hustota = " husty" if sum(max(len(a[:5]), len(b[:5]), 1) for _, a, b in zmenena) > 9 else ""
        popisek = mute or "git " + " ".join(prikazy[0])
        if len(nadpis) + len(popisek) > 50:
            popisek = ""  # prikaz je stejne videt v terminalu
        self.snimek(ident, nadpis, popisek,
                    [self.terminal(vystup, limit=limit), f'<div class="rentgen{hustota}">{tabulka}</div>', beze], vety)
        if vety2:
            self.odkud(ident + "-obsah", nadpis + ": odkud se to vzalo" if len(nadpis) <= 30 else "Odkud se to vzalo", pred, po, repo, soubor, vety2)

    def odkud(self, ident, nadpis, pred, po, repo, soubor, vety):
        """Retez vetev -> commit -> tree -> blob a obsah souboru pred a po."""
        def kratky(*args):
            return self._git(repo, *args)[:7]

        hlava = self._git(repo, "rev-parse", "--abbrev-ref", "HEAD")
        uzly = [("📍 HEAD", hlava), ("📔 commit", kratky("rev-parse", "HEAD")),
                ("🌳 tree (seznam)", kratky("rev-parse", "HEAD^{tree}"))]
        if soubor:
            uzly.append(("🧱 blob (obsah)", kratky("rev-parse", f"HEAD:{soubor}")))
            uzly.append(("🧑‍🔧 soubor na stole", soubor))
        retez = '<div class="linie">' + '<div class="dalsi">➜</div>'.join(
            f'<div class="uzel"><small>{n}</small><b>{E(v)}</b></div>' for n, v in uzly) + "</div>"
        graf = self._git(repo, "log", "--graph", "--all", "--oneline", "--decorate", "-8").splitlines()
        stred = ""
        if soubor:
            def ukaz(stav, popis):
                data = stav["soubory"].get(soubor)
                text = "(soubor neexistuje)" if data is None else data.decode("utf-8", "replace").rstrip()
                return (f'<div class="obsah"><h4>{popis}</h4><pre>'
                        + E("\n".join(text.replace("\r", "").splitlines()[:7])) + "</pre></div>")
            stred = '<div class="sloupy">' + ukaz(pred, soubor + " PŘED") + ukaz(po, soubor + " PO") + "</div>"
        bloky = [retez, stred or self.terminal([f"{repo}> git ls-tree HEAD"] + self._git(repo, "ls-tree", "HEAD").splitlines()),
                 self.terminal([f"{repo}> git log --graph --all --oneline --decorate"] + graf)]
        self.snimek(ident, nadpis, "", bloky, vety)

    def karta(self, ident, nadpis, mute, vety, co, cte, zapisuje, soubory, odmitne, zpet, varianty=()):
        """Technicka karta prikazu; vety = 2 (sest poli, tabulka variant)."""
        pole = [("Co dělá", co), ("Co čte", cte), ("Co zapisuje", zapisuje), ("Soubory na stole", soubory),
                ("Kdy odmítne", odmitne), ("Jak zpět", zpet)]
        mrizka = '<div class="kmriz">' + "".join(
            f'<div class="kpole"><h4>{n}</h4><p>{t}</p></div>' for n, t in pole) + "</div>"
        bloky = [mrizka]
        if varianty:
            bloky.append('<div class="kvar">' + "".join(
                f"<code>{E(p)}</code><span>{t}</span>" for p, t in varianty) + "</div>")
        self.snimek(ident, nadpis, mute, bloky, vety[:len(bloky)])

    def prepinace(self, ident, nadpis, radky, vety):
        """Prehled prikazu/prepinacu; radky = [(prikaz, popis)], rozdeli se na dve poloviny po vete."""
        pul = (len(radky) + 1) // 2
        bloky = ['<div class="kvar siroka">' + "".join(f"<code>{E(p)}</code><span>{t}</span>" for p, t in cast) + "</div>"
                 for cast in (radky[:pul], radky[pul:]) if cast]
        self.snimek(ident, nadpis, "přehled", bloky, vety[:len(bloky)])

    def ted_ty(self, nazev, zadani, priprava, kroky, kontrola):
        """Cviceni: priprava = radky pro priprav.cmd, kroky = [(prikaz, co ma ucastnik videt)]."""
        k = self.cislo
        self.cviceni = dict(cislo=k, nazev=nazev, zadani=zadani, priprava=priprava, kroky=kroky, kontrola=kontrola)
        ukoly = "".join(f"<li>{z}</li>" for z in zadani)
        self.snimek(f"r{k}-ukol", "⏸️ Zastav a vyzkoušej", nazev, [
            f'<div class="term velke"><pre><span class="p">cviceni\\priprav.cmd {k}</span></pre></div>',
            f'<ol class="seznam ukoly">{ukoly}</ol>',
            '<div class="hlaska">Zastav si prezentaci. Mezerníkem pokračuješ na řešení.</div>'],
            [f"Teď ty. Na svém počítači spusť přípravu cvičení číslo {k}.",
             "Splň tyhle úkoly. Nic nepokazíš, cvičné repo je jen na hraní.",
             "Zastav si video. Až to zkusíš, pokračuj na řešení."], trida="pohadka zastav")
        strany = [kroky[i:i + 9] for i in range(0, len(kroky), 9)]
        for n, cast in enumerate(strany, 1):
            radky = "".join(f"<code>{E(p)}</code><span>{t}</span>" for p, t in cast)
            posledni = n == len(strany)
            bloky = [f'<div class="kvar siroka">{radky}</div>']
            vety = ["Tady je řešení krok za krokem. Porovnej si, co ti git napsal." if n == 1 else "Řešení pokračuje."]
            if posledni:
                bloky.append(f'<div class="potreba"><b>Kontrola:</b> {kontrola}</div>')
                vety.append("A nakonec kontrola. Pokud ti to sedí, máš splněno.")
            self.snimek(f"r{k}-reseni" + (str(n) if n > 1 else ""),
                        "Řešení a kontrola" + (f" ({n}/{len(strany)})" if len(strany) > 1 else ""),
                        nazev if len(nazev) < 25 else "", bloky, vety)
