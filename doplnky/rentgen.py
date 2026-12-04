"""Rentgen prikazu: snimek stavu cvicneho repa pred a po, z rozdilu se skladaji snimky.

Lekce popisuji soubory lekce_*.py, spousti je generuj.py. Vsechny vystupy jsou ze skutecneho gitu.
"""
import hashlib
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "priklad"))
from dilna import Dilna  # noqa: E402

E = html.escape


SOUBORY = Path(__file__).parent.parent / "cviceni" / "soubory"
# zpravy commitu z pohadky pro verze 1..3
VERZE = ("Prvni verze linky", "Zrychlen dopravnik na 250", "Pridan snimac a jeho knihovna")
NAVOD = "zapni vypinac\n"  # stejne jako ve cviceni


def obsah_linky(dopravnik=250):
    """linka.tsm z pohadky (verze 3) s jinou rychlosti, konce radku CRLF."""
    data = (SOUBORY / "verze3" / "linka.tsm").read_bytes()
    return data.replace(b'Velo="250"', b'Velo="%d"' % dopravnik)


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

    def verze(self, n, repo="pc"):
        """Polozi do repa soubory verze n z pohadky (totez co cviceni/priprav.sh)."""
        zdroj = SOUBORY / f"verze{n}"
        for c in sorted(zdroj.rglob("*")):
            if c.is_file():
                jmeno = c.relative_to(zdroj).as_posix()
                jmeno = {"_gitignore": ".gitignore", "_gitattributes": ".gitattributes"}.get(jmeno, jmeno)
                self.zapis(f"{repo}/{jmeno}", c.read_bytes())
        self.zapis(f"{repo}/linka.log", b"log z prekladu\r\n")

    def zaklad(self, server=True, franta=False):
        """pc se tremi commity z pohadky, volitelne server server.git a druhy klon stroj."""
        self.repo("pc")
        for n, zprava in enumerate(VERZE, 1):
            self.verze(n)
            if n == 3:
                self.zapis("pc/poznamky.txt", NAVOD)
            self.commit("pc", zprava)
        if server:
            self.g(".", "init", "-q", "--bare", "-b", "main", "server.git")
            self.g("pc", "remote", "add", "origin", "../server.git")
            self.g("pc", "push", "-q", "-u", "origin", "main")
        if franta:
            self.g(".", "clone", "-q", "server.git", "stroj")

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
            vyzva = re.match(r"([\w.-]+)> (.*)", r)  # stejna jmena slozek jako v prakticke casti, vyzva jako v bash
            if vyzva:
                r = f"{vyzva[1]} $ {vyzva[2]}"
            barva = "p" if vyzva else "c" if any(
                s in r for s in ("CONFLICT", "rejected", "error", "fatal", "Aborting")) else ""
            out.append(f'<span class="{barva}">{E(r[:118])}</span>' if barva else E(r[:118]))
        return f'<div class="term {trida}"><pre>' + "\n".join(out) + "</pre></div>"

    def rentgen(self, ident, nadpis, prikazy, vety, repo="pc", server=None, soubor=None, mute=None, vety2=None,
                limit=7):
        """Spusti prikazy (seznam seznamu argumentu) a vyrobi snimek pred/po; s vety2 i snimek obsahu."""
        if server is None and (self.d.koren / "server.git").exists():
            server = "server.git"
        pred = self.stav(repo, server)
        od = len(self.d.radky)
        for p in prikazy:
            self.d.git(repo, *p, smi_selhat=True)
        vystup = "\n".join(self.d.radky[od:]).replace(str(self.d.koren), "~/dilna").replace(
            self.d.koren.as_posix(), "~/dilna").replace("\r\n", "\n").replace("\r", "\n").splitlines()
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

    def ted_ty(self, ident, titul, kroky, zmena, jinak, cast, celkem):
        """Prakticky krok: prikazy po jednom, co git vypise, co se zmenilo. Prehravac se zde zastavi."""
        radky = "".join(
            f"<code>{E(k[0])}</code><span>{E(k[1])}" + (f" → <i>{E(k[2])}</i>" if len(k) > 2 else "") + "</span>"
            for k in kroky)
        spodek = f'<div class="potreba"><b>Co se změnilo:</b> {zmena}</div>'
        if jinak:
            spodek += f'<div class="potreba jinak"><b>Když to dopadne jinak:</b> {jinak}</div>'
        znacka = f"({cast}/{celkem})" if celkem > 1 else "na svém PC"
        self.snimek(ident, "⌨️ Teď ty: " + titul, znacka,
                    [f'<div class="kvar ty{" husty" if len(kroky) > 7 else ""}">{radky}</div>', spodek],
                    [f"Teď ty. {titul}. Piš příkazy po jednom a porovnávej, co ti git odpoví." if cast == 1
                     else "Pokračuj dalšími příkazy.",
                     "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."], trida="pohadka zastav")

    def ukazka(self, ident, titul, zaznam, fotky=()):
        """Skutecne vypisy z Git Bash (z behu test_kurz.py) a obsah slozek po bloku."""
        radky = []
        for z in zaznam["kroky"]:
            vetev = f' <span class="vet">({E(z["vetev"])})</span>' if z["vetev"] else ""
            radky.append(f'<span class="cesta">{E(z["slozka"])}</span>{vetev}')
            radky.append(f'<span class="p">$ {E(z["prikaz"][:96])}</span>')
            vystup = [r.expandtabs(4) for r in z["vystup"].splitlines() if r.strip()]
            if len(vystup) > 12:
                vystup = vystup[:8] + [f"… ({len(vystup) - 11} řádků vynecháno)"] + vystup[-3:]
            radky += [E(r[:98]) for r in vystup]
        strany = []
        while radky:
            rez = min(len(radky), 24)
            while rez < len(radky) and rez > 12 and not radky[rez].startswith('<span class="cesta">'):
                rez -= 1
            strany.append(radky[:rez])
            radky = radky[rez:]

        def seznam(nadpis, polozky):
            obsah = "".join(f"<li>{E(p)}</li>" for p in polozky[:11]) + ("<li>…</li>" if len(polozky) > 11 else "")
            return f"<h4>{E(nadpis)}</h4><ul>{obsah or '<li>(prázdné)</li>'}</ul>"

        if not zaznam["kde"].startswith("~/dilna"):
            slozky = seznam("složka kurzu", ["ještě neexistuje"])
        else:
            slozky = seznam(zaznam["kde"], zaznam["obsah"])
            if zaznam["kde"] != "~/dilna":
                slozky += seznam("~/dilna", zaznam["kurz"])
        if fotky:  # skutecne snimky okna Git Bash (screeny.py) misto kresleneho terminalu
            obsahy = [f'<img class="foto" src="screeny/{f}" alt="">' for f in fotky]
        else:
            obsahy = ['<div class="term bash"><pre>' + "\n".join(s) + "</pre></div>" for s in strany]
        strany = obsahy
        for n, strana in enumerate(strany, 1):
            znacka = f"({n}/{len(strany)})" if len(strany) > 1 else "Git Bash"
            self.snimek(f"{ident}-uk" + (str(n) if n > 1 else ""), "Takhle to vypadá: " + titul if len(titul) < 28
                        else "Takhle to vypadá", znacka,
                        [strana,
                         f'<div class="slozky">{slozky}</div>'],
                        ["Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné."
                         if n == 1 else "Pokračování výpisu.",
                         "Vpravo je, co po tomhle kroku leží ve složce."], trida="pohadka ukazka")
