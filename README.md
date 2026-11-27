# Git do posledního bajtu

Animovaná prezentace se zvukem (47 snímků, asi 20 minut): jak git funguje, co fyzicky leží v `.git`,
proč se na stroj nenosí soubory na flashce a co se stane při návratu na starý commit (TwinCAT 2).

## Spuštění

Otevřít `prezentace/index.html` v prohlížeči. Nic se neinstaluje.
Mezerník = pauza, šipky = ručně, nabídka dole = skok na snímek.

## Úpravy (potřeba Python)

| Složka | Co v ní je |
|---|---|
| `prezentace/snimky/` | HTML snímků po kapitolách |
| `prezentace/scenar/` | komentář: jedna věta = jeden krok `data-k` |
| `prezentace/audio/` | vygenerovaný zvuk |
| `priklad/` | skripty cvičných repozitářů a jejich skutečné výstupy `vystupy.txt` |

```powershell
python priklad/vytvor_priklad.py        # nove cvicne repo v docasne slozce -> priklad/vystupy.txt
python prezentace/sestav.py             # index.html, scenar.js a zmenene mp3
python prezentace/sestav.py --bez-zvuku
```

`index.html` a `scenar.js` jsou generované, neupravovat ručně. Zvuk potřebuje `pip install edge-tts`
a internet (na službu Microsoft se posílá jen text komentáře).
