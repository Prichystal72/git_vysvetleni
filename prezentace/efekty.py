"""Vtipne zvukove efekty k animacim (syntetizovane, bez stahovani): audio/efekty/*.mp3.

Spusteni: python efekty.py   (potrebuje numpy a ffmpeg na PATH)
"""
import subprocess
import wave
from pathlib import Path

import numpy as np

VZORKY_HZ = 44100
CIL = Path(__file__).parent / "audio" / "efekty"


def _cas(delka_s):
    return np.linspace(0, delka_s, int(VZORKY_HZ * delka_s), endpoint=False)


def _ton(frekvence_hz, t):
    """Sinus s promennou frekvenci (pole), faze = integral frekvence."""
    return np.sin(2 * np.pi * np.cumsum(frekvence_hz) / VZORKY_HZ)


def boing():
    t = _cas(0.6)
    f = 180 + 120 * np.exp(-4 * t) * np.sin(2 * np.pi * 9 * t) + 140 * t
    return _ton(f, t) * np.exp(-5 * t)


def bum():
    t = _cas(0.5)
    f = 140 * np.exp(-9 * t) + 45
    hluk = np.random.default_rng(1).normal(0, 1, t.size) * np.exp(-30 * t)
    return (_ton(f, t) * np.exp(-6 * t) + 0.5 * hluk) * 0.9


def vzum():
    t = _cas(0.45)
    f = 250 + 1600 * (t / t[-1]) ** 2
    hluk = np.random.default_rng(2).normal(0, 0.25, t.size)
    obalka = np.sin(np.pi * t / t[-1])
    return (_ton(f, t) * 0.6 + hluk) * obalka * 0.6


def pad():
    t = _cas(0.7)
    f = 1400 * np.exp(-2.2 * t) + 200
    return _ton(f, t) * np.minimum(1, 8 * t) * np.exp(-1.5 * t) * 0.6


def cink():
    t = _cas(0.9)
    return sum(a * np.sin(2 * np.pi * f * t) for f, a in ((1760, 0.6), (2640, 0.3), (3520, 0.15))) * np.exp(-6 * t)


def bzuk():
    t = _cas(0.45)
    f = 110 + 25 * np.sin(2 * np.pi * 14 * t)
    return np.sign(_ton(f, t)) * 0.35 * np.exp(-3 * t)


def krach():
    t = _cas(0.6)
    hluk = np.random.default_rng(3).normal(0, 1, t.size)
    hluk = np.convolve(hluk, np.ones(12) / 12, mode="same")
    return (hluk * 2.5 + _ton(np.full(t.size, 70.0), t)) * np.exp(-6 * t) * 0.6


def cvak():
    t = _cas(0.12)
    hluk = np.random.default_rng(4).normal(0, 1, t.size)
    return (hluk * np.exp(-120 * t) + np.sin(2 * np.pi * 2200 * t) * np.exp(-60 * t)) * 0.7


def tada():
    t = _cas(0.18)
    t2 = _cas(0.55)
    prvni = sum(np.sin(2 * np.pi * f * t) for f in (523, 659)) * np.exp(-8 * t)
    druhy = sum(np.sin(2 * np.pi * f * t2) for f in (784, 1047, 1319)) * np.exp(-4 * t2)
    return np.concatenate([prvni, druhy]) * 0.4


def uloz(jmeno, signal):
    signal = signal / max(1e-9, np.abs(signal).max()) * 0.9
    wav = CIL / f"{jmeno}.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(VZORKY_HZ)
        w.writeframes((signal * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "96k", str(CIL / f"{jmeno}.mp3")],
                   check=True)
    wav.unlink()


def main():
    CIL.mkdir(parents=True, exist_ok=True)
    for f in (boing, bum, vzum, pad, cink, bzuk, krach, cvak, tada):
        uloz(f.__name__, f())
        print("efekt", f.__name__)


if __name__ == "__main__":
    main()
