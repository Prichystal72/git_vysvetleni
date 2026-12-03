window.SCENAR = [
 {
  "id": "uvod",
  "titul": "Úvod",
  "vety": [
   "Dnes si ukážeme git tak podrobně, aby po tom nezůstala žádná záhada.",
   "Naše soubory cestují jedinou cestou: z tvého počítače na server a ze serveru na stroj.",
   "Uvidíš, kde soubory leží, co se stane, když se vrátíš v čase, a proč na stroj nic nenosíme na flashce."
  ]
 },
 {
  "id": "flashka",
  "titul": "Svět s flashkou",
  "vety": [
   "Takhle to vypadá bez gitu. V kanceláři leží projekt linky.",
   "Někdo ho odnese na flashce ke stroji, tam ho opraví a uloží pod jiným jménem.",
   "A kolega má v noteboku ještě jinou verzi. Která je ta pravá? Nikdo neví.",
   "Soubor ti neřekne, kdo ho změnil, co přesně změnil a proč.",
   "Zkopíruješ flashku přes starší složku a cizí oprava zmizí. Bez varování.",
   "A za půl roku nikdo nedokáže, co v březnu ve stroji opravdu běželo."
  ]
 },
 {
  "id": "pozice",
  "titul": "Uložené pozice",
  "vety": [
   "Git funguje jako ukládání pozic ve hře. Než zkusíš něco nebezpečného, uložíš si stav.",
   "Každá uložená pozice má svoje číslo. Tady jsou tři verze našeho cvičného projektu.",
   "Jedné uložené pozici se říká commit. Je to fotka všech souborů projektu, s autorem, časem, zprávou a odkazem na předchozí fotku.",
   "Řetěz commitů je historie, naše linie. A složce, kam ji git ukládá, říkáme repozitář."
  ]
 },
 {
  "id": "mista",
  "titul": "Pět míst",
  "vety": [
   "Soubor může být na pěti místech. První je pracovní složka. To je tvůj stůl se soubory, které otevíráš.",
   "Druhé je index. Krabice, do které nakládáš to, co chceš vyfotit.",
   "Třetí je lokální repozitář. Album všech fotek, schované ve složce .git na tvém disku.",
   "Čtvrté je vzdálený repozitář na serveru. Společné album pro všechny.",
   "A páté je stash, odkládací šuplík. Za chvíli se hodí.",
   "Mezi místy se věci nepřesouvají samy. Každý krok musíš udělat příkazem: add, commit a push."
  ]
 },
 {
  "id": "init",
  "titul": "git init",
  "vety": [
   "Začínáme. Máme obyčejnou složku se soubory projektu. Git o ní zatím neví.",
   "Příkaz git init jen přidá skrytou složku .git. Tvoje soubory se nezmění ani o bajt.",
   "Tohle je skutečný výpis z cvičného projektu. Soubory jsou napodobeniny, ale příkazy opravdu proběhly."
  ]
 },
 {
  "id": "status",
  "titul": "git status",
  "vety": [
   "Příkaz git status je tvoje nejdůležitější otázka: kde co je? Nic nemění, můžeš ho pouštět pořád.",
   "Nesledované soubory leží ve složce, ale git je nehlídá. Když je smažeš, git ti je nevrátí.",
   "Ignorované jsou ty, které jsme gitu výslovně zakázali sledovat. Tady log z překladu.",
   "A všimni si: zatím neexistuje žádný commit. Uloženo není nic."
  ]
 },
 {
  "id": "ignore",
  "titul": ".gitignore a .gitattributes",
  "vety": [
   "Soubor .gitignore je seznam toho, co do historie nepatří. U nás jen logy a záložní kopie.",
   "Pozor, co tam napíšeš, to se nikdy neuloží a nikdy se to nevrátí.",
   "Druhý soubor je .gitattributes. Hvězdička minus text znamená: nic nepřeváděj, neupravuj konce řádků.",
   "Bez něj může git na Windows soubor při obnovení změnit. Ukážeme to naměřené."
  ]
 },
 {
  "id": "add",
  "titul": "git add",
  "vety": [
   "Před příkazem add je všechno jen ve složce. Index i repozitář jsou prázdné.",
   "git add naloží do indexu kopii souborů, tak jak vypadají právě teď. Ignorovaný log tam není.",
   "Status to potvrzuje: tyhle změny půjdou do příštího commitu. Když soubor po add ještě upravíš, musíš ho přidat znovu."
  ]
 },
 {
  "id": "commit",
  "titul": "git commit",
  "vety": [
   "git commit vezme obsah indexu a uloží ho jako novou fotku do lokálního repozitáře.",
   "Dostala číslo a621959 a obsahuje sedm souborů.",
   "Na serveru ale pořád nic není. Commit sám nikam nic neposílá."
  ]
 },
 {
  "id": "zmeny",
  "titul": "Další verze: status a diff",
  "vety": [
   "Upravili jsme rychlost dopravníku. Status ukazuje písmenem M, které soubory se změnily.",
   "Příkaz git diff ukáže rozdíl.",
   "U textového souboru .tsm vidíš starý a nový řádek. U binárního .pro git řekne jen, že se liší. Rozdíl uvidíš až porovnáním projektů v TwinCATu.",
   "Proto piš do zprávy commitu, co a proč jsi změnil. U binárních souborů ti to nikdo jiný neřekne."
  ]
 },
 {
  "id": "log",
  "titul": "git log",
  "vety": [
   "Příkaz git log listuje historií. Nejnovější je nahoře.",
   "Příkaz git show ukáže u jednoho commitu autora, čas, zprávu a seznam změněných souborů.",
   "Zpráva oprava je k ničemu. Napiš, co se změnilo a kvůli čemu."
  ]
 },
 {
  "id": "dotgit",
  "titul": "Uvnitř .git",
  "vety": [
   "Teď otevřeme skrytou složku .git. Tohle je její skutečný obsah.",
   "Nejdůležitější je složka objects. V ní je všechno, co jsi kdy uložil.",
   "Ve složce refs jsou jmenovky. A soubor HEAD říká, kde právě stojíš.",
   "Soubor index je naše krabice a složka logs je deník, kudy jsi chodil.",
   "V config je nastavení a adresa serveru. Zbytek jsou pomocné soubory.",
   "Do téhle složky ručně nesahej. Kdo ji smaže, smaže historii."
  ]
 },
 {
  "id": "blob",
  "titul": "blob: obsah souboru",
  "vety": [
   "Ve složce objects jsou soubory s podivnými jmény. Každý je jeden uložený objekt.",
   "Obsah souboru git uloží jako blob. Před data dá slovo blob a délku, z toho spočítá otisk a výsledek zabalí.",
   "Rozbalili jsme jeden objekt ručně. Uvnitř je opravdu náš soubor .tsm a otisk SHA-1 se shoduje s jeho jménem.",
   "Otisk je jako otisk prstu. Stejný obsah dá vždy stejné číslo. Jiný obsah dá jiné."
  ]
 },
 {
  "id": "fyz-text",
  "titul": "Fyzicky: textový soubor",
  "vety": [
   "Takhle vypadá uložený soubor .tsm fyzicky na disku. Zabalený a pro člověka nečitelný.",
   "Po rozbalení je vidět slovo blob, délka, nulový bajt a pak náš soubor.",
   "Za hlavičkou je celý soubor, všech sto třicet jedna bajtů. Porovnali jsme je a shodují se.",
   "Dokonce i konce řádků zůstaly přesně tak, jak byly."
  ]
 },
 {
  "id": "fyz-bin",
  "titul": "Fyzicky: binární soubor",
  "vety": [
   "Teď binární projekt .pro. Na disku je to objekt o šedesáti tisících bajtech.",
   "Po rozbalení stejná stavba: blob, délka, nulový bajt a data.",
   "A zase je to celý soubor, všech šedesát tisíc bajtů.",
   "Git ukládá texty i binárky stejně: celé."
  ]
 },
 {
  "id": "fyz-tree",
  "titul": "Fyzicky: tree a commit",
  "vety": [
   "Strom je na disku seznam: práva, jméno a hned za ním otisk obsahu v dvaceti bajtech.",
   "Commit je obyčejný text: otisk stromu, rodič, autor a zpráva.",
   "Když se podíváš na bajty, najdeš v nich otisky dalších objektů. Tak to celé drží pohromadě."
  ]
 },
 {
  "id": "fyz-verze",
  "titul": "Celé soubory, nebo rozdíly",
  "vety": [
   "Ukládá git celé soubory, nebo jen rozdíly? Celé. Tři verze projektu jsou tři objekty, každý s plnými šedesáti tisíci bajty.",
   "Každá změna, i jediný bajt, vytvoří nový úplný objekt.",
   "Knihovna se neměnila, takže všechny tři commity ukazují na jeden a týž objekt.",
   "Binární projekty proto repozitář zvětšují. Je to cena za jistotu."
  ]
 },
 {
  "id": "fyz-balik",
  "titul": "V balíku",
  "vety": [
   "Po zabalení vypadá uskladnění jinak. Nejnovější verze je celá, starší jsou zapsané jako malý rozdíl.",
   "Je to jako návod: vezmi tamten soubor a pár set bajtů vyměň.",
   "Zeptáme se na velikost a každá verze má pořád šedesát tisíc bajtů.",
   "Při obnovení git soubor poskládá a otisk zkontroluje. Jeden poškozený balík ale může zasáhnout víc verzí, proto kopie na serveru a zálohy."
  ]
 },
 {
  "id": "tree",
  "titul": "tree: seznam složky",
  "vety": [
   "Druhý druh objektu je tree, strom. Je to soupiska složky: u každého jména otisk obsahu.",
   "Podsložka knihovny má vlastní strom.",
   "Jména souborů tedy bydlí ve stromu. Když se soubor nezmění, nový commit jen znovu ukáže na stejný blob."
  ]
 },
 {
  "id": "obj-commit",
  "titul": "commit uvnitř",
  "vety": [
   "Třetí objekt je samotný commit. Má v sobě otisk stromu, otisk předchozího commitu, autora, čas a zprávu.",
   "Z jednoho čísla commitu se tak git dostane ke každému bajtu celého projektu.",
   "A přes rodiče se dostane k celé historii. To je ta linie.",
   "Protože čísla na sebe navazují, nejde potichu změnit nic v minulosti. Poznalo by se to."
  ]
 },
 {
  "id": "head",
  "titul": "Větev a HEAD",
  "vety": [
   "Soubor HEAD obsahuje jediný řádek: jsem na větvi main. A větev main obsahuje jen číslo posledního commitu.",
   "Takže HEAD ukazuje na větev a větev na commit. Při novém commitu se jmenovka posune.",
   "Do deníku se zapíše každý přesun, odkud, kam a proč.",
   "Větev tedy není kopie složky. Je to jen jmenovka. Deník je pouze na tvém počítači."
  ]
 },
 {
  "id": "index-pack",
  "titul": "index a balíky",
  "vety": [
   "Index je binární soubor se seznamem cest a otisků. Podle něj vznikne příští strom.",
   "Zpočátku je každý objekt zvlášť. Tady jich je dvaadvacet.",
   "Příkaz git gc je složí do balíku, kde podobné verze ukládá jako rozdíly. Git to dělá i sám.",
   "Místo na disku kleslo na méně než polovinu. Při obnovení ale dostaneš zpět přesně původní bajty."
  ]
 },
 {
  "id": "kde",
  "titul": "Kde jsou všechny soubory",
  "vety": [
   "Shrneme to. Ve složce, kterou vidíš, je jen jedna verze.",
   "Všechny ostatní verze jsou zabalené ve složce .git. Ale pouze to, co prošlo commitem.",
   "Na serveru je jen to, co někdo poslal příkazem push.",
   "A stroj má to, co si naposledy stáhl.",
   "Každá taková kopie nese celou historii. Server přesto pravidelně zálohujeme."
  ]
 },
 {
  "id": "rozbal-git",
  "titul": "Rozbalení přes git",
  "vety": [
   "Jak se dostat dovnitř objektu? Nejjednodušší je příkaz cat-file. Tady z něj čteme starou verzi souboru .tsm.",
   "Přepínač t řekne druh, s velikost a p vypíše obsah.",
   "Funguje to i na objekty schované v balíku.",
   "Číslo objektu pro konkrétní soubor ti ukáže příkaz ls-tree."
  ]
 },
 {
  "id": "rozbal-rucne",
  "titul": "Rozbalení ručně",
  "vety": [
   "Jde to i bez gitu. První dva znaky otisku jsou jméno složky, zbytek je jméno souboru.",
   "Jedním řádkem v Pythonu soubor rozbalíme knihovnou zlib.",
   "Vidíš i hlavičku, kterou git před obsah přidal.",
   "Obyčejný rozbalovací program tenhle formát neotevře."
  ]
 },
 {
  "id": "rozbal-binar",
  "titul": "Binárka do souboru",
  "vety": [
   "Binární soubor pošleme z objektu rovnou do nového souboru. Zkusili jsme to dvakrát, v cmd a v PowerShellu.",
   "Z cmd vyšel soubor přesně shodný. Z PowerShellu vyšel poškozený.",
   "Starší PowerShell data překóduje. Pro binárky ho při přesměrování nepoužívej."
  ]
 },
 {
  "id": "rozbal-balik",
  "titul": "Rozbalení balíku",
  "vety": [
   "Celý balík rozsypeš do prázdného repozitáře. Pracuj na kopii balíku.",
   "Použije se příkaz unpack-objects.",
   "Z balíku vzniklo třicet pět samostatných objektů, které už jde číst i ručně."
  ]
 },
 {
  "id": "push",
  "titul": "git push",
  "vety": [
   "Máme tři commity, ale jen u sebe. Server je prázdný.",
   "Po příkazu push má server stejné commity jako ty. Na stroj se ale nic samo nedostane.",
   "Připojili jsme server, označili verzi, která šla do stroje, a poslali ji.",
   "Slovo origin je jen přezdívka serveru. Štítek je pevná cedulka na jednom commitu."
  ]
 },
 {
  "id": "clone",
  "titul": "git clone na stroji",
  "vety": [
   "Na stroji se jednou udělá clone. Stáhne celou historii.",
   "Do pracovní složky rozbalí nejnovější verzi, všech osm souborů.",
   "Status říká: shoduji se se serverem a nic tu není změněné.",
   "Tohle ti žádná flashka neřekne."
  ]
 },
 {
  "id": "nastroji",
  "titul": "Úprava na stroji",
  "vety": [
   "Technik doladil filtr přímo u stroje. Status to okamžitě prozradí.",
   "Uloží commit se zprávou, co udělal.",
   "Je o jeden commit napřed před serverem. Pošle ho příkazem push.",
   "Práce je hotová teprve po odeslání. Jinak o ní ví jen ten jeden stroj."
  ]
 },
 {
  "id": "pull",
  "titul": "fetch a pull",
  "vety": [
   "V kanceláři nejdřív zjistíme novinky. Fetch je stáhne a status oznámí, že jsme o commit pozadu.",
   "Fetch pracovní složku nemění. Pull stáhne a rovnou posune i soubory.",
   "Máme opravu ze stroje, bez flashky a bez hádání.",
   "Pamatuj: než začneš, pull. Když skončíš, commit a push."
  ]
 },
 {
  "id": "proc-ne-flashka",
  "titul": "Proč ne flashka",
  "vety": [
   "Porovnejme to. Soubor z flashky neřekne, kdo, kdy a proč ho změnil.",
   "Nepoznáš, jestli je celý a nepoškozený. Git kontroluje otisk každého souboru.",
   "Flashka cizí opravu tiše přepíše. Git takové odeslání odmítne.",
   "Starší verzi z flashky vrátíš jen tehdy, když ji někdo náhodou schoval.",
   "U stroje s gitem se na stav jednoduše zeptáš.",
   "A flashka může na stroj přinést i cizí nebo škodlivé soubory.",
   "Jediný soubor donesený bokem poruší linii. Historie pak tvrdí něco jiného, než co běží."
  ]
 },
 {
  "id": "linie",
  "titul": "Rozdvojená linie",
  "vety": [
   "Co když dva lidé pracují ze stejného základu?",
   "Technik na stroji opraví nouzový stop a odešle ho.",
   "V kanceláři mezitím vznikne nová receptura, bez stažení opravy.",
   "Push je odmítnut. Server má práci, kterou ty nemáš.",
   "To je správně. Git ti nedovolí cizí práci omylem přepsat."
  ]
 },
 {
  "id": "konflikt",
  "titul": "Binární konflikt",
  "vety": [
   "Stáhneme tedy cizí práci. A přijde konflikt: binární soubory nelze sloučit.",
   "Existují dvě verze celého souboru. V každé jedna úprava chybí.",
   "Musíš vybrat jednu a druhou úpravu udělat znovu ručně. Stojí to čas a hrozí chyba.",
   "Proto u projektů TwinCAT neporušujeme linii. Vždy nejdřív pull a na jednom souboru ne dva najednou."
  ]
 },
 {
  "id": "spravne",
  "titul": "Správné vyřešení",
  "vety": [
   "Vezmeme verzi ze stroje, v PLC Control do ní doplníme recepturu a uložíme.",
   "Pak add, commit a push. Tentokrát server přijme.",
   "Graf ukazuje, jak se linie rozešla a zase spojila.",
   "Spojovací commit má dva rodiče. Nic se neztratilo a je vidět, co se stalo."
  ]
 },
 {
  "id": "force",
  "titul": "Nikdy force",
  "vety": [
   "Existuje hrubá síla. Na kopii serveru je nahoře oprava nouzového stopu.",
   "Někdo místo stažení použije push s přepínačem force.",
   "Oprava ze serveru zmizela. Ten, kdo ji dělal, o tom ani neví.",
   "Stejně nebezpečné je přepisovat odeslanou historii příkazy rebase nebo reset a poslat ji silou.",
   "Proto na serveru force pro hlavní větev zakážeme."
  ]
 },
 {
  "id": "vetev",
  "titul": "Větev",
  "vety": [
   "Na zkoušky slouží větev. Vytvoříš ji příkazem switch s přepínačem c a pracuješ stranou.",
   "Hlavní větev main se nehne, dokud zkoušku neschválíš.",
   "Když se osvědčí, přidáš ji do main příkazem merge. Tady se jmenovka jen posunula dopředu.",
   "V dílně platí: v main je jen to, co smí do stroje."
  ]
 },
 {
  "id": "switch",
  "titul": "Přepnutí na starý commit",
  "vety": [
   "Teď to nejdůležitější. Takhle vypadá složka dnes, na větvi main. Dva soubory nejsou v gitu: log a moje poznámka.",
   "Příkazem switch s přepínačem detach se vrátíme na úplně první commit.",
   "Složka se změnila. Jiné velikosti, jiné otisky a jeden soubor zmizel."
  ]
 },
 {
  "id": "switch-co",
  "titul": "Co se přepsalo a co zůstalo",
  "vety": [
   "Soubory, které se od té doby změnily, git přepsal jejich tehdejším obsahem.",
   "Knihovnu snímače tehdy projekt neměl, takže ze složky zmizela. V repozitáři ale zůstává.",
   "Co se nezměnilo, na to git nesáhl.",
   "Pozor na poslední sloupec. Nesledované a ignorované soubory ve složce zůstaly. Do tehdejší verze nepatří.",
   "Status je poctivě vypíše.",
   "Nápis detached HEAD znamená, že si prohlížíš minulost. Vrátíš se příkazem switch main."
  ]
 },
 {
  "id": "stash",
  "titul": "Rozdělaná práce a stash",
  "vety": [
   "Máš rozdělanou neuloženou úpravu? Git přepnutí raději zruší, aby ti ji nezničil.",
   "Odlož ji do šuplíku příkazem stash. Složka je zase čistá.",
   "Po návratu ji vytáhneš příkazem stash pop.",
   "Šuplík je jen u tebe. A než přepneš verzi, zavři programy TwinCAT, aby neměly soubory otevřené."
  ]
 },
 {
  "id": "dukaz",
  "titul": "Důkaz bajt po bajtu",
  "vety": [
   "Nemusíš tomu věřit, změřili jsme to. U každého commitu jsme si předem zapsali otisky všech souborů.",
   "Pak jsme ze serveru udělali čistou kopii a postupně se vrátili na všechny tři verze. Shodují se všechny soubory, binární i textové.",
   "Commit si totiž pamatuje otisk a velikost každého souboru.",
   "Pro soubory uložené v commitu je to jistota. Co v commitu není, to ti git nevrátí. O tom za chvíli."
  ]
 },
 {
  "id": "poskozeni",
  "titul": "Poškození se pozná",
  "vety": [
   "Zkusili jsme v kopii repozitáře poškodit jediný bajt. Git to okamžitě ohlásil.",
   "Jméno objektu je otisk jeho obsahu, takže se chyba neschová. Zdravou verzi pak vezmeš z jiné kopie.",
   "Celý repozitář můžeš kdykoli zkontrolovat příkazem git fsck."
  ]
 },
 {
  "id": "worktree",
  "titul": "worktree: stará verze vedle",
  "vety": [
   "Chceš starou verzi otevřít a dnešní práci nechat být? Příkaz worktree ji rozbalí do druhé složky.",
   "Je v ní přesně osm souborů označené verze a status je čistý.",
   "Tohle je nejlepší způsob, jak vzít přesně to, co tehdy šlo do stroje."
  ]
 },
 {
  "id": "tc2",
  "titul": "TwinCAT 2: soubory",
  "vety": [
   "Jistota platí jen pro to, co v commitu je. Takže co tam u TwinCAT 2 musí být? Projekt .pro a konfigurace .tsm.",
   "Velmi důležitý je soubor .ri. Vzniká při každém nahrání do PLC a bez správného souboru nejde online change.",
   "Přidej i soubor .ci s informacemi o překladu.",
   "Knihovny často leží mimo složku projektu. Zkopíruj je do repozitáře, jinak se za rok přeloží s jinou verzí.",
   "Symboly a obrázky vizualizace ulož raději také.",
   "Co k projektu patří, ti pomůže zjistit nabídka pro uložení archivu v PLC Control."
  ]
 },
 {
  "id": "hranice",
  "titul": "Kdy to 100 % není",
  "vety": [
   "Řekněme to poctivě. Git nevrátí, co jsi neuložil a neodeslal.",
   "Nevrátí ignorované ani nesledované soubory.",
   "Nehlídá knihovny mimo složku.",
   "Neuloží verzi TwinCATu ani nastavení počítače. Tu si zapiš.",
   "Přepnutí verze nezmění program ve stroji. Boot projekt a remanentní data na stroji nejsou součástí repa, dokud je tam sám nepřidáš.",
   "A neukládá datum souboru ani prázdné složky."
  ]
 },
 {
  "id": "crlf",
  "titul": "Past: konce řádků",
  "vety": [
   "Na Windows bývá zapnutý automatický převod konců řádků. Uložili jsme soubor a hned ho obnovili.",
   "Vrátil se o bajt delší. Je to jiný soubor, než jaký jsme uložili.",
   "S řádkem hvězdička minus text v souboru .gitattributes se vrátil přesně stejný.",
   "Proto tenhle soubor patří do každého repozitáře hned v prvním commitu."
  ]
 },
 {
  "id": "nahrani",
  "titul": "Postup nahrání do stroje",
  "vety": [
   "Závazný postup. Nejdřív pull, abys měl poslední verzi.",
   "Nahraj do PLC. Tím vznikne nový soubor .ri.",
   "Projekt ulož a programy zavři.",
   "Udělej add a commit se srozumitelnou zprávou.",
   "Označ verzi štítkem s datem.",
   "Odešli na server i se štítkem a zkontroluj status.",
   "Za rok jediným příkazem rozbalíš přesně ty soubory, které tehdy byly u nahrání."
  ]
 },
 {
  "id": "zachrana",
  "titul": "Záchrana: přehled",
  "vety": [
   "A teď nejhorší případ. Nejdřív si udělej kopii toho, co zbylo, a zkoušej jen na ní.",
   "Nejlepší je jiná kopie repozitáře. Ze serveru uděláš clone a máš všechno odeslané.",
   "Když zůstala složka .git, máš dokonce i neodeslané commity.",
   "I ze samotné složky objects se dají soubory vrátit.",
   "Dokonce i bez gitu, pokud jsou objekty samostatně.",
   "Samotná pracovní složka je jen jedna verze. Historie v ní není."
  ]
 },
 {
  "id": "zachrana-git",
  "titul": "Zbyla složka .git",
  "vety": [
   "Zkusili jsme to. Zůstala jen složka .git a status hlásí, že všechny soubory chybí.",
   "Příkaz restore je všechny vytvoří znovu. Osm souborů je zpět.",
   "Dostaneš to, co bylo v posledním commitu. Co nebylo uloženo, je pryč."
  ]
 },
 {
  "id": "zachrana-objects",
  "titul": "Zbyly jen objects",
  "vety": [
   "Horší stav: zůstala jen složka objects. Zkopírujeme ji do nového repozitáře a necháme git najít ztracené commity.",
   "Vypíšeme si je s datem a zprávou.",
   "Pozor, mezi nálezy může být i starý stash. Vybereme ten správný.",
   "Pověsíme na něj větev a přepneme se. Historie je zpět a všechny soubory se shodují."
  ]
 },
 {
  "id": "zachrana-bez",
  "titul": "Bez gitu",
  "vety": [
   "Na počítači není ani git. Náš malý skript projde commit, stromy a soubory a vytáhne je. Všech sedm souborů se shoduje.",
   "Číslo commitu najdeš v obyčejných textových souborech ve složce .git.",
   "Má to jednu mez. Zabalené objekty tento skript neumí, na ty je potřeba git."
  ]
 },
 {
  "id": "navraty",
  "titul": "Čtyři způsoby návratu",
  "vety": [
   "Slovo vrátit má v gitu víc významů. Přepnutí jen ukazuje minulost.",
   "Příkaz restore zahodí neuložené úpravy. Ty už nikdo nevrátí.",
   "Příkaz revert přidá nový commit, který starou změnu odčiní. Historie zůstává celá.",
   "Příkaz reset s přepínačem hard posune větev zpět a neuloženou práci smaže. Po odeslání na server ho nepoužívej."
  ]
 },
 {
  "id": "reflog",
  "titul": "reflog: záchrana",
  "vety": [
   "Zkusili jsme reset o dva commity zpět. Zdánlivě zmizely.",
   "Deník reflog si ale pamatuje, kde jsme byli.",
   "Podle něj se vrátíme a commit je zpět.",
   "Je to záchrana jen pro uloženou práci, jen u tebe a ne navždy."
  ]
 },
 {
  "id": "pravidla",
  "titul": "Pravidla dílny",
  "vety": [
   "Shrnutí pravidel. Na stroj nic nenosíme, bere si to ze serveru.",
   "Před prací pull, po práci commit a push.",
   "Úprava udělaná na stroji se ten samý den odešle.",
   "Po nahrání do PLC commit i se souborem .ri a štítek.",
   "Na jednom projektu .pro nepracují dva najednou.",
   "Nikdy force.",
   "Zpráva říká co a proč.",
   "A starou verzi bereme z gitu, ne z kopie složky."
  ]
 },
 {
  "id": "konec",
  "titul": "Konec",
  "vety": [
   "Jedna linie znamená jednu pravdu. Commit, push, pull.",
   "A když si nejsi jistý, zeptej se příkazem git status. Díky za pozornost."
  ]
 }
];
