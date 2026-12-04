window.SCENAR = [
 {
  "id": "k6-uvod",
  "vety": [
   "Kapitola šestá. O třešních, zipu a drtiči.",
   "Dnes se Pepa naučí kouzla pro pokročilé. Pozor, některá jsou ostrá!"
  ],
  "titul": "O třešních, zipu a drtiči"
 },
 {
  "id": "k6-tresne",
  "vety": [
   "Na ponku zkouška visí opravená knihovna. Pepa ji chce na main, ale bez zbytku pokusů.",
   "Nejdřív se podívá, co má zkouška navíc.",
   "Pak utrhne jedinou třešeň: git cherry-pick a otisk té fotky.",
   "Git hlásí: na main je nová fotka se stejnou změnou a přibyl soubor Snimac.lib.",
   "Utrhni jednu třešeň, ne celý strom."
  ],
  "titul": "Utrhnout jednu třešeň"
 },
 {
  "id": "k6-kopie",
  "vety": [
   "A teď do šroubku. Na main je nová fotka.",
   "A na zkoušce? Původní fotka tam visí pořád.",
   "Stejná změna, ale jiný otisk. Nová fotka má jiného rodiče, a tak i jiný otisk.",
   "Cherry-pick je kopírka, ne stěhovák. Třešeň visí na stromě dál."
  ],
  "titul": "Kopie, ne přesun"
 },
 {
  "id": "k6-zip",
  "vety": [
   "Zip na silnici. Dvě řady aut se střídavě zařadí do jedné.",
   "Graf ukazuje rozjetou linii: Franta poslal svou fotku, Pepa má svou.",
   "Pull s přepínačem rebase nespojuje svatbou, ale zařadí Pepovu fotku až za Frantovu. Technicky: git si Pepovu fotku odloží, stáhne Frantovu a Pepovu znovu vyfotí za ni. Proto má Pepova fotka potom jiný otisk."
  ],
  "titul": "Zip na silnici"
 },
 {
  "id": "k6-zip-uvnitr",
  "vety": [
   "Co se děje uvnitř? Na hradě přibyl Frantův vagon.",
   "Krok jedna: Gitík Pepův vagon odpojí a odloží stranou.",
   "Krok dva: main popojede až za Frantu.",
   "Krok tři: Pepova změna se znovu přehraje. Vznikne nový vagon s novým otiskem.",
   "Zipuj jen auta, která ještě nikdo neviděl. Odeslaný komit už mají kolegové."
  ],
  "titul": "Co zip dělá uvnitř"
 },
 {
  "id": "k6-drtic",
  "vety": [
   "Drtič. Na větvi ladění jsou čtyři pokusy, nikdo je nechce v kronice vidět.",
   "Tady jsou: čtyři malé fotky.",
   "Merge s přepínačem squash je slisuje do krabice. Squash nic nevyfotí. Jen sloučí všechny změny z větve do krabice a komit uděláš ty, s jednou pořádnou zprávou.",
   "Git říká: slisoval jsem to, fotku udělej sám. Ze čtyř pokusů je jedna úhledná fotka.",
   "Deset fotek oprava zmáčkni do jedné rozumné."
  ],
  "titul": "Drtič"
 },
 {
  "id": "k6-soft",
  "vety": [
   "Drtič jde i bez větve. Tři vlastní fotky za sebou.",
   "Reset soft je vytrhne z alba a změny nechá v krabici. Jeden komit a hotovo.",
   "Pamatuješ na soft z kapitoly pět? Tady se hodí."
  ],
  "titul": "Drtič bez větve"
 },
 {
  "id": "k6-hvezda",
  "vety": [
   "Zlatá hvězda. Verzi, která běží na stroji, si Pepa označí štítkem.",
   "Git tag přilepí hvězdu na fotku. Tag je jako větev, jen se nikdy nehýbe. Mínus a udělá takzvaný anotovaný tag, který si pamatuje i autora, datum a popisek.",
   "Ale pozor! Obyčejný puš hvězdu nepošle. Musí se poslat zvlášť.",
   "Git řekne: všechno aktuální. Jenže hrad hvězdu nemá. Teprve puš se jménem štítku ji tam dostane.",
   "Větev ujíždí, hvězda svítí pořád na stejném místě."
  ],
  "titul": "Zlatá hvězda"
 },
 {
  "id": "k6-detektiv",
  "vety": [
   "Stroj zlobí a nikdo neví, od které verze. Přichází detektiv bisect.",
   "Řekneš mu, kde bylo dobře a kde špatně, a on položí na stůl verzi uprostřed. Na každou verzi odpovíš good, dobře, nebo bad, špatně. Bisect pokaždé zahodí polovinu podezřelých.",
   "Git píše: zbývají čtyři podezřelí, stačí asi dva výslechy.",
   "Bisect půlí. Tisíc fotek, jen deset otázek."
  ],
  "titul": "Detektiv půlí"
 },
 {
  "id": "k6-vyslech",
  "vety": [
   "Pepa zkouší na stroji a hlásí dobře, nebo špatně.",
   "A detektiv ukáže prstem: tohle je první špatná fotka. Pachatel!",
   "Nakonec nezapomeň bisect rízet, ať se vrátíš do přítomnosti.",
   "Tisíc komitů znamená jen deset výslechů. Půlení je detektivova supersíla."
  ],
  "titul": "Výslech"
 },
 {
  "id": "k6-shrnuti",
  "vety": [
   "Shrnutí. V grafu vidíš hvězdu, šuplík i ponk pokus.",
   "Git cherry s mínusem říká: tahle změna už na main je. A prázdný ls-remote: hrad hvězdu ještě nemá."
  ],
  "titul": "Shrnutí: třešeň a hvězda v grafu"
 },
 {
  "id": "k6-prepinace",
  "vety": [
   "Přepínače. Tečka znamená tuhle složku i se vším, co je uvnitř. Add tečka vzal i složku sklep.",
   "Krátký přepínač má jednu pomlčku a jedno písmeno. Dají se slepit: mínus a em je mínus a a mínus em. A samotná pomlčka u sviče znamená předchozí větev.",
   "Pamatuj: tečka je tady, pomlčka je zpátky."
  ],
  "titul": "Přepínače: tečka, pomlčka, dvě pomlčky"
 },
 {
  "id": "k6-pomlcky",
  "vety": [
   "Dvě pomlčky říkají: konec přepínačů, dál jsou jen soubory. Bez nich git vzal main jako větev, i když existuje soubor main.",
   "Vlnka jedna je o fotku zpátky, dvě tečky říkají, co má druhá strana navíc. A mínus en jedna je totéž co max count rovná se jedna.",
   "Jedna pomlčka, jedno písmeno. Dvě pomlčky, celé slovo. Dvě pomlčky samotné: konec přepínačů."
  ],
  "titul": "Dvě pomlčky, vlnka a dvě tečky"
 },
 {
  "id": "k6-mapa",
  "vety": [
   "Kouzelná mapa všech šesti kapitol. Krabice a Cvakoš: add a komit.",
   "Bouchal, Ptalka a Kopírka: puš, feč a pul.",
   "Svatba a soudce: mérdž.",
   "Ponky, portál a šuplík: svič a steš.",
   "Guma, protikouzlo a lano: ristór, rivért, rízet a reflog.",
   "A kouzla pro pokročilé: třešně, zip, drtič, hvězda a detektiv."
  ],
  "titul": "Kouzelná mapa"
 },
 {
  "id": "k6-konec",
  "vety": [
   "Zazvonil zvonec a pohádky je konec.",
   "A kdo chce vidět, co Gitík nosí v kabele, ať jde do posledního bajtu."
  ],
  "titul": "Zazvonil zvonec a pohádky je konec"
 }
];
