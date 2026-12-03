window.SCENAR = [
 {
  "id": "d3-uvod",
  "titul": "Díl 3: Pořádek",
  "vety": [
   "Díl třetí. Pořádek v dílně.",
   "Naučíme se soubor vykopnout, ignorovat, commity rozdrtit a zazipovat, a konečně pochopit, co je vlastně na serveru."
  ]
 },
 {
  "id": "vykopnout",
  "titul": "Vykopnout soubor",
  "vety": [
   "Do gitu omylem spadla záloha linka.bak. Chceme ji vykopnout ze hřiště, ale ne z disku.",
   "Ls files ukáže, co git sleduje. Záloha je mezi nimi.",
   "Git rm s přepínačem cached ji vyřadí jen z indexu.",
   "Status ukazuje oboje najednou: v krabici smazaná, na disku nesledovaná. Soubor nikam neodletěl."
  ]
 },
 {
  "id": "vykopnout-mista",
  "titul": "Kde co je po vykopnutí",
  "vety": [
   "Ve složce záloha leží dál a díky pravidlu v gitignore už ji git přehlíží. V indexu není.",
   "Nový commit ji nemá. Ale log ukáže, že starý commit ji pořád obsahuje.",
   "Git nezapomíná. Když do commitu omylem spadne heslo, nemazat, ale heslo změnit."
  ]
 },
 {
  "id": "rm",
  "titul": "git rm",
  "vety": [
   "Obyčejný git rm smaže soubor i z disku. Ze starého commitu ho ale vytáhneš kdykoli.",
   "Rozdíl je jednoduchý: s cached zůstane na disku, bez cached zmizí i odtud."
  ]
 },
 {
  "id": "ignor",
  "titul": "gitignore",
  "vety": [
   "Gitignore je vyhazovač u dveří. Logy dovnitř nesmí. Jen jeden VIP log ano.",
   "Pravidla: typy souborů s hvězdičkou, složka s lomítkem na konci, lomítko na začátku jen pro kořen, vykřičník jako výjimka.",
   "Status s přepínačem ignored ukáže výsledek. Dva otazníky jsou noví hosté, dva vykřičníky vyhození."
  ]
 },
 {
  "id": "ignor-proc",
  "titul": "check-ignore",
  "vety": [
   "Proč byl někdo vyhozen? Check ignore s v řekne soubor, číslo řádku a pravidlo.",
   "A u výjimky ukáže vykřičník. Soubor ve složce knihovny temp neodpovídá ničemu, protože lomítko na začátku platí jen pro kořen.",
   "Shrnutí čtyř druhů pravidel."
  ]
 },
 {
  "id": "drtic",
  "titul": "merge --squash",
  "vety": [
   "Ladění dopravníku dalo čtyři commity: dvě stě deset, dvacet, patnáct, osmnáct. Do main chceš jeden.",
   "Hodíme je do drtiče.",
   "Merge squash slisuje všechny změny do jedné krabice a commit z nich udělá jeden úhledný kvádr. Větev ladění pak smažeme."
  ]
 },
 {
  "id": "reset-soft",
  "titul": "reset --soft",
  "vety": [
   "Vlastní tři pokusy rozdrtíš i bez větve.",
   "Reset soft o tři commity zpět. Změny zůstanou v krabici, commit je uloží jako jeden.",
   "Soft posouvá jen jmenovku větve. Složka i krabice zůstanou, nic se neztratí.",
   "Ale jen u neodeslaných commitů. Jinak by tě push odmítl a svádělo by to k force."
  ]
 },
 {
  "id": "srovnani",
  "titul": "Spojit, zipovat, drtit",
  "vety": [
   "Tři způsoby, jak dát práci dohromady. Merge spojí linie, zip je seřadí, drtič je slisuje.",
   "Merge nechá otisky být. Zip a drtič vytváří nové commity.",
   "Proto po odeslání bezpečně jen merge."
  ]
 },
 {
  "id": "sklady",
  "titul": "Lokální a vzdálený",
  "vety": [
   "Lokální repo a vzdálené repo jsou dva sklady. Mezi nimi jezdí náklaďák: push a fetch.",
   "Nové repo o žádném serveru neví. Remote add mu dá adresu pod přezdívkou origin.",
   "Push s u pošle větev a zapamatuje si spojení. Objeví se remotes origin main.",
   "Pozor: origin main není server. Je to tvoje poslední fotka serverové větve."
  ]
 },
 {
  "id": "origin-fotka",
  "titul": "origin/main je fotka",
  "vety": [
   "Stroj mezitím něco poslal. Status přesto hlásí, že je vše v pořádku. Podle staré fotky.",
   "Teprve fetch fotku obnoví. Najednou jsi o jeden commit pozadu.",
   "Rychlé dorovnání a jsi zase srovnaný."
  ]
 },
 {
  "id": "vzdalena-vetev",
  "titul": "Větev na serveru",
  "vety": [
   "Větev pokus pošleme na server. Ls remote ukáže, že ji server má.",
   "Push s delete ji ze serveru smaže. U tebe zůstane s poznámkou gone.",
   "Gone znamená: na serveru už není. Lokální kopii smažeš sám."
  ]
 },
 {
  "id": "d3-konec",
  "titul": "Konec dílu 3",
  "vety": [
   "Soubor může být ve složce, v krabici, v albu a na serveru. Pokaždé jinak.",
   "Fetch a status s s b ti řeknou, kde přesně co je. Díky za pozornost."
  ]
 }
];
