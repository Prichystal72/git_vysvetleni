window.SCENAR = [
 {
  "id": "k8-uvod",
  "vety": [
   "Kapitola osmá. O vyhazovači, celníkovi a šatně.",
   "Dnes uklízíme dílnu: kdo smí do alba, kdo ne, a kam s obrovskými kufry."
  ]
 },
 {
  "id": "k8-ignor",
  "vety": [
   "U dveří stojí vyhazovač a má seznam nezvaných hostů. Je to soubor tečka git ignór.",
   "Status s přepínačem ignored ukáže, koho vyhodil. Mají dva vykřičníky.",
   "Hvězdička tečka log jsou všechny logy. Lomítko na konci znamená složku, lomítko na začátku jen složku v kořeni. A vykřičník je výjimka.",
   "Zapamatuj: lomítko vpředu je jen tady, lomítko vzadu jen složka, vykřičník výjimka."
  ]
 },
 {
  "id": "k8-proc",
  "vety": [
   "A proč někoho vyhodil? Zeptej se ho: git check ignór mínus vé.",
   "Odpoví i s číslem řádku pravidla. Dvě dvojtečky znamenají, že žádné pravidlo neplatí. A výjimku taky ukáže.",
   "Nevíš, proč git soubor nevidí? Zeptej se vyhazovače."
  ]
 },
 {
  "id": "k8-vykopnout",
  "vety": [
   "Co když nezvaný host už je uvnitř? Seznam ho nevyhodí, ten hlídá jen dveře.",
   "Git rm s přepínačem cached ho vykopne z alba, ale na stole nechá.",
   "Pozor, ve starých fotkách je pořád.",
   "D znamená smazaný z krabice, dva otazníky, že na stole leží jako cizí soubor."
  ]
 },
 {
  "id": "k8-smazat",
  "vety": [
   "Git rm bez cached smaže soubor ze stolu i z krabice.",
   "Ale stará fotka ho pořád ukáže.",
   "Heslo, které jednou vyfotíš, je v albu navždy. Vyměň heslo, ne fotku."
  ]
 },
 {
  "id": "k8-celnik",
  "vety": [
   "U alba stojí celník. Je to hook, skript, který se spustí před každou fotkou.",
   "Zapneš ho přepínačem core hooks path a celník najde zapomenuté značky konfliktu.",
   "Fotka je zamítnutá a nic se neuložilo. Pokažený soubor nepronikne."
  ]
 },
 {
  "id": "k8-zprava",
  "vety": [
   "Celník čte i zprávu. Oprava? Zamítnuto.",
   "Napiš co a proč. Takovou zprávu za rok pochopíš.",
   "Zpráva oprava je jako lísteček věci na krabici ve sklepě."
  ]
 },
 {
  "id": "k8-klon",
  "vety": [
   "Pozor, celník necestuje s klónem. U kolegy po klónu nehlídá, dokud si ho nezapne. A přepínač no verify ho obejde.",
   "Prázdné hooks path znamená, že nikdo nehlídá. Zapnout se musí jednou na každém počítači.",
   "Hook je rada, ne zámek. Pravý zámek je na serveru."
  ]
 },
 {
  "id": "k8-satna",
  "vety": [
   "Obrovské kufry nepatří do alba, ale do šatny. To je git LFS.",
   "Git LFS track hvězdička tečka pro pošle všechny projekty do šatny.",
   "Pravidlo se zapíše do tečka git atribjůts a s repem putuje ke kolegům."
  ]
 },
 {
  "id": "k8-listek",
  "vety": [
   "V albu je pak jen lísteček se sto třiceti bajty: číslo kufru a jeho váha. Kufr sám leží v šatně.",
   "Šedesát tisíc bajtů v šatně, sto třicet v albu.",
   "Album zůstane lehké, i když projekt váží gigabajty."
  ]
 },
 {
  "id": "k8-bez-lfs",
  "vety": [
   "Teď pozor! Stroj s git LFS dostane pravý projekt. Stroj bez git LFS dostane jen lísteček.",
   "Soubor tečka pro má najednou sto třicet bajtů.",
   "Než nahraješ do stroje, mrkni na velikost. Sto třicet bajtů není projekt."
  ]
 },
 {
  "id": "k8-zamek",
  "vety": [
   "Šatna umí i zámek: kdo si kufr zamkne, ten ho jediný mění. Binárky totiž spojit nejde.",
   "Cvičný server zamykat neumí. Na naší gitýa je to zatím neověřené."
  ]
 },
 {
  "id": "k8-shrnuti",
  "vety": [
   "Shrnutí. Vyhazovač je git ignór, ověříš ho statusem s ignored a check ignór.",
   "Vykopnout jde rm cached, ověříš to ls files a logem souboru.",
   "Celník je hook, ověříš core hooks path.",
   "A šatna je LFS. Ověř LFS ls files a velikost souboru."
  ]
 },
 {
  "id": "k8-konec",
  "vety": [
   "V dílně je konečně pořádek.",
   "V poslední kapitole přijdou finty do práce."
  ]
 }
];
