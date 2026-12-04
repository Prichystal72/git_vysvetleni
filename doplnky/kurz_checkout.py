"""Cviceni "totez postaru": switch a restore pres git checkout (starsi systemy).

Kazdy blok zacina v ~/dilna/pc na ciste main a v tomtez stavu konci. Pripojuje je kurz.py.
"""

CD = ('cd ~/dilna/pc', 'do svého repa')
CISTO = ('git status', 'čisto', 'working tree clean')


def _vetve(jmeno):
    return [
        (f'git checkout -b {jmeno}', f'totéž co git switch -c {jmeno}', 'Switched to a new branch'),
        ('git checkout main', 'totéž co git switch main', "Switched to branch 'main'"),
        (f'git branch -d {jmeno}', 'ukliď', 'Deleted branch'),
    ]


SOUBOR = [
    ('echo "omyl" > linka.tsm', 'zničený soubor'),
    ('git checkout -- linka.tsm', 'totéž co git restore linka.tsm'),
    ('cat linka.tsm', 'je zpátky', 'Dopravnik'),
]
STARSI = [
    ('git checkout HEAD~1 -- linka.tsm', 'jako git restore --source=HEAD~1 --staged --worktree linka.tsm'),
    ('git checkout HEAD -- linka.tsm', 'a zpátky z posledního commitu'),
]
VYSVETLENI = ('<code>checkout</code> umí obojí: se jménem branch přepíná, za <code>--</code> vrací soubory. '
              '<code>switch</code> a <code>restore</code> jsou od gitu 2.23.')

# kapitola: kroky
POSTARU = {
    1: SOUBOR,
    2: _vetve('postaru-2'),
    5: SOUBOR + STARSI,
    7: _vetve('postaru-7') + SOUBOR,
    8: SOUBOR,
    9: SOUBOR + STARSI,
    11: _vetve('postaru-11'),
    12: _vetve('postaru-12'),
}


def pripoj(kurz, u):
    for kapitola, kroky in POSTARU.items():
        kurz[kapitola].append(u(kurz[kapitola][-1]['po'], 'Totéž postaru: checkout',
                                [CD, *kroky, CISTO], VYSVETLENI))
