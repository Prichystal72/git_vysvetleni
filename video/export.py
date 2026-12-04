"""Export prezentace do videa pro YouTube. Nic nenahrava a prezentaci nemeni.

  python video/export.py              vsechny kapitoly + spojene video
  python video/export.py 2 3          jen kapitoly 2 a 3
  python video/export.py 2 --sekund 20     zkouska: prvnich 20 s
Volby: --pokracovat (hotove kapitoly preskoci), --bez-znelky, --bez-titulku, --fps 30, --klid 6

Potrebuje: pip install playwright numpy ; Chrome ; ffmpeg a ffprobe v PATH.
Vystup v build/video/: mp4 (1920x1080, H.264 + AAC), .srt titulky, _popis.txt (casy kapitol), _nahled.png.

Snima po snimcich: animace se zastavi a nastavuji na presny cas, takze video je plynule
i na pomalem PC. Prvni 3 s kazdeho kroku se snimaji plne, pak jen --klid snimku za sekundu.
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from playwright.sync_api import sync_playwright

REPO = Path(__file__).resolve().parent.parent
PREZ = REPO / "prezentace"
CIL = REPO / "build" / "video"
SR = 48000
PAUZA_VETA, PAUZA_SNIMEK, CEKANI_CVICENI, PLNE = 0.45, 0.7, 10.0, 3.0

NAHRADA_ZVUKU = """
window.__efekty = [];
window.Audio = class {
  constructor(src) { this.src = src || ''; this.volume = 1; }
  play() { if (this.src.includes('efekty/')) window.__efekty.push(this.src); return Promise.resolve(); }
  pause() {}
};
"""
CAS = """([vt, od]) => { for (const a of document.getAnimations()) {
  if (a.__t0 === undefined) a.__t0 = od;
  a.pause(); a.currentTime = (vt - a.__t0) * 1000; } }"""

zvuky = {}


def nacti(cesta):
    """mp3 -> stereo float32, 48 kHz."""
    if cesta not in zvuky:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(cesta), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                           capture_output=True, check=True)
        zvuky[cesta] = np.frombuffer(r.stdout, np.float32).reshape(-1, 2)
    return zvuky[cesta]


def stranky():
    vse = {1: PREZ / "index.html"}
    for c in PREZ.glob("kapitola*.html"):
        vse[int(c.stem[len("kapitola"):])] = c
    return dict(sorted(vse.items()))


def cas_srt(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def cas_yt(t):
    t = int(t)
    return f"{t // 3600}:{t // 60 % 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60:02}:{t % 60:02}"


def kapitola(prohlizec, cislo, stranka, a):
    strana = prohlizec.new_page(viewport={"width": 1920, "height": 1080})
    strana.add_init_script(NAHRADA_ZVUKU)
    strana.goto(stranka.as_uri())
    skryt = "#ovl, #start, a.odznak, #znovu { display: none !important; }"
    if a.bez_titulku:
        skryt += " #titulek { display: none !important; }"
    strana.add_style_tag(content=skryt)
    strana.evaluate("document.fonts.ready")
    snimky = strana.evaluate("SC.map((s, i) => ({id: s.id, titul: s.titul, vety: s.vety, "
                             "zastav: slides[i].classList.contains('zastav')}))")
    nazev = strana.title()
    video = CIL / f"kapitola{cislo:02}.video.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(a.fps), "-i", "-",
         "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium",
         "-crf", "18", str(video)], stdin=subprocess.PIPE)
    stopy, titulky, znacky, chybi = [], [], [], 0
    hotovo = 0  # zapsanych snimku videa
    t = 0.0

    def snimej(od, do):
        nonlocal hotovo
        konec = round(do * a.fps)
        krok = max(1, round(a.fps / a.klid))
        posledni = None
        i = 0
        while hotovo < konec:
            vt = hotovo / a.fps
            if posledni is None or vt - od < PLNE or i % krok == 0:
                strana.evaluate(CAS, [vt, od])
                posledni = strana.screenshot(type="jpeg", quality=92)
            ff.stdin.write(posledni)
            hotovo += 1
            i += 1

    strana.evaluate(CAS, [0, 0])
    znelka = PREZ / "audio" / "znelka.mp3"
    if znelka.exists() and not a.bez_znelky:
        z = nacti(znelka)
        stopy.append((0.0, z, 0.6))
        t = len(z) / SR
        snimej(0.0, t)

    for si, s in enumerate(snimky):
        if a.sekund and t >= a.sekund:
            break
        print(f"  kapitola {cislo}: snímek {si + 1}/{len(snimky)} ({cas_yt(t)})", flush=True)
        znacky.append((t, s["titul"]))
        for k, veta in enumerate(s["vety"]):
            strana.evaluate("window.__efekty.length = 0")
            strana.evaluate("([s, k]) => jdi(s, k)", [si, k])
            efekty = strana.evaluate("window.__efekty")
            if si == 0 and k == 0:  # prvni snimek je vykresleny uz po nacteni
                efekty = ["audio/efekty/tada.mp3"]
            for e in efekty:
                if (PREZ / e).exists():
                    stopy.append((t, nacti(PREZ / e), 0.35))
            mp3 = PREZ / "audio" / f"{s['id']}_{k}.mp3"
            if mp3.exists():
                rec = nacti(mp3)
                stopy.append((t, rec, 1.0))
                delka = len(rec) / SR
            else:
                chybi += 1
                delka = 1.5 + 0.06 * len(veta)
            titulky.append((t, t + delka, veta))
            posledni = k == len(s["vety"]) - 1
            dalsi = t + delka + PAUZA_VETA + (PAUZA_SNIMEK if posledni else 0)
            if posledni and s["zastav"]:
                dalsi += CEKANI_CVICENI
            snimej(t, dalsi)
            t = hotovo / a.fps

    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg selhal.")
    zvuk = np.zeros((hotovo * SR // a.fps, 2), np.float32)
    for od, data, hlasitost in stopy:
        i = int(od * SR)
        n = min(len(data), len(zvuk) - i)
        if n > 0:
            zvuk[i:i + n] += data[:n] * hlasitost
    surovy = CIL / f"kapitola{cislo:02}.f32"
    np.clip(zvuk, -1, 1).tofile(surovy)

    nahled(strana, CIL / f"kapitola{cislo:02}_nahled.png")
    strana.close()
    if chybi:
        print(f"  POZOR: kapitole {cislo} chybí zvuk {chybi} vět (spusť prezentace/sestav.py).")
    return dict(cislo=cislo, nazev=nazev, video=video, zvuk=surovy, delka=hotovo / a.fps,
                titulky=titulky, znacky=znacky)


def nahled(strana, cil):
    """Obrazek 1280x720 z uvodniho snimku."""
    strana.evaluate("jdi(1, 0); jdi(0, SC[0].vety.length - 1)")
    strana.add_style_tag(content="#titulek { display: none !important; }")
    strana.evaluate("for (const a of document.getAnimations()) { a.pause(); a.currentTime = 3000; }")
    strana.screenshot(path=str(cil))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(cil), "-vf", "scale=1280:720", str(cil) + ".tmp.png"],
                   check=True)
    Path(str(cil) + ".tmp.png").replace(cil)


def sloz(casti, jmeno, nazev):
    """Spoji kapitoly do jednoho mp4 a zapise titulky a popis."""
    seznam = CIL / f"{jmeno}.seznam.txt"
    seznam.write_text("".join(f"file '{c['video'].name}'\n" for c in casti), encoding="utf-8")
    zvuk = CIL / f"{jmeno}.spojeny.f32"
    with zvuk.open("wb") as f:
        for c in casti:
            f.write(c["zvuk"].read_bytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(seznam),
                    "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(zvuk), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                    str(CIL / f"{jmeno}.mp4")], check=True)
    seznam.unlink()
    zvuk.unlink()

    srt, znacky, posun, n = [], [], 0.0, 0
    for c in casti:
        for od, do, veta in c["titulky"]:
            n += 1
            srt.append(f"{n}\n{cas_srt(posun + od)} --> {cas_srt(posun + do)}\n{veta}\n")
        if len(casti) > 1:
            znacky.append((posun, c["nazev"]))
        else:
            znacky += c["znacky"]
        posun += c["delka"]
    (CIL / f"{jmeno}.srt").write_text("\n".join(srt), encoding="utf-8")
    # YouTube: prvni znacka 00:00, kazda kapitola aspon 10 s
    vybrane = []
    for od, titul in znacky:
        od = od if vybrane else 0.0
        if not vybrane or od - vybrane[-1][0] >= 10:
            vybrane.append((od, titul))
    popis = nazev + "\n\n" + "\n".join(f"{cas_yt(o)} {x}" for o, x in vybrane) + "\n"
    (CIL / f"{jmeno}_popis.txt").write_text(popis, encoding="utf-8")
    print(f"hotovo: {CIL / (jmeno + '.mp4')}  ({cas_yt(posun)})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kapitoly", nargs="*", type=int)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--klid", type=int, default=6)
    ap.add_argument("--sekund", type=float, help="zkouska: skonci po tolika sekundach")
    ap.add_argument("--bez-znelky", action="store_true")
    ap.add_argument("--bez-titulku", action="store_true")
    ap.add_argument("--pokracovat", action="store_true")
    a = ap.parse_args()
    vse = stranky()
    cisla = a.kapitoly or list(vse)
    if set(cisla) - set(vse):
        sys.exit(f"Neznámá kapitola. K dispozici: {list(vse)}")
    CIL.mkdir(parents=True, exist_ok=True)
    casti = []
    with sync_playwright() as p:
        prohlizec = p.chromium.launch(channel="chrome")
        for c in cisla:
            hotove = CIL / f"kapitola{c:02}.hotovo.json"
            if a.pokracovat and hotove.exists():
                import json
                d = json.loads(hotove.read_text(encoding="utf-8"))
                d["video"], d["zvuk"] = Path(d["video"]), Path(d["zvuk"])
                casti.append(d)
                print(f"kapitola {c}: už hotová, přeskakuji")
                continue
            d = kapitola(prohlizec, c, vse[c], a)
            casti.append(d)
            sloz([d], f"kapitola{c:02}", d["nazev"])
            if not a.sekund:
                import json
                hotove.write_text(json.dumps(d, default=str, ensure_ascii=False), encoding="utf-8")
        prohlizec.close()
    if len(casti) > 1:
        sloz(casti, "pohadka", "Git jako pohádka")
    print("Mezisoubory *.video.mp4 a *.f32 jde po kontrole smazat.")


if __name__ == "__main__":
    main()
