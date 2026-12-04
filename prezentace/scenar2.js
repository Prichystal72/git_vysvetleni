window.SCENAR = [
 {
  "id": "d2-uvod",
  "titul": "Díl 2: Konflikty",
  "vety": [
   "Díl druhý. Dva lidé, jeden soubor a jedno lano.",
   "Kdo vyhraje přetahovanou? Spoiler: když to uděláte špatně, prohrají oba."
  ]
 },
 {
  "id": "text-spoji",
  "titul": "Text se spojí sám",
  "vety": [
   "Stroj zvedl rychlost zdvihu, kancelář rychlost dopravníku. Každý jiný řádek téhož souboru.",
   "Pull řekne: spojeno. Žádná otázka, žádné drama. Git je tu diplomat.",
   "Ve výsledku je obojí: dopravník dvě stě padesát i zdvih sto dvacet."
  ]
 },
 {
  "id": "text-konflikt",
  "titul": "Textový konflikt",
  "vety": [
   "Teď oba změní tentýž řádek. Jeden chce dvě stě šedesát, druhý dvě stě čtyřicet.",
   "Git zvedne ruce: konflikt. Neví, kdo z vás má pravdu, a hádat nebude.",
   "Do souboru vloží obě verze a mezi ně značky, jako rozhodčí čáru na hřišti.",
   "Nahoře je tvoje verze, dole ta ze serveru. Rozhodnout musíš ty."
  ]
 },
 {
  "id": "text-mista",
  "titul": "Kde co je při konfliktu",
  "vety": [
   "Kde teď co leží? Ve složce je soubor se značkami. Nikde jinde takový není.",
   "V indexu leží tři celé verze: jednička je společný základ, dvojka tvoje, trojka cizí. Hotový výsledek tam zatím není.",
   "V lokálním repu jsou oba commity, spojovací ještě chybí. Server tvůj commit ještě nemá.",
   "Příkaz ls-files s přepínačem u ty tři verze ukáže i s jejich otisky."
  ]
 },
 {
  "id": "text-reseni",
  "titul": "Vyřešení textu",
  "vety": [
   "V editoru smažeš značky a necháš správnou hodnotu.",
   "Add řekne gitu: vyřešeno. Tři verze v indexu zmizí a zůstane jedna.",
   "Commit dokončí spojení. V grafu je vidět, jak se linie rozdělila a zase srostla.",
   "Takže add tu neznamená přidat, ale hotovo, můžeš to zapsat."
  ]
 },
 {
  "id": "binar-konflikt",
  "titul": "Binární konflikt",
  "vety": [
   "A teď binárka. Spojit dva projekty PLC je jako slepit dva různé dorty lepicí páskou.",
   "Git to ani nezkouší. Napíše, že binární soubory spojit neumí.",
   "Ve složce nejsou žádné značky. Leží tam tvoje verze, celá a beze změny."
  ]
 },
 {
  "id": "binar-tri",
  "titul": "Tři verze binárky",
  "vety": [
   "Kde jsou ostatní verze? Pořád v indexu, schované pod čísly.",
   "Tři otisky: základ, moje a stroj.",
   "Otisk souboru ve složce spočítáme. Shoduje se s dvojkou.",
   "Důkaz, že ve složce je tvoje verze. Žádné hádání, jen otisky."
  ]
 },
 {
  "id": "binar-vytahni",
  "titul": "Vytáhnout tři verze",
  "vety": [
   "Finta: každou verzi si vytáhni do vlastního souboru. Dvojtečka a číslo vybere verzi z indexu.",
   "Ve složce teď leží všechny tři vedle sebe. Otevřeš je v PLC Control a porovnáš.",
   "V Git Bash je to v pořádku. Pozor na PowerShell pět, ten by binárku při přesměrování rozbil."
  ]
 },
 {
  "id": "binar-abort",
  "titul": "merge --abort",
  "vety": [
   "Nechceš to teď řešit? Merge abort je nouzová brzda. Vše je jako před pull.",
   "Jen tvoje vytažené kopie zůstaly. Git je nesleduje, tak se jich ani nedotkne. Úklid je na tobě."
  ]
 },
 {
  "id": "binar-vybrat",
  "titul": "Vybrat verzi",
  "vety": [
   "Řešení: checkout theirs vezme cizí verzi, ours tvoji.",
   "Otisk teď sedí s trojkou. Ve složce je verze ze stroje.",
   "Do ní v PLC Control znovu doplníš svou recepturu, pak add, commit a push.",
   "Recepturu jsi tedy dělal dvakrát. Binární konflikt se platí časem."
  ]
 },
 {
  "id": "prevence",
  "titul": "Prevence",
  "vety": [
   "Lepší je konfliktu předejít. Fetch stáhne novinky, ale tvou složku nechá být. Status řekne: jsi o jeden pozadu.",
   "Log od tebe po origin main jen pro soubor linka.pro ukáže, že na něm stroj mezitím pracoval.",
   "Tak nejdřív pull. Rychlé dorovnání, žádný konflikt.",
   "Pravidlo zní: pull dřív, než otevřeš projekt. A kolegovi řekni, že teď děláš linku ty."
  ]
 },
 {
  "id": "cherry",
  "titul": "cherry-pick",
  "vety": [
   "Finty. Ve větvi zkouška jsou tři commity, ale do main chceš jen jeden. Jako utrhnout jednu třešeň a ne celou větev.",
   "Log ukáže, co má zkouška navíc proti main: rychlost, opravu knihovny a filtr.",
   "Cherry pick s otiskem opravy. Do main přijde jen ta jedna změna."
  ]
 },
 {
  "id": "cherry-co",
  "titul": "Kopie, ne přesun",
  "vety": [
   "V main je nový commit se stejnou zprávou.",
   "A ve větvi zkouška je originál pořád na svém místě.",
   "Má ale jiný otisk. Je to kopie změny, ne přestěhování commitu.",
   "Filtr ani rychlost tři sta do main nepřišly. Přesně jak jsme chtěli."
  ]
 },
 {
  "id": "soubor-z-vetve",
  "titul": "Jeden soubor z větve",
  "vety": [
   "Někdy nechceš commit, ale jen jeden soubor. Diff stat ukáže, v čem se větve liší.",
   "Restore se zdrojem zkouška přinese jen linka.tsm. Status hlásí změněný soubor.",
   "Diff ukáže proč: rychlost dopravníku tři sta.",
   "Soubor je zatím jen ve složce. Do historie ho dostane až add a commit."
  ]
 },
 {
  "id": "zip",
  "titul": "pull --rebase",
  "vety": [
   "Znáte zipování na dálnici? Dva pruhy, auta se střídají a vznikne jeden pruh. Pull s rebase dělá totéž s commity.",
   "Před ním se linie rozdvojila: můj pás a otoč ze stroje.",
   "Po něm je jedna rovná řada. Můj commit se zařadil za ten ze stroje. Žádný spojovací commit.",
   "Ale pozor: můj commit dostal nový otisk. Proto to smíš dělat jen s commity, které ještě nikdo nemá."
  ]
 },
 {
  "id": "stitek",
  "titul": "Štítek",
  "vety": [
   "Po nahrání do stroje přilepíme štítek, jako zlatou hvězdu za dobrou práci.",
   "Push napíše, že je vše aktuální. A server štítek přitom nemá! Obyčejný push štítky neposílá.",
   "Teprve push se jménem štítku ho na server dostane.",
   "Takže co kde není: štítek může být jen u tebe. Ověříš to příkazem ls remote."
  ]
 },
 {
  "id": "amend",
  "titul": "commit --amend",
  "vety": [
   "Commit hotový a vzápětí zjistíš, že chybí nová knihovna. Status říká ahead, tedy ještě neodesláno.",
   "Add knihovny a commit s amend. Poslední commit se přepíše i s knihovnou.",
   "Otisk se změnil. Proto amend jen u neodeslaného commitu. Odeslaný by ses snažil přepsat kolegům pod rukama."
  ]
 },
 {
  "id": "uklid",
  "titul": "Úklid",
  "vety": [
   "Add tečka a do krabice spadla i kopie projektu a tvoje poznámky. To nechceme.",
   "Restore staged je z krabice vyndá. Ze složky nezmizí, jsou zase nesledované.",
   "Clean s n jen ukáže, co by smazal. Ignorovaný log neukazuje, ten nechá být.",
   "Clean s f opravdu maže.",
   "A nevratně, bez koše. Proto vždy nejdřív zkouška s n."
  ]
 },
 {
  "id": "stash-u",
  "titul": "stash -u",
  "vety": [
   "Šuplík stash má háček. Nové, nesledované soubory se do něj nevejdou.",
   "Obyčejný stash uklidil změnu linky, ale poznámky zůstaly ležet na stole.",
   "Stash s u bere i nové soubory. Stůl je čistý a pop všechno vrátí."
  ]
 },
 {
  "id": "historie",
  "titul": "Historie",
  "vety": [
   "Kdo sahal na linka.pro? Log s dvěma pomlčkami a jménem souboru ukáže jen jeho historii i s autory.",
   "U textu jde ještě dál blame: u každého řádku napíše, kdo a kterým commitem ho naposled změnil.",
   "A přepínač velké S najde commity, kde se nějaký text objevil nebo zmizel. Třeba rychlost dvě stě šedesát.",
   "Blame funguje jen u textu. U binárek se spoléháš na dobré zprávy commitů. Takže pište je, jako by je četl detektiv."
  ]
 },
 {
  "id": "d2-tahak",
  "titul": "Tahák",
  "vety": [
   "Tahák. Konflikty: zrušit merge, nebo u binárky vybrat jednu verzi.",
   "Přenos mezi větvemi: celý commit cherry pickem, jeden soubor přes restore se zdrojem.",
   "Úpravy vlastní historie, jen dokud není odeslaná: pull s rebase a amend.",
   "A úklid: vyndat z krabice a odložit i nové soubory."
  ]
 },
 {
  "id": "d2-konec",
  "titul": "Konec dílu 2",
  "vety": [
   "Konflikt binárky znamená práci dvakrát.",
   "Proto nejdřív pull a teprve potom PLC Control. V dalším díle uděláme pořádek."
  ]
 }
];
