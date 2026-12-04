window.SCENAR = [
 {
  "id": "k3-uvod",
  "titul": "O svatbě a dvou kuchařích",
  "vety": [
   "Kapitola třetí. O svatbě a dvou kuchařích.",
   "Dnes se budou spojovat linie. Někdy hladce, někdy s hádkou o dort."
  ]
 },
 {
  "id": "k3-ff",
  "titul": "Fast-forward",
  "vety": [
   "Pepa zkoušel na vedlejší koleji vyšší rychlost. Udělal jeden vagon navíc a jmenuje se zkouška.",
   "Teď ho chce do main. Merge se rozhlédne: main mezitím nikam neodjel. Tak jmenovka main jen popojede dopředu.",
   "Git tomu říká fast forward, rychle vpřed. Žádný nový commit nevznikl.",
   "Kdo nikam neodešel, nemusí se s nikým brát."
  ]
 },
 {
  "id": "k3-rozjeti1",
  "titul": "Rozjetá linie 1",
  "vety": [
   "Teď to rozebereme do šroubku. Na začátku jsou Pepa i hrad srovnaní. Status říká jen main tečky origin main, nic navíc.",
   "Franta u stroje vyfotí zdvih sto čtyřicet a Bouchal fotku potichu odnese na hrad.",
   "Pepa mezitím v kanceláři vyfotí deník. Status hlásí ahead jedna: mám jednu fotku, kterou hrad nemá. O Frantově fotce Pepa zatím neví nic."
  ]
 },
 {
  "id": "k3-rozjeti2",
  "titul": "Rozjetá linie 2",
  "vety": [
   "Ptalka zavolá na hrad. Fetch hlásí, že hradní main se posunul na Frantovu fotku.",
   "A status teď říká ahead jedna, behind jedna. Jednu fotku mám navíc já, jednu má navíc hrad.",
   "V Pepově albu je jeho deník i Frantova fotka v přihrádce origin main. Na hradě je jen Frantova. Pepův deník tam ještě nedorazil."
  ]
 },
 {
  "id": "k3-rozjeti3",
  "titul": "Rozjetá linie 3",
  "vety": [
   "Dlouhý status to řekne celou větou. Anglicky.",
   "Přeložíme: tvoje větev a hradní se rozešly. Ty máš jednu fotku navíc, hrad taky jednu. Chceš je spojit? Použij pull. A na stole je čisto."
  ]
 },
 {
  "id": "k3-rozjeti4",
  "titul": "Rozjetá linie 4",
  "vety": [
   "Graf všech větví ukáže vidličku. Pepův deník vlevo, Frantův zdvih vpravo, a pod nimi společný předek.",
   "Která fotka je navíc u mě? Log od origin main po main. Čti dvě tečky jako od hradu po mě. Je to deník.",
   "A co má navíc hrad? Obráceně, od mě po hrad. Frantův zdvih.",
   "Tyhle dvě tečky si zapamatuj. Kdykoli nevíš, co je kde navíc, zeptáš se přesně takhle."
  ]
 },
 {
  "id": "k3-rozjeti5",
  "titul": "Rozjetá linie 5",
  "vety": [
   "Teď svatba. Merge origin main spojí obě fotky do jedné svatební.",
   "Graf ukazuje vidličku, která se zase spojila.",
   "A pozor na zvláštnost: status teď hlásí ahead dva. Proč dva? Hrad nemá můj deník a nemá ani novou svatební fotku. Ahead dva počítá všechny fotky, které hrad ještě neviděl. Deník je jedna, svatební fotka druhá.",
   "Bouchal odnese obě na hrad a jsme zase srovnaní. Konec rozebírání."
  ]
 },
 {
  "id": "k3-svatba",
  "titul": "Opravdová svatba",
  "vety": [
   "Jindy ale obě koleje jely dál, každá svým směrem. Pak je potřeba opravdová svatba.",
   "Merge vytvoří spojovací commit. V grafu je vidět, jak se dvě linie potkaly v jednom bodě.",
   "Spojovací commit má dva rodiče. Jako na svatbě: obě rodiny zůstanou v rodokmenu."
  ]
 },
 {
  "id": "k3-moznosti",
  "titul": "Možnosti merge",
  "vety": [
   "Merge má několik svatebních možností. Bez přepínače popojede, nebo udělá svatbu, jak to vyjde.",
   "No ff znamená svatbu vždycky, i když by stačilo popojet. Aby bylo v kronice vidět, že tu byla samostatná práce.",
   "Ff only je opak: jen popojet, svatby nechci. Když to nejde, neudělá nic.",
   "Squash všechno slisuje do jednoho commitu, to je drtič z šesté kapitoly. A abort je útěk od oltáře."
  ]
 },
 {
  "id": "k3-ffonly",
  "titul": "ff-only",
  "vety": [
   "Zkusíme ff only na větvi, která se mezitím rozešla s main.",
   "Přeloženo: rozjeté větve nejde jen popojet. Buď svatba, nebo přeskládat. Popojet nejde, končím a nic neměním. Slovo fatal tu neznamená katastrofu.",
   "Obyčejný merge pak svatbu udělá a graf ukáže rozvětvení i spojení."
  ]
 },
 {
  "id": "k3-text",
  "titul": "Různé řádky",
  "vety": [
   "A teď kuchaři. Franta změnil zdvih, Pepa dopravník. Každý jiný řádek téhož souboru. Merge hlásí: spojeno.",
   "Ve výsledku je obojí. Dopravník dvě stě padesát i zdvih sto dvacet.",
   "Jeden solí polévku, druhý sladí kafe. Žádná hádka."
  ]
 },
 {
  "id": "k3-kucharci",
  "titul": "Konflikt",
  "vety": [
   "Pak ale oba sáhli na stejný řádek. Pepa chce dopravník dvě stě čtyřicet, Franta dvě stě šedesát.",
   "Git hlásí conflict. Přeloženo: zkouším spojit linka.tsm, hádka o obsah, sám to nezvládnu, oprav to a pak commitni.",
   "Gitík nehádá, kdo má pravdu. A díky tomu mu můžeš věřit."
  ]
 },
 {
  "id": "k3-znacky",
  "titul": "Značky konfliktu",
  "vety": [
   "Podíváme se do souboru. Gitík tam položil oba kousky dortu vedle sebe.",
   "Nahoře za sedmi šipkami a slovem HEAD je Pepův kousek. Rovnítka jsou nůž mezi kousky. Sedm menšítek znamená začátek sporu. HEAD je tvoje aktuální verze, tedy Pepova.",
   "A dole za šipkami doprava je Frantův kousek s otiskem jeho commitu. Sedm většítek znamená konec sporu. Mezi rovnítky a většítky je cizí verze. Značky musíš smazat ručně, jinak by v souboru zůstaly.",
   "Gitík neupekl nový dort. Jen oba kousky položil vedle sebe a čeká na tebe."
  ]
 },
 {
  "id": "k3-tri",
  "titul": "Tři talíře",
  "vety": [
   "Kde co teď je? Na stole leží soubor se značkami.",
   "V krabici jsou tři talíře. Jednička je původní dort, dvojka Pepův, trojka Frantův. Ls files s u je ukáže i s otisky.",
   "V albu jsou oba commity. Svatba zatím nebyla.",
   "Pozor: při rebase se ours a theirs prohodí."
  ]
 },
 {
  "id": "k3-soudce",
  "titul": "Soudce Pepa",
  "vety": [
   "Rozhodnout musí soudce. Tady Pepa v paruce.",
   "Smaže značky, nechá dvě stě šedesát, a příkazem add řekne: rozsouzeno. Tři talíře v krabici se slijí v jeden.",
   "Commit dokončí svatbu. Graf ukazuje rozdělení i spojení.",
   "Při konfliktu add neznamená přidat. Znamená rozsouzeno."
  ]
 },
 {
  "id": "k3-binar",
  "titul": "Binární konflikt",
  "vety": [
   "A teď to horší. Oba změnili binární projekt linka.pro. Git hlásí: binární soubory spojit neumím. Binární soubor není text na řádky, ale hromada bajtů. Git v něm nenajde řádek, který by mohl porovnat.",
   "Žádné cedulky. Na stole leží celý Pepův dort. Frantův je schovaný v krabici pod trojkou.",
   "Slepit dva projekty PLC je jako slepit dva dorty izolepou. Nejí se to."
  ]
 },
 {
  "id": "k3-abort",
  "titul": "merge --abort",
  "vety": [
   "Nechce se ti to teď řešit? Merge abort, útěk od oltáře.",
   "Vše je jako před svatbou. Jen soubory, které sis mezitím vytáhl, zůstaly ležet. O těch Gitík neví.",
   "Když svatba nevyjde, abort ji zruší, jako by nikdy nebyla."
  ]
 },
 {
  "id": "k3-theirs",
  "titul": "ours a theirs",
  "vety": [
   "Řešení u binárky: vyber jeden celý dort. Checkout theirs vezme Frantův. Otisk to potvrdí.",
   "Ours je náš, ten co byl na stole. Theirs je jejich, z hradu.",
   "Pepovu ozdobu pak musíš na Frantův dort dát ručně v PLC Control. Binární konflikt se platí časem."
  ]
 },
 {
  "id": "k3-shrnuti",
  "vety": [
   "Shrnutí. Před svatbou graf ukazuje dvě čáry: main a kuchař.",
   "Po svatbě se čáry spojí v jednom komitu se dvěma rodiči. Branch merged řekne, které větve už jsou spojené.",
   "Přepínač decorate je důležitý: bez něj log jména větví nevypíše."
  ],
  "titul": "Shrnutí: graf před a po svatbě"
 },
 {
  "id": "k3-konec",
  "titul": "Konec kapitoly",
  "vety": [
   "A žili spolu šťastně a bez konfliktů.",
   "Protože věděli, že nejlevnější konflikt je ten, který nevznikne. Nejdřív pull, pak práce."
  ]
 }
];
