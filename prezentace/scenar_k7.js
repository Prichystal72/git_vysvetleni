window.SCENAR = [
 {
  "id": "k7-uvod",
  "vety": [
   "Kapitola sedmá. O Gitíkově kabele a jak to chodí v reálu.",
   "Pohádky skončily, jdeme do dílny ke skutečnému stroji s Tvinketem."
  ],
  "titul": "O Gitíkově kabele v reálu"
 },
 {
  "id": "k7-flashka",
  "vety": [
   "Nejdřív dílna bez Gitíka. Pět flashek a nikdo neví, která je pravá.",
   "Linka final, linka final dva, každá má jen kousek pravdy.",
   "A nejhorší: úprava z noční směny je jen ve stroji, nikde jinde.",
   "Flashka nemá paměť. Přinese soubor, ale ne příběh, odkud se vzal."
  ],
  "titul": "Dílna bez Gitíka"
 },
 {
  "id": "k7-kabela",
  "vety": [
   "Gitík nosí kabelu. Je to skrytá složka tečka git.",
   "Soubor hed říká, kde stojíš, a záložka main obsahuje číslo poslední fotky.",
   "Objects je album všech verzí, index je krabice. Víc kouzel tam není.",
   "Gitíkova kabela nosí celé album, ne jeden papír."
  ],
  "titul": "Co nosí Gitík v kabele"
 },
 {
  "id": "r7-catfile",
  "titul": "Rentgen: nahlédnout do objektů",
  "vety": [
   "Cat file mínus p ukáže commit, ls tree ukáže jeho seznam souborů.",
   "Oba příkazy jen čtou.",
   "Takhle si řetěz commit, seznam, obsah projdeš vlastníma rukama."
  ]
 },
 {
  "id": "r7-ty1",
  "titul": "⌨️ Teď ty: Podívej se do kabely",
  "vety": [
   "Teď ty. Podívej se do kabely. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r7-ty1-uk",
  "titul": "Takhle to vypadá: Podívej se do kabely",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r7-ty1-uk2",
  "titul": "Takhle to vypadá: Podívej se do kabely",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r7-ty1-uk3",
  "titul": "Takhle to vypadá: Podívej se do kabely",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "k7-blob",
  "vety": [
   "Podívejme se do kabely lupou, až na bajty.",
   "Fotka souboru linka tečka té es em leží na disku zabalená, sto dvacet dva bajtů. Zabalená znamená stlačená, jako zip. Proto má jen sto dvacet dva bajtů, i když soubor je větší.",
   "Po rozbalení je tam štítek blob a za ním celý soubor, bajt po bajtu. Shoda.",
   "Blob je celý soubor, jen zmáčknutý. Žádné kousíčky."
  ],
  "titul": "Jedna fotka zblízka"
 },
 {
  "id": "k7-cele",
  "vety": [
   "Každá verze je uložená celá. Tři verze projektu, tři celé soubory po šedesáti tisících bajtech.",
   "Knihovna, která se nezměnila, má ve všech verzích stejný otisk. Je uložená jen jednou. Otisk je číslo spočítané z obsahu souboru. Stejný obsah dá vždycky stejné číslo, a proto Gitík pozná, že ho už má.",
   "Gitík je lakomý: co se nezměnilo, uloží jen jednou."
  ],
  "titul": "Celé soubory, ne rozdíly"
 },
 {
  "id": "r7-ty2",
  "titul": "⌨️ Teď ty: Obsah přímo z objektu",
  "vety": [
   "Teď ty. Obsah přímo z objektu. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r7-ty2-uk",
  "titul": "Takhle to vypadá: Obsah přímo z objektu",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "k7-gc",
  "vety": [
   "Když kabela přetéká, git gc ji zabalí. Starší verze uloží jen jako rozdíl. Gc znamená garbage collect, úklid. Volné fotky nacpe do jednoho balíku, takzvaného packu.",
   "Ale když ji chceš, vydá ji zase celou, šedesát tisíc bajtů. Rozdíl se po vytažení zase poskládá zpátky do celého souboru. Proto otisk sedí bajt po bajtu.",
   "Uvnitř balí, ven vydává celé."
  ],
  "titul": "Když kabela přetéká"
 },
 {
  "id": "r7-gc",
  "titul": "Rentgen: git gc",
  "vety": [
   "Úklid kabely. Gc zabalí volné objekty do balíku.",
   "Změnil se jen způsob uložení objektů.",
   "Čísla commitů, větve ani soubory se nezměnily."
  ]
 },
 {
  "id": "r7-ty3",
  "titul": "⌨️ Teď ty: Ukliď kabelu",
  "vety": [
   "Teď ty. Ukliď kabelu. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r7-ty3-uk",
  "titul": "Takhle to vypadá: Ukliď kabelu",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "k7-noc",
  "vety": [
   "Noční směna opravila nouzový stop přímo na stroji a poslala to. Kancelář zkouší puš a brána je zavřená.",
   "Pul ohlásí konflikt binárního souboru tečka pro.",
   "Git neumí binárky spojit. Vybereš jednu verzi a druhou změnu dodělá člověk v Tvinketu.",
   "S flashkou by noční oprava tiše zmizela. Gitík ji chytil na bráně."
  ],
  "titul": "Noční směna sáhla na stroj"
 },
 {
  "id": "k7-cas",
  "vety": [
   "Stroj času v reálu. Takhle vypadá složka dnes.",
   "A takhle po přepnutí na první komit.",
   "Knihovna snímače zmizela, projekt se přepsal na starou verzi. Nesledovaná poznámka a ignorovaný log zůstaly ležet."
  ],
  "titul": "Stroj času v reálu"
 },
 {
  "id": "r7-ty5",
  "titul": "⌨️ Teď ty: Stroj času a důkaz",
  "vety": [
   "Teď ty. Stroj času a důkaz. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r7-ty5-uk",
  "titul": "Takhle to vypadá: Stroj času a důkaz",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r7-ty5-uk2",
  "titul": "Takhle to vypadá: Stroj času a důkaz",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r7-ty6",
  "titul": "⌨️ Teď ty: Totéž postaru: checkout",
  "vety": [
   "Teď ty. Totéž postaru: checkout. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r7-ty6-uk",
  "titul": "Takhle to vypadá: Totéž postaru: checkout",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r7-ty6-uk2",
  "titul": "Takhle to vypadá: Totéž postaru: checkout",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "k7-dukaz",
  "vety": [
   "Je stará verze opravdu přesně taková, jako tehdy?",
   "Pro každý komit jsme soubory obnovili a porovnali otisky šá dvě stě padesát šest. Všude shoda. Šá dvě stě padesát šest je otisk spočítaný úplně mimo git. Kdyby se změnil jediný bajt, otisk by byl úplně jiný.",
   "Seznam souborů s velikostmi ukáže, co přesně v té fotce je.",
   "Binárky Tvinketu dva se vrátí bajt po bajtu. Jinak by neseděl otisk."
  ],
  "titul": "Důkaz: přesně tytéž bajty"
 },
 {
  "id": "k7-poskozeni",
  "vety": [
   "A co když se na disku něco pokazí?",
   "Otočili jsme jediný bajt a git fsck to okamžitě našel.",
   "Kontrolní součet nesedí. Pokažená fotka tiše neprojde."
  ],
  "titul": "Pokažená fotka se prozradí"
 },
 {
  "id": "r7-fsck",
  "titul": "Rentgen: git fsck",
  "vety": [
   "Smazali jsme commit a i reflog. Fsck najde objekty, na které nic neukazuje.",
   "Fsck nic nemění.",
   "Dokud je gc neuklidí, jdou ještě zachránit."
  ]
 },
 {
  "id": "r7-ty4",
  "titul": "⌨️ Teď ty: Zkontroluj zdraví",
  "vety": [
   "Teď ty. Zkontroluj zdraví. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r7-ty4-uk",
  "titul": "Takhle to vypadá: Zkontroluj zdraví",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "k7-crlf",
  "vety": [
   "Jedna past, kterou jsme naměřili na tomhle počítači: auto cé er el ef.",
   "Gitík varuje, že změní konce řádků, a soubor opravdu narostl z třiceti dvou na třicet tři bajtů.",
   "Lék je jeden řádek v tečka git atribjůts: hvězdička mínus text."
  ],
  "titul": "Naměřená past"
 },
 {
  "id": "k7-zachrana",
  "vety": [
   "Povodeň v dílně. Soubory pryč, zbyla jen kabela.",
   "Status ukáže písmeno D u všeho: na stole nic není.",
   "Ristór tečka vrátí všechno z kabely. Dílna je zpátky.",
   "Dokud žije složka tečka git, žije i projekt."
  ],
  "titul": "Povodeň v dílně"
 },
 {
  "id": "k7-pravidla",
  "vety": [
   "Pravidla dílny. Na stroj jen přes git, ne flashkou.",
   "Po nahrání do stroje komit a štítek, ať víš, co ve stroji běží.",
   "Do komitu patří tečka pro, tečka té es em, knihovny, tečka er í i tečka cé í.",
   "Hvězdička mínus text v atributech, ať Gitík nesahá na bajty.",
   "A nikdy puš fórs.",
   "Flashka nese soubor, git nese příběh."
  ],
  "titul": "Pravidla dílny"
 },
 {
  "id": "r7-karta",
  "titul": "Karta: pod kapotou",
  "vety": [
   "Karta vnitřních příkazů.",
   "A jejich varianty."
  ]
 },
 {
  "id": "k7-konec",
  "vety": [
   "A Gitík s kabelou chodí dílnou dodnes.",
   "Kdo chce úplné podrobnosti, najde je v dílu do posledního bajtu."
  ],
  "titul": "A Gitík s kabelou chodí dílnou dodnes"
 }
];
