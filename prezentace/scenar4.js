window.SCENAR = [
 {
  "id": "d4-uvod",
  "titul": "Díl 4: Detektiv",
  "vety": [
   "Díl čtvrtý. Detektiv, celník a lupa na bajty.",
   "Najdeme commit, který to rozbil, postavíme stráž před commit a podíváme se binárce až do bajtů."
  ]
 },
 {
  "id": "bisect-problem",
  "titul": "Kdy se to rozbilo",
  "vety": [
   "Stroj loni jel. Dnes zdvih nedojede do koncové polohy. Mezitím vzniklo deset verzí.",
   "Zkoušet je všechny jednu po druhé? To by trvalo do Vánoc.",
   "Bisect je půlí. Tisíc commitů najde na deset pokusů. Jako hra na hádání čísla, kde vždycky vyhraješ."
  ]
 },
 {
  "id": "bisect-rucne",
  "titul": "bisect ručně",
  "vety": [
   "Řekneš: teď je to špatně, verze jedna byla dobrá. Git skočí doprostřed, na verzi pět.",
   "Nahraješ ji do stroje, zdvih nedojede, takže bad. Git skočí na trojku, ta jede, good. Pak čtyřka, bad.",
   "Ty nehledáš. Ty jen zkoušíš, co ti git podá, a říkáš dobré nebo špatné."
  ]
 },
 {
  "id": "bisect-nalez",
  "titul": "Pachatel",
  "vety": [
   "Pachatel dopaden: verze čtyři, kde někdo snížil zdvih na šedesát. I s autorem a časem.",
   "Bisect reset tě vrátí do přítomnosti.",
   "Nezapomeň na něj, jinak zůstaneš bydlet v minulosti."
  ]
 },
 {
  "id": "bisect-run",
  "titul": "bisect run",
  "vety": [
   "Když se dá chyba poznat skriptem, třeba z rychlosti v souboru linka.tsm, napíšeš malý test. Nula znamená dobré, jednička špatné.",
   "Bisect run ho sám spustí na každé zkoušené verzi. Tři běhy a pachatel je známý. Ty si mezitím uvaříš kafe.",
   "Co umíš ověřit skriptem, nezkoušej rukama."
  ]
 },
 {
  "id": "hook-co",
  "titul": "Hook",
  "vety": [
   "Teď celník. Hook je skript, který git spustí sám, třeba těsně před commitem.",
   "Po založení repa je ve složce hooks jen sada ukázek s koncovkou sample. Nic z toho neběží.",
   "Když hook skončí chybou, commit neprojde. Jako závora."
  ]
 },
 {
  "id": "hook-konflikt",
  "titul": "pre-commit",
  "vety": [
   "Náš hook kontroluje, jestli v souborech nezůstaly značky konfliktu. Leží ve složce githooks přímo v repu.",
   "Někdo konflikt vyřešil napůl a chce commitovat. Hook ukáže řádky se značkami a commit zastaví.",
   "S pašovanými značkami konfliktu přes celnici neprojdeš."
  ]
 },
 {
  "id": "hook-zprava",
  "titul": "commit-msg",
  "vety": [
   "Druhý hook hlídá zprávu. Oprava je moc krátká. Hook ji vrátí. Teprve zpráva s tím, co a proč, projde.",
   "Zpráva oprava je jako lékařská zpráva bolí to. Pravda, ale k ničemu."
  ]
 },
 {
  "id": "hook-clone",
  "titul": "Hooky necestují",
  "vety": [
   "Kolega si repo naklonuje. Složka githooks přijde, ale nastavení hooks path ne. Jeho commit x projde bez kontroly.",
   "Musí si hooky zapnout sám. A přepínač no verify je stejně obejde.",
   "No verify je jako jet na červenou. Jde to, ale pak neříkej, že jsi nevěděl. Pravidla, která se nesmí obejít, patří na server."
  ]
 },
 {
  "id": "hex-otevrit",
  "titul": "Hex editor",
  "vety": [
   "Teď si vezmeme lupu. Jak vidí soubor linka.pro git? Jako hex editor.",
   "Na začátku je podpis CoDeSys, pak už jen čísla.",
   "Vlevo adresa, uprostřed šestnáct bajtů v šestnáctkové soustavě, vpravo tytéž bajty jako písmena. Tečka znamená bajt, který není písmeno."
  ]
 },
 {
  "id": "hex-tri",
  "titul": "Tři verze v hex",
  "vety": [
   "Řádek na adrese tři A deset v základní verzi.",
   "Stroj přepsal první čtyři bajty, třeba novou mez nouzového stopu.",
   "Kancelář přepsala čtyři bajty posunuté o dva. Překrývají se.",
   "Dva bajty chce každý jinak. Kdo má pravdu? Bajty to neřeknou."
  ]
 },
 {
  "id": "hex-proc",
  "titul": "Proč nespojí",
  "vety": [
   "U textu má každý řádek význam a git spojí změny na různých řádcích.",
   "U binárky neví, jestli čtyři bajty jsou číslo, kus programu nebo odkaz jinam. Spojením by vznikl nesmysl, který se ani nemusí dát otevřít.",
   "Dva kuchaři, jeden dort, stejná čokoláda. Ochutnat musíš sám, v PLC Control."
  ]
 },
 {
  "id": "d4-konec",
  "titul": "Konec dílu 4",
  "vety": [
   "Půlit, hlídat a koukat do bajtů.",
   "V dalším díle uložíme velké binárky chytřeji, přes LFS."
  ]
 }
];
