window.SCENAR = [
 {
  "id": "d5-uvod",
  "titul": "Díl 5: Velké binárky",
  "vety": [
   "Díl pátý. Velké binárky.",
   "A šatní lístek. Za chvíli pochopíte proč."
  ]
 },
 {
  "id": "lfs-proc",
  "titul": "Proč LFS",
  "vety": [
   "Bez LFS leží v historii každá verze binárky celá. A kdo klonuje, stáhne všechny verze od začátku světa.",
   "S LFS je v historii jen malý lístek. Skutečný soubor visí v šatně a stáhne se jen ten, který právě potřebuješ.",
   "Nenos kabát v kapse. Nos lístek ze šatny."
  ]
 },
 {
  "id": "lfs-track",
  "titul": "lfs track",
  "vety": [
   "Jednou zapneš LFS a řekneš, které typy souborů půjdou do šatny. Tady všechny soubory s koncovkou pro.",
   "Pravidlo se zapíše do souboru gitattributes. Ten je v repu, takže pravidlo cestuje ke všem.",
   "Pak obyčejný add a commit. Nic nového se neučíš. LFS ls files ukáže, co je v šatně."
  ]
 },
 {
  "id": "lfs-listek",
  "titul": "Lístek",
  "vety": [
   "Kolik zabírá linka.pro v commitu? Sto třicet bajtů. Ne šedesát tisíc.",
   "Protože v commitu je jen lístek: verze, otisk SHA dvě stě padesát šest a velikost.",
   "Lístek říká jen číslo věšáku a jak velký je kabát."
  ]
 },
 {
  "id": "lfs-kde",
  "titul": "Kde co je s LFS",
  "vety": [
   "Ve složce je skutečný soubor. V indexu a v historii lístek. A v šatně, ve složce git lfs objects, celý soubor.",
   "Na serveru totéž: lístek v historii, soubor v úložišti LFS.",
   "V šatně je opravdu náš projekt. Hex editor ukáže známý začátek CoDeSys."
  ]
 },
 {
  "id": "lfs-push",
  "titul": "Push a clone",
  "vety": [
   "Push pošle nejdřív kabáty do šatny na serveru, pak lístky gitem.",
   "Stroj si repo naklonuje a ve složce má skutečný soubor.",
   "Šedesát tisíc bajtů se stejným otiskem. Nic se neztratilo."
  ]
 },
 {
  "id": "lfs-bez",
  "titul": "Past bez LFS",
  "vety": [
   "Ale pozor. Na počítači bez git LFS vypadá klon úplně stejně, jen linka.pro má sto třicet bajtů.",
   "Je to lístek místo projektu. PLC Control ho neotevře a do stroje by šel nesmysl.",
   "Kdo přijde do divadla s lístkem, ale bez šatny, odejde v tričku. Git LFS tedy musí být na každém počítači, i na stroji."
  ]
 },
 {
  "id": "lfs-zamek",
  "titul": "Zámek",
  "vety": [
   "LFS umí i zámky. Pamatujete na binární konflikt? Zámek mu předejde.",
   "Zamknout jde jen na skutečném serveru. Náš cvičný server ve složce to neumí a git to poctivě napíše.",
   "Gitea zámky podporuje, ale na našem serveru to ještě nikdo nezkoušel. Nejdřív ověřit.",
   "Zámek je cedulka teď dělám linku já, kterou nejde přehlédnout."
  ]
 },
 {
  "id": "lfs-kdy",
  "titul": "LFS ano nebo ne",
  "vety": [
   "Bez LFS repo roste s každou verzí, s LFS zůstane malé.",
   "Ale LFS musí být nainstalované všude. Zato umí zámky.",
   "A při záchraně ze samotné složky git nestačí objects, potřebuješ i šatnu."
  ]
 },
 {
  "id": "d5-konec",
  "titul": "Konec dílu 5",
  "vety": [
   "Lístek v gitu, kabát v šatně.",
   "V posledním díle finty, které použiješ hned zítra v práci."
  ]
 }
];
