"""Ovladani virtualky git_kurz pres VNC (ceska QWERTZ klavesnice ve VM).

python doplnky/vm.py zapnout | vypnout
python doplnky/vm.py akce...   k:klavesa  t:text  c:x,y  r:x,y (prave)  w:sekundy  s:jmeno (snimek do slozky z promenne D)
Po akcich se ulozi vm.png do aktualni slozky. Vyzaduje: pip install vncdotool
"""
import os, subprocess, sys, time
from pathlib import Path

VMRUN = r"C:\Program Files\VMware\VMware Workstation\vmrun.exe"
VMX = Path.home() / "Documents/Virtual Machines/git_kurz/git_kurz.vmx"
VNC = ['RemoteDisplay.vnc.enabled = "TRUE"', 'RemoteDisplay.vnc.port = "5933"', 'RemoteDisplay.vnc.ip = "127.0.0.1"']


def nastav_vnc(zapnout):
    radky = [r for r in VMX.read_text(encoding="utf-8").splitlines() if not r.startswith("RemoteDisplay.vnc")]
    VMX.write_text("\n".join(radky + (VNC if zapnout else [])) + "\n", encoding="utf-8")


if sys.argv[1:] == ["zapnout"]:
    nastav_vnc(True)
    sys.exit(subprocess.call([VMRUN, "-T", "ws", "start", str(VMX), "gui"]))
if sys.argv[1:] == ["vypnout"]:
    subprocess.call([VMRUN, "-T", "ws", "stop", str(VMX), "hard"])
    sys.exit(nastav_vnc(False))
from vncdotool import api
c=api.connect('127.0.0.1::5933'); c.timeout=60
for a in sys.argv[1:]:
    typ,h=a.split(':',1)
    if typ=='k': c.keyPress(h)
    elif typ=='t':
        for z in h:
            k={' ': 'space', ';': '`', 'y': 'z', 'z': 'y', 'Y': 'Z', 'Z': 'Y', '-': '/', '_': 'shift-/', '/': 'shift-[', ':': 'shift-.', '=': '-', '"': 'shift-;', "'": 'shift-\\', '(': ']', '&': 'ralt-c', '@': 'ralt-v', '~': 'ralt-1', '$': 'ralt-;', '>': 'ralt-.', '<': 'ralt-,', '|': 'ralt-w', '\\': 'ralt-q', '[': 'ralt-f', ']': 'ralt-g'}.get(z,z)
            if z.isdigit(): k='shift-'+z
            if z.isupper(): k='shift-'+k.lower()
            c.keyPress(k); time.sleep(0.05)
    elif typ=='c':
        x,y=map(int,h.split(',')); c.mouseMove(x,y); c.mousePress(1)
    elif typ=='r':
        x,y=map(int,h.split(',')); c.mouseMove(x,y); c.mousePress(3)
    elif typ=='s':
        import os; c.mouseMove(1279,400); time.sleep(0.5); c.captureScreen(os.environ['D']+'/'+h+'.png')
    elif typ=='w': time.sleep(float(h))
    time.sleep(0.4)
c.captureScreen('vm.png'); c.disconnect(); api.shutdown()
