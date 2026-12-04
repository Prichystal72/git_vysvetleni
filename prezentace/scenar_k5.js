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
  "id": "r5-restore",
  "titul": "Rentgen: git restore",
  "vety": [
   "Guma technicky. Restore přepíše soubor na stole tím, co je v krabici.",
   "Změnil se jen soubor na stole.",
   "Co nebylo v krabici ani v commitu, je pryč natrvalo."
  ]
 },
 {
  "id": "r5-restore-source",
  "titul": "Rentgen: soubor ze starší fotky",
  "vety": [
   "S přepínačem source vezmeme soubor z předchozího commitu.",
   "Opět se změnil jen stůl. Krabice ani větev se nehnuly.",
   "Status teď ukáže, že soubor je upravený."
  ]
 },
 {
  "id": "r5-ty1",
  "titul": "⌨️ Teď ty: Guma",
  "vety": [
   "Teď ty. Guma. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r5-ty1-uk",
  "titul": "Takhle to vypadá: Guma",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r5-ty2",
  "titul": "⌨️ Teď ty: Vyndej ze stage",
  "vety": [
   "Teď ty. Vyndej ze stage. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r5-ty2-uk",
  "titul": "Takhle to vypadá: Vyndej ze stage",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r5-revert",
  "titul": "Rentgen: git revert",
  "vety": [
   "Protikouzlo. Revert udělá nový commit s opačnou změnou.",
   "Větev se posunula dopředu, soubor na stole se vrátil.",
   "Historie zůstala celá, proto je to bezpečné i po odeslání."
  ]
 },
 {
  "id": "r5-revert-obsah",
  "titul": "Rentgen: git revert: odkud se to vzalo",
  "vety": [
   "Main ukazuje na nový commit.",
   "Obsah je zase jako před chybou.",
   "V grafu je chyba i její oprava."
  ]
 },
 {
  "id": "r5-ty3",
  "titul": "⌨️ Teď ty: Protikouzlo",
  "vety": [
   "Teď ty. Protikouzlo. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r5-ty3-uk",
  "titul": "Takhle to vypadá: Protikouzlo",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r5-reset",
  "titul": "Rentgen: git reset --hard",
  "vety": [
   "Teď tvrdý reset o dva commity zpátky.",
   "Větev skočila dozadu, krabice i stůl se přepsaly. ORIG HEAD si pamatuje, kde jsme byli.",
   "Objekty se nesmazaly. Commity jen nemají jmenovku."
  ]
 },
 {
  "id": "r5-ty4",
  "titul": "⌨️ Teď ty: Tři síly resetu",
  "vety": [
   "Teď ty. Tři síly resetu. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r5-ty4-uk",
  "titul": "Takhle to vypadá: Tři síly resetu",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r5-ty4-uk2",
  "titul": "Takhle to vypadá: Tři síly resetu",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r5-zachrana",
  "titul": "Rentgen: záchrana přes ORIG_HEAD",
  "vety": [
   "Záchrana hned po chybě: reset na ORIG HEAD. Varianta keep navíc nepřepíše rozdělanou práci.",
   "Větev i stůl jsou zpátky.",
   "Když už ORIG HEAD ukazuje jinam, pomůže reflog."
  ]
 },
 {
  "id": "r5-ty5",
  "titul": "⌨️ Teď ty: Smaž a zachraň",
  "vety": [
   "Teď ty. Smaž a zachraň. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r5-ty5-uk",
  "titul": "Takhle to vypadá: Smaž a zachraň",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r5-ty5-uk2",
  "titul": "Takhle to vypadá: Smaž a zachraň",
  "vety": [
   "Pokračování výpisu.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r5-clean",
  "titul": "Rentgen: git clean",
  "vety": [
   "Clean maže nesledované soubory. Nejdřív vždy nanečisto s mínus n, teprve pak mínus f.",
   "Ze stolu zmizely oba nesledované soubory.",
   "Tohle git neumí vrátit, protože ty soubory nikdy neviděl."
  ]
 },
 {
  "id": "r5-ty6",
  "titul": "⌨️ Teď ty: Vymeť smetí",
  "vety": [
   "Teď ty. Vymeť smetí. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r5-ty6-uk",
  "titul": "Takhle to vypadá: Vymeť smetí",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
  ]
 },
 {
  "id": "r5-ty7",
  "titul": "⌨️ Teď ty: Totéž postaru: checkout",
  "vety": [
   "Teď ty. Totéž postaru: checkout. Piš příkazy po jednom a porovnávej, co ti git odpoví.",
   "Zkontroluj, co se změnilo. Až to budeš mít, pokračuj mezerníkem."
  ]
 },
 {
  "id": "r5-ty7-uk",
  "titul": "Takhle to vypadá: Totéž postaru: checkout",
  "vety": [
   "Takhle to vypadá v Git Bash. Porovnej si to se svým oknem. Čísla commitů a datum budeš mít jiné.",
   "Vpravo je, co po tomhle kroku leží ve složce."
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
  "id": "r5-karta",
  "titul": "Karta: pět návratů",
  "vety": [
   "Karta všech návratů. Rozhoduje, co chceš vrátit.",
   "A varianty. Hard a clean mažou, před nimi se podívej na status."
  ]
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
