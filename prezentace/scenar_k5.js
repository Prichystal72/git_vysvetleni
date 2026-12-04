window.SCENAR = [
 {
  "id": "k5-uvod",
  "titul": "O gumě, protikouzlu a záchranném laně",
  "vety": [
   "Kapitola pátá. O gumě, protikouzlu a záchranném laně.",
   "Pepa se spletl. Stává se to i nejlepším technikům. Jak se vrátit? Gitík zná pět kouzel a každé umí něco jiného."
  ]
 },
 {
  "id": "k5-co",
  "titul": "Pět kouzel",
  "vety": [
   "Restore je guma na stůl. Smaže neuloženou úpravu a ta je pak pryč navždy.",
   "Restore staged jen vyndá soubor z krabice. Nic se neztratí.",
   "Revert je protikouzlo. Je bezpečné i po odeslání na hrad.",
   "Reset vytrhává fotky z alba. Jak moc to bolí, záleží na síle.",
   "A reflog je záchranné lano pro vytržené fotky.",
   "Ristór stůl, revert nová fotka, reset posun lístečku."
  ]
 },
 {
  "id": "k5-guma",
  "titul": "Guma",
  "vety": [
   "Guma. Pepa omylem přepsal rychlost na devět set devadesát devět.",
   "Status ukazuje M, změněno na stole. Restore to vygumuje a status je prázdný. Stůl je zase jako v albu. M je zkratka modified, změněno.",
   "Pozor, guma maže navždy. Co nebylo vyfocené, Gitík nikdy neviděl, a proto to nevrátí."
  ]
 },
 {
  "id": "k5-staged",
  "titul": "Vyndat z krabice",
  "vety": [
   "Add tečka a do krabice spadla i kopie projektu a poznámky. Status ukazuje A, přidané.",
   "Restore staged je vyndá. Status teď ukazuje dva otazníky, nesledované.",
   "Přeloženo: z krabice venku, ale na stole leží dál. Tohle kouzlo je bezpečné."
  ]
 },
 {
  "id": "k5-revert",
  "titul": "Protikouzlo",
  "vety": [
   "Protikouzlo. Zkouška rychlosti tři sta byla chyba a už je na hradě.",
   "Revert vytvoří novou fotku, která tu změnu přesně obrátí.",
   "Přeloženo: nová fotka ruší rychlost tři sta. A původní fotka v albu zůstala.",
   "Revert nemaže kouzlo, přidá protikouzlo. Kronika zůstane celá, proto ho smíš použít i po push."
  ]
 },
 {
  "id": "k5-reset",
  "titul": "Reset",
  "vety": [
   "Reset vytrhává fotky z alba. Soft je vytrhne jen z alba a změny nechá v krabici.",
   "Mixed je vytrhne z alba i z krabice. Změny zůstanou na stole. To je výchozí síla.",
   "A hard je vytrhne odevšad. Z alba, z krabice i ze stolu.",
   "Soft šeptem, mixed normálně, hard s kladivem."
  ]
 },
 {
  "id": "k5-soft",
  "titul": "reset soft",
  "vety": [
   "Rozebereme to do šroubku. V albu jsou Pokus jedna a Pokus dva.",
   "Reset soft o jednu fotku zpět. Status ukazuje M vlevo. Reset posune jmenovku main o fotku zpátky. Head vlnovka jedna znamená: fotka o jednu starší než ta, kde stojím. Soft je nejměkčí, nesahá na krabici ani na stůl.",
   "Přeloženo: M vlevo znamená, že změna je v krabici a čeká na nové vyfocení. Poslední fotka je teď Pokus jedna.",
   "Fotka Pokus dva z alba zmizela, ale její změna leží v krabici i na stole. Nic se neztratilo.",
   "Soft vrátí fotku, ale věci nechá v krabici."
  ]
 },
 {
  "id": "k5-mixed",
  "titul": "reset mixed",
  "vety": [
   "Reset mixed o jednu fotku zpět. Git píše unstaged changes after reset. Mixed je výchozí, když nenapíšeš nic. Posune jmenovku a vysype krabici, stůl nechá být.",
   "Přeloženo: změny jsou mimo krabici. M vpravo znamená, že změna je jen na stole.",
   "Album bez Pokusu dva, krabice prázdná, ale na stole změna pořád je.",
   "Mixed vyprázdní i krabici, na stole ale nic nezmizí."
  ]
 },
 {
  "id": "k5-hard",
  "titul": "reset hard",
  "vety": [
   "Reset hard. S kladivem. Hard posune jmenovku, vysype krabici a přepíše i stůl. Tři místa najednou, proto kladivo.",
   "Přeloženo: stojíš u Pokusu jedna a stůl i krabice jsou přepsané podle něj. Status je prázdný.",
   "Po změně z Pokusu dva ani památka. A cokoli neuloženého na stole by zmizelo navždy.",
   "A po push nikdy reset na sdílené fotky. Kolegové by měli v albu fotky, které ty už nemáš."
  ]
 },
 {
  "id": "k5-lano",
  "titul": "reflog",
  "vety": [
   "Ale co když Pepa resetem vytrhl fotky, které chtěl? Reset hard o dvě fotky zpět a protikouzlo je pryč.",
   "Gitík má tajný deník kroků. Reflog. Reflog je deník, kam git zapisuje každý pohyb hedu: commit, reset, switch. Hed zavináč složená závorka dva znamená: kde jsem stál před dvěma pohyby. Deník se drží zhruba devadesát dní.",
   "Přeloženo: před chvílí jsem skočil o dvě fotky zpět. A předtím jsem stál u protikouzla, to je HEAD zavináč jedna.",
   "Reset hard na HEAD zavináč jedna a fotky jsou zpátky.",
   "Reflog vrátí jen to, co bylo vyfocené, jen u tebe a jen nějakou dobu. Gumu nevrátí nikdo."
  ]
 },
 {
  "id": "k5-shrnuti",
  "vety": [
   "Shrnutí. Log ukáže omyl i protikouzlo, kronika zůstala celá.",
   "Reflog ukáže kroky Gitíka a prázdný diff dokazuje, že omyl a protikouzlo se vyrušily."
  ],
  "titul": "Shrnutí: co se vrátilo"
 },
 {
  "id": "k5-konec",
  "titul": "Konec kapitoly",
  "vety": [
   "Co je vyfocené, to se nikdy neztratí.",
   "A když nevíš, co kouzlo udělá, použij revert. Ten nikdy nic nesmaže."
  ]
 }
];
