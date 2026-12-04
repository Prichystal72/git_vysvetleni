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
   "Na kopci stojí hrad. V jeho věži je společné album pro celou dílnu. My mu říkáme server, u nás je to GitHub.",
   "Dole u stroje pracuje Franta. Taky by rád viděl Pepovy fotky.",
   "Nejdřív musí Gitík vědět, kudy na hrad. Pepa mu dá mapu a řekne, že hrad se jmenuje origin.",
   "Doopravdy je to příkaz git remote add. Origin je jen přezdívka adresy. Jako babička místo Lipová dvanáct, Zlín."
  ]
 },
 {
  "id": "r2-github1",
  "titul": "Hrad na GitHubu (1/2)",
  "vety": [
   "Totéž na GitHubu. Založ si účet a prázdné repo, vytvoř klíč a vypiš jeho veřejnou část."
  ]
 },
 {
  "id": "r2-github2",
  "titul": "Hrad na GitHubu (2/2)",
  "vety": [
   "Klíč vlož na GitHub, ověř spojení, přidej adresu a odešli. Remote jsme tentokrát nazvali github."
  ]
 },
 {
  "id": "r2-remote",
  "titul": "Rentgen: zapsat adresu hradu",
  "vety": [
   "Teď se podíváme Gitíkovi pod ruce. Nejdřív zapíšeme adresu hradu.",
   "V tabulce se nezměnilo vůbec nic, protože adresa se zapsala jen do souboru config.",
   "Žádná fotka nikam necestovala. Zatím máme jen přezdívku a adresu."
  ]
 },
 {
  "id": "r2-ty1",
  "titul": "⌨️ Teď ty: Založ si repo na GitHubu",
  "vety": [
   "Teď ty. Založ si repo na GitHubu. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty1-uk",
  "titul": "Takhle to vypadá: Založ si repo na GitHubu",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r2-push",
  "titul": "Rentgen: git push",
  "vety": [
   "Pošťák Bouchal technicky. Push mínus u pošle větev main a zapamatuje si, kam patří.",
   "Na hradě vznikla větev main. U nás vznikla přihrádka origin lomeno main. Ta říká, kde byl hrad naposledy.",
   "Stůl, krabice ani moje větve se nezměnily. Push jen odesílá."
  ]
 },
 {
  "id": "r2-ty2",
  "titul": "⌨️ Teď ty: Pošli svou práci na hrad",
  "vety": [
   "Teď ty. Pošli svou práci na hrad. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty2-uk",
  "titul": "Takhle to vypadá: Pošli svou práci na hrad",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r2-ty3",
  "titul": "⌨️ Teď ty: Naklonuj kolegu Frantu",
  "vety": [
   "Teď ty. Naklonuj kolegu Frantu. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty3-uk",
  "titul": "Takhle to vypadá: Naklonuj kolegu Frantu",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r2-ty4",
  "titul": "⌨️ Teď ty: Franta něco opraví",
  "vety": [
   "Teď ty. Franta něco opraví. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty4-uk",
  "titul": "Takhle to vypadá: Franta něco opraví",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r2-fetch",
  "titul": "Rentgen: git fetch",
  "vety": [
   "Víla Ptalka technicky. Mezitím Franta poslal na hrad novou fotku. My voláme fetch.",
   "Změnily se jen tři věci: přibyly objekty, posunula se přihrádka origin main a zapsala se poznámka FETCH HEAD.",
   "A tohle je to nejdůležitější: stůl, krabice i moje větev main zůstaly na místě."
  ]
 },
 {
  "id": "r2-fetch-obsah",
  "titul": "Rentgen: git fetch: odkud se to vzalo",
  "vety": [
   "Podle čeho se pozná, co leží na stole? HEAD ukazuje na větev, větev na fotku, fotka na seznam a seznam na obsah.",
   "Soubor linka je před i po stejný. Fetch na něj nesáhl.",
   "V grafu je vidět, že origin main je o jednu fotku výš než náš main."
  ]
 },
 {
  "id": "r2-ty5",
  "titul": "⌨️ Teď ty: Zeptej se na novinky",
  "vety": [
   "Teď ty. Zeptej se na novinky. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty5-uk",
  "titul": "Takhle to vypadá: Zeptej se na novinky",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r2-pull",
  "titul": "Rentgen: git pull",
  "vety": [
   "Sekretářka Kopírka technicky. Pull je fetch a hned po něm merge.",
   "Posunula se moje větev main a s ní se přepsal soubor na stole i záznam v krabici. Přibyla poznámka ORIG HEAD, tam jsem stál předtím.",
   "Na hradě se nic nezměnilo. Pull jen stahuje."
  ]
 },
 {
  "id": "r2-pull-obsah",
  "titul": "Rentgen: git pull: odkud se to vzalo",
  "vety": [
   "Odkud se vzal nový text? Větev main teď ukazuje na Frantovu fotku. Git z ní přečetl seznam a z něj obsah.",
   "Obsah ležel zabalený v dot git. Git ho rozbalil a přepsal jím soubor na stole.",
   "Graf je rovný. Jmenovka main jen popojela nahoru."
  ]
 },
 {
  "id": "r2-ty6",
  "titul": "⌨️ Teď ty: Stáhni novinky i na stůl",
  "vety": [
   "Teď ty. Stáhni novinky i na stůl. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty6-uk",
  "titul": "Takhle to vypadá: Stáhni novinky i na stůl",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r2-fetch-vetev",
  "titul": "Rentgen: na hradě je nová větev",
  "vety": [
   "Franta poslal novou větev. Po fetch se na ni přepneme.",
   "Git sám založil naši větev pokus podle přihrádky a přepsal stůl. Objevil se nový soubor.",
   "Nastavil i upstream, takže pull a push už budou vědět, kam patří."
  ]
 },
 {
  "id": "r2-ty7",
  "titul": "⌨️ Teď ty: Nová branch od kolegy",
  "vety": [
   "Teď ty. Nová branch od kolegy. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty7-2",
  "titul": "⌨️ Teď ty: Nová branch od kolegy",
  "vety": [
   "Pokračuj dalšími příkazy.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty7-uk",
  "titul": "Takhle to vypadá: Nová branch od kolegy",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r2-ty7-uk2",
  "titul": "Takhle to vypadá: Nová branch od kolegy",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r2-prune",
  "titul": "Rentgen: větev na hradě zmizela",
  "vety": [
   "Franta větev na hradě smazal. Obyčejný fetch by přihrádku nechal, proto přidáme prune.",
   "Zmizela jen přihrádka origin pokus. Moje větev pokus zůstala.",
   "Ve výpisu u ní stojí slovo gone, protože její protějšek na hradě už není."
  ]
 },
 {
  "id": "r2-ty8",
  "titul": "⌨️ Teď ty: Kolega branch smaže",
  "vety": [
   "Teď ty. Kolega branch smaže. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty8-uk",
  "titul": "Takhle to vypadá: Kolega branch smaže",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r2-ty8-uk2",
  "titul": "Takhle to vypadá: Kolega branch smaže",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r2-ty9",
  "titul": "⌨️ Teď ty: Totéž postaru: checkout",
  "vety": [
   "Teď ty. Totéž postaru: checkout. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r2-ty9-uk",
  "titul": "Takhle to vypadá: Totéž postaru: checkout",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r2-potize",
  "titul": "Když to nejde",
  "vety": [
   "Nejčastější hlášky: špatný klíč, neprázdné repo a už existující adresa.",
   "Dál překlep v adrese, chybějící commit a rozdíl mezi ssh a https."
  ]
 },
 {
  "id": "r2-karta1",
  "titul": "Karta: fetch a pull",
  "vety": [
   "Karta pro fetch. Bere data z hradu, ale na stůl nesahá.",
   "A pull s jeho variantami. Když si nejsi jistý, začni fetchem."
  ]
 },
 {
  "id": "r2-karta2",
  "titul": "Karta: push, remote, clone",
  "vety": [
   "Karta pro push. Odesílá fotky a posouvá větve na serveru.",
   "Ostatní varianty. U force vždy jen s lease, ten nepřepíše cizí práci, o které nevíš."
  ]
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
