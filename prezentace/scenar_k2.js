window.SCENAR = [
 {
  "id": "k2-uvod",
  "titul": "O hradu na kopci",
  "vety": [
   "Kapitola druhá. O hradu na kopci.",
   "Pepa už má v albu tři fotky. Jenže album leží jen u něj. Co když mu shoří počítač? A jak se fotky dostanou k Frantovi ke stroji?"
  ]
 },
 {
  "id": "k2-mapa",
  "titul": "Hrad na kopci",
  "vety": [
   "Na kopci stojí hrad. V jeho věži je společné album pro celou dílnu. My mu říkáme server, u nás se jmenuje Gitea.",
   "Dole u stroje pracuje Franta. Taky by rád viděl Pepovy fotky.",
   "Nejdřív musí Gitík vědět, kudy na hrad. Pepa mu dá mapu a řekne, že hrad se jmenuje origin.",
   "Doopravdy je to příkaz git remote add. Origin je jen přezdívka adresy. Jako babička místo Lipová dvanáct, Zlín."
  ]
 },
 {
  "id": "k2-bouchal",
  "titul": "Pošťák Bouchal",
  "vety": [
   "Fotky na hrad nosí pošťák Bouchal. Má velkou dřevěnou paličku a jmenuje se push.",
   "Vezme fotky z Pepova alba a bum, bum, natluče je do hradu.",
   "Hotovo. Fotky jsou na hradě.",
   "Bouchal neklepe, Bouchal tluče. Ale pozor, nosí jen to, co je vyfocené v albu. Rozdělanou práci ze stolu nikdy."
  ]
 },
 {
  "id": "k2-push",
  "titul": "git push",
  "vety": [
   "Doopravdy: git push, u minus, origin, main. Git hlásí novou větev i štítek na hradě. Čteme to po slovech. Git je program, push znamená odnes. Origin je hrad, kam to nese. A main je jméno větve, kterou nese.",
   "V Pepově albu byly tři fotky. Teď jsou všechny tři i na hradě.",
   "A co leží rozdělané na stole, na hrad nedorazilo. To push neposílá.",
   "U minus znamená: zapamatuj si, že moje main patří k hradnímu main. Příště stačí napsat jen git push."
  ]
 },
 {
  "id": "k2-zrcadlo",
  "titul": "Kouzelné zrcadlo",
  "vety": [
   "Franta u stroje zatím nemá nic. Pomůže mu kouzelné zrcadlo, git clone.",
   "Zrcadlo okopíruje celé album z hradu a podá ho Frantovi.",
   "Celé album, i se všemi starými fotkami.",
   "Clone není kopie posledního souboru. Je to celá kronika od první stránky."
  ]
 },
 {
  "id": "k2-clone",
  "titul": "git clone",
  "vety": [
   "Doopravdy: git clone a adresa hradu. Hotovo. Clone udělá tři věci najednou: založí složku, stáhne do ní celé album a na stůl rozloží poslední fotku.",
   "Log ukáže, že Franta má všechny tři fotky. A vidí i origin main, tedy jak vypadal hrad, když se Gitík díval naposledy.",
   "Status říká: jsi srovnaný s hradem, na stole nic nového."
  ]
 },
 {
  "id": "k2-franta",
  "titul": "Franta opravil",
  "vety": [
   "Franta na stroji upravil čas filtru snímače. Udělal commit.",
   "A zavolal Bouchala. Bum bum, a Frantova fotka je na hradě.",
   "Než přišel Bouchal, status hlásil ahead jedna: mám jednu fotku, kterou hrad ještě nemá."
  ]
 },
 {
  "id": "k2-ptalka",
  "titul": "Víla Ptalka",
  "vety": [
   "Pepa v kanceláři o ničem neví. Ale má kamarádku, vílu Ptalku. Ta umí jediné kouzlo: fetch. A miluje telefon.",
   "Crrr. Ahoj hrade, jak se máš? Máš něco nového?",
   "Mám se fajn, odpoví hrad. Mám jednu fotku od Franty.",
   "Ptalka si fotku nechá poslat a odloží ji do přihrádky origin main.",
   "A Pepův stůl? Netknutý. Ani jeden soubor se nezměnil.",
   "Ptalka se jen slušně zeptá a novinky odloží. Nikdy ti nesahá na stůl. Proto je fetch vždycky bezpečný."
  ]
 },
 {
  "id": "k2-fetch",
  "titul": "git fetch",
  "vety": [
   "Doopravdy: git fetch. Origin main se posunul na Frantovu fotku. Pozor na rozdíl: main je Pepova jmenovka, origin main je jen poznámka, kde byl hrad naposled. Fetch posune jen tu poznámku.",
   "Status to přeloží do lidštiny: jsi o jeden commit pozadu a dá se to dorovnat hladce.",
   "Na stole je pořád stará linka. V albu se ale už ví, že na hradě je něco nového."
  ]
 },
 {
  "id": "k2-kopirka",
  "titul": "Sekretářka Kopírka",
  "vety": [
   "A teď sekretářka Kopírka. Její kouzlo se jmenuje pull a je strašně rychlá.",
   "Zavolá na hrad jako Ptalka, všechno nové okopíruje a rovnou to rozloží Pepovi na stůl.",
   "Zavolám, okopíruju a rozložím, říká Kopírka. A Pepa nemusí hnout prstem.",
   "Takže pull je fetch a k tomu vybalení na stůl."
  ]
 },
 {
  "id": "k2-pull",
  "titul": "git pull",
  "vety": [
   "Doopravdy: git pull. Linka.pro na stole je teď Frantova verze.",
   "Fast forward znamená, že Pepa mezitím nic nového neměl. Jmenovka main jen popojela k Frantově fotce. Představ si dvě jmenovky na jedné koleji. Pepova main stojí o vagon za hradní. Fast forward ji prostě posune o ten jeden vagon dopředu.",
   "Přepínač ff only říká: jen když to jde hladce, jinak radši nic. Bezpečná volba.",
   "Pull je fetch a merge v jednom kabátě."
  ]
 },
 {
  "id": "k2-brana",
  "titul": "Zavřená brána",
  "vety": [
   "Jednou ale Bouchal přišel k hradu a brána byla zavřená. Na ní seděla sova.",
   "Franta mezitím poslal opravu nouzového stopu a Pepa ji neměl. Git hlásí rejected, odmítnuto. Hrad má práci, kterou ty nemáš.",
   "Sova neříká nikdy. Říká: nejdřív si vezmi, co mám já. Takže nejdřív pull, pak push. Co se stane, když oba změnili totéž, uvidíme v další kapitole."
  ]
 },
 {
  "id": "k2-shrnuti",
  "vety": [
   "Shrnutí. Remote mínus vé ukáže, kde bydlí hrad.",
   "Po feči status a branch mínus vé vé řeknou: behind jedna, hrad je o fotku napřed. V grafu vidíš origin main výš než tvůj main.",
   "Ahead znamená, že jsi napřed ty a máš co poslat. Behind, že máš co stáhnout."
  ],
  "titul": "Shrnutí: kde je hrad a kdo je napřed"
 },
 {
  "id": "k2-konec",
  "titul": "Konec kapitoly",
  "vety": [
   "Ptalka volá, Kopírka nosí, Bouchal tluče.",
   "A jestli nevyhynuli, pushují dodnes."
  ]
 }
];
