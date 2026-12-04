window.SCENAR = [
 {
  "id": "k4-uvod",
  "titul": "O ponkách a stroji času",
  "vety": [
   "Kapitola čtvrtá. O ponkách a stroji času.",
   "Pepa má najednou tři úkoly. Opravit stop, zkusit novou rychlost a vymyslet recepturu. Kdyby všechno dělal na jednom stole, šroubky by se pomíchaly."
  ]
 },
 {
  "id": "k4-historie",
  "vety": [
   "Pozor, důležitá poznámka. Dřív žádný svič nebyl. Do roku dva tisíce devatenáct se všechno dělalo příkazem checkout: ponky, portál i vracení souborů.",
   "Teprve git verze dva celá dvacet tři v srpnu dva tisíce devatenáct přinesl svič pro ponky a ristór pro soubory.",
   "Dnes fungují oba. Staré návody, skripty a kolegové pořád píšou checkout.",
   "Uvidíš-li checkout, nelekni se, je to dědeček sviče. A na hodně starém gitu svič vůbec není, ověříš to příkazem git mínus mínus verze."
  ],
  "titul": "Pozor: dřív byl jen checkout"
 },
 {
  "id": "k4-ponk",
  "titul": "Nový ponk",
  "vety": [
   "Proto si postaví nový ponk. Switch s přepínačem c vytvoří novou větev a rovnou k ní přejde. Přeloženo: přešel jsem k novému ponku zkouška rychlost.",
   "Commit na novém ponku přidá vagon jen na jeho kolej. Main stojí tam, kde stál.",
   "Hlavní ponk zůstal čistý. Nový jede dál."
  ]
 },
 {
  "id": "k4-zpatky",
  "titul": "Zpátky k main",
  "vety": [
   "Pepa se vrátí k hlavnímu ponku. Branch s v ukáže oba ponky.",
   "Přeloženo: main je srovnaný s hradem. Hvězdička znamená, tady teď stojíš. A druhý ponk má svou vlastní fotku.",
   "Na stole je zase rychlost z main. Zkouška nezmizela, jen leží na svém ponku.",
   "Switch mínus je tlačítko zpět."
  ]
 },
 {
  "id": "k4-head",
  "titul": "HEAD",
  "vety": [
   "Jak Gitík ví, kde stojíš? Ve skryté komůrce je soubor HEAD.",
   "Je v něm jediný řádek: stojím u ponku main. A soubor ponku main obsahuje jediný otisk.",
   "Větev je lísteček s jedním otiskem. HEAD je lísteček se jménem větve. Žádná magie."
  ]
 },
 {
  "id": "k4-seznam",
  "titul": "Úklid ponků",
  "vety": [
   "Branch vypíše všechny ponky. Minus m přejmenuje, minus d vyhodí lísteček receptura. Fotky z ní jsou bezpečně v main.",
   "Ale ponk pokus filtr d smazat nechce.",
   "Přeloženo: na tomhle ponku je práce, kterou nikde jinde nemáš. Když víš, co děláš, použij velké D.",
   "Malé d je opatrný uklízeč. Velké D je bagr."
  ]
 },
 {
  "id": "k4-minus",
  "titul": "switch -",
  "vety": [
   "Switch s pomlčkou skočí na ponk, kde jsi byl naposledy.",
   "Tady z pokusu zpátky na main.",
   "Jako tlačítko předchozí program na ovladači od televize."
  ]
 },
 {
  "id": "k4-portal",
  "titul": "Stroj času",
  "vety": [
   "A teď stroj času. Pepa chce vidět, jak linka vypadala v první verzi.",
   "Switch detach a otisk první fotky. Přeloženo: stojíš u první fotky a stůl se přestavěl na tehdejší stav. Detach znamená odpojit. Hed, tedy ukazatel kde stojíš, se odpojí od jmenovky main a ukazuje rovnou na starou fotku. Main zůstal tam, kde byl.",
   "Odpojený hed znamená výlet do minulosti. Nic tam nestav bez větve."
  ]
 },
 {
  "id": "k4-stul",
  "titul": "Co se stalo se stolem",
  "vety": [
   "Rozebereme to do šroubku. Před cestou: deset souborů, každý se svým otiskem.",
   "Po cestě: devět souborů.",
   "Knihovna snímače zmizela, v první verzi ještě nebyla. Projekt a jeho soubory mají jiné otisky, jsou to tehdejší bajty. A log s poznámkou zůstaly, protože na ignorované a nesledované Gitík nesahá.",
   "Než přepneš ponk, ukliď stůl, nebo ho schovej do stashe."
  ]
 },
 {
  "id": "k4-detached",
  "titul": "Odpojená hlava",
  "vety": [
   "Status hlásí HEAD detached. Strašidelné jméno.",
   "Přeloženo: stojíš u fotky, ne u ponku. Žádná jmenovka tě nesleduje.",
   "Kdybys tu udělal commit, je jako stopa ve sněhu. Až odejdeš, zasype ho sníh. Chceš ho zachovat? Postav si tu nový ponk switch c.",
   "Domů se vrátíš switch main. Odpojená hlava nebolí, jen si nepiš na zeď, kterou nikdo neuvidí."
  ]
 },
 {
  "id": "k4-nepustim",
  "titul": "Nepustím tě",
  "vety": [
   "Jindy měl Pepa na stole rozdělanou úpravu a chtěl cestovat. Gitík ho nepustil.",
   "Přeloženo: tvou rozdělanou práci bych přepsal. Vyfoť ji, nebo ji schovej do šuplíku. A slovo aborting znamená: nikam nejdu a nic neměním.",
   "Git tě nepustí, aby ti nesnědl práci. Hodný git."
  ]
 },
 {
  "id": "k4-supl",
  "titul": "Tajný šuplík",
  "vety": [
   "Na to je tajný šuplík. Stash.",
   "Stash push s popiskem schová stůl i krabici do šuplíku. Stash list ukáže, co v šuplíku je.",
   "Přeloženo: uklidil jsem to do šuplíku s cedulkou rozdělané. Šuplík nula je ten poslední. A stůl je čistý, můžeš cestovat. Stash zavináč nula je adresa šuplíku. Vrátíš ho příkazem stash pop: věci se vybalí na stůl a šuplík se vyprázdní."
  ]
 },
 {
  "id": "k4-pop",
  "titul": "stash pop",
  "vety": [
   "Po návratu stash pop vytáhne práci zpátky na stůl.",
   "Přeloženo: úprava linka.pro je zpět. A dropped znamená, že šuplík nula je prázdný.",
   "Ale pozor, šuplík má háček. Nové, nesledované soubory do něj nepadnou.",
   "Bez přepínače u zůstanou poznámky ležet na stole."
  ]
 },
 {
  "id": "k4-checkout",
  "titul": "Dědeček checkout",
  "vety": [
   "Na konec dědeček checkout. Umí udělat ponk, přejít k ponku i vrátit soubor.",
   "Dnes na to máme dva mladší příkazy. Switch pro ponky a restore pro soubory. Checkout s dvěma pomlčkami a souborem zahodí tvoje úpravy navždy. Dvě pomlčky říkají: dál už nejsou přepínače ani větve, jen jména souborů. Tak git ví, že main je soubor, ne větev.",
   "Checkout je švýcarský nůž. Jedna čepel krájí chleba, druhá tvoji práci. Bez varování."
  ]
 },
 {
  "id": "k4-shrnuti",
  "vety": [
   "Shrnutí. Branch mínus vé vé ukáže všechny ponky a hvězdičkou ten, u kterého stojíš.",
   "Stash list ukáže šuplík. A status hlášení HEAD no branch znamená, že jsi v portálu do minulosti.",
   "Než se do něčeho pustíš, mrkni na status. Ušetří to spoustu slz."
  ],
  "titul": "Shrnutí: kde jsem a co mám schované"
 },
 {
  "id": "k4-konec",
  "titul": "Konec kapitoly",
  "vety": [
   "Každá věc svůj ponk.",
   "A než skočíš strojem času, zeptej se status, ať ti nic nezůstane na stole."
  ]
 }
];
