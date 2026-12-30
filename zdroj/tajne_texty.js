/* co se dá přečíst na tajných věcech: svět po světě, deset řádků podle levelu. český název | český text | anglický název | anglický text */
const TJT=`Marmeláda, co drží|Maliny, cukr a trpělivost. Vař, dokud se v ní neudrží lžička ani most ze sušenek.|Jam That Holds|Raspberries, sugar and patience. Cook until it can hold a spoon, or a biscuit bridge.
Karamel na jeden nádech|Rozpusť cukr a nemíchej. Kdo zamíchá, začíná znovu. Kdo odejde, větrá do rána.|One-Breath Caramel|Melt the sugar and do not stir. Stir it and you start over. Leave it and you air the room till morning.
Mravenčí poleva|Bílek, cukr a kapka citronu. Kostku navrch nedávej, mravenec si přinese vlastní.|Ant Icing|Egg white, sugar and a drop of lemon. Skip the cube on top, the ant brings its own.
Želatina na skákání|Dvojnásobek plátků, polovina vody. Když ji pustíš na zem, vrátí se ti do ruky.|Bouncing Jelly|Twice the sheets, half the water. Drop it and it comes back to your hand.
Pralinka pro štěstí|Hořká skořápka, tekutý střed. Kousni jednou. Kdo kouše dvakrát, pere košili.|Lucky Praline|Dark shell, liquid centre. Bite once. Bite twice and you will be washing a shirt.
Šlehačka bez Metly|Hodně studená smetana a ruční práce. Velká Metla se o tom nesmí dozvědět.|Cream Without the Whisk|Very cold cream and a strong arm. The Grand Whisk must never find out.
Lízátko o půlnoci|Vař cukr na 150 stupňů a zatoč ho dřív, než ztuhne. Máš na to jeden refrén.|Midnight Lollipop|Boil sugar to 150 degrees and swirl it before it sets. You have about one chorus.
Donut podle citu|Těsto nech kynout, dokud nevypadá spokojeně. Díra doprostřed patří, nic v ní nechybí.|Donut by Feel|Let the dough rise until it looks happy. The hole belongs there, nothing is missing.
Lékořice pro odvážné|Sůl, kořen a černá barva. Polovina hostů odejde, druhá zůstane napořád.|Liquorice for the Brave|Salt, root and black. Half the guests will leave, the other half stay forever.
Dort paní domu|Tři patra a jedno tajemství v prostředním. Poslední řádek někdo vypil i s kávou.|The House Cake|Three tiers and one secret in the middle. Someone drank the last line with their coffee.
Pokyn nočnímu hlídači|Sochy nepočítej dvakrát za noc. Podruhé vždycky jedna přebývá.|Note to the Night Guard|Never count the statues twice a night. The second time there is always one extra.
Mapa slepých chodeb|Dvě vedou ke zdi, třetí ke zdi s dveřmi. Dveře na mapě nejsou.|Map of Dead Ends|Two lead to a wall, the third to a wall with a door. The door is not on the map.
Účet za pyramidu|Kámen, kámen, kámen a oběd pro devět tisíc lidí. Obědy vyšly nejdráž.|Pyramid Invoice|Stone, stone, stone and lunch for nine thousand. The lunches cost the most.
Stížnost mumie|Obvaz se odmotává a průvan z hlavního sálu je k nevydržení. Podepsáno křížkem.|A Mummy Complains|The bandage keeps slipping and the draught from the main hall is unbearable. Signed with a cross.
Návod na skarabeovu kouli|Tlač zezadu a nespěchej. Kdo tlačí zepředu, pozná to brzy.|How to Roll a Scarab Ball|Push from behind and take your time. Push from the front and you will soon know.
Dopis rytíři|Milý rytíři, brnění ti sluší. Prosíme, nespi v něm uprostřed výstavy.|Letter to a Knight|Dear knight, the armour suits you. Please stop sleeping in it in the middle of the exhibition.
Kletba, druhé vydání|Kdo vezme minci, tomu spadne chleba namazanou stranou. První vydání bylo přísnější.|Curse, Second Edition|Whoever takes a coin will drop their toast butter side down. The first edition was stricter.
Seznam zapůjčených věcí|Koruna, meč, kobylka od sarkofágu. Vrátila se jen kobylka, a to ne naše.|List of Loans|A crown, a sword, a sarcophagus latch. Only the latch came back, and it is not ours.
Slovník hieroglyfů|Pták znamená pták. Dva ptáci znamenají, že písaře to bavilo.|Hieroglyph Dictionary|A bird means a bird. Two birds mean the scribe was having fun.
Faraonův vzkaz|Postavil jsem to, aby se na mě nezapomnělo. Kdo tohle čte, tomu děkuji.|The Pharaoh's Message|I built it so I would not be forgotten. If you are reading this, thank you.
Etuda pro líné prsty|Hraje se jednou rukou. Druhá drží čaj a dělá, že počítá takty.|Study for Lazy Fingers|Played with one hand. The other holds the tea and pretends to count bars.
Pochod bubeníka|Čtyři údery a pauza. V té pauze se rozhoduje, kdo je tady rytmus.|The Drummer's March|Four beats and a rest. That rest decides who is really the rhythm here.
Valčík na dvě a půl|Skladatel ztratil půl doby a nechal to tak. Tančí se opatrně.|Waltz in Two and a Half|The composer lost half a beat and left it that way. Dance with care.
Ticho v D dur|Celá stránka pauz. Kritici ji označili za nejlepší část večera.|Silence in D Major|A whole page of rests. Critics called it the best part of the evening.
Píseň rozladěné struny|O půltón níž než ostatní a hrdá na to. Refrén se zpívá mimo.|Song of a String Out of Tune|A semitone lower than the rest and proud of it. Sing the chorus off-key.
Koncert pro jeden triangl|Čtyřicet minut čekání a jedno cinknutí. Nesmíš ho prošvihnout.|Concerto for One Triangle|Forty minutes of waiting and a single ting. Do not miss it.
Ukolébavka pro varhany|Napsaná velmi potichu. Varhany si toho nevšimly.|Lullaby for Organ|Written to be very quiet. The organ did not notice.
Blues zapomenuté kapsy|Lístek, drobné a číslo bez jména. Tónina a moll, jak jinak.|Forgotten Pocket Blues|A ticket, some change and a number with no name. In A minor, naturally.
Přídavek|Hraje se, jen když nikdo neodejde. Zatím zazněl dvakrát.|Encore|Played only if nobody leaves. It has been heard twice so far.
Finále s otazníkem|Poslední takt je prázdný. Skladatel připsal: dopiš si ho.|Finale with a Question Mark|The last bar is empty. The composer added: finish it yourself.
Autoportrét zády|Malíř tvrdí, že je to jeho lepší profil.|Self-Portrait from Behind|The painter insists this is their better side.
Zátiší s chybějícím jablkem|Jablko tu bylo. Pak přišla přestávka.|Still Life with a Missing Apple|There was an apple. Then came the break.
Studie modré|Sedm odstínů modré a jeden, co se vydával za modrou.|Study in Blue|Seven shades of blue and one that was only pretending.
Skica z tramvaje|Čáry skáčou, protože skákala tramvaj. Galerie to vystavila jako záměr.|Tram Sketch|The lines jump because the tram did. The gallery showed it as intentional.
Portrét kočky, pokus devátý|Osm předchozích odešlo z obrazu.|Portrait of a Cat, Ninth Try|The previous eight walked out of the picture.
Návrh na pomník štětci|Tři metry bronzu a pod tím nápis: nevymytý.|Design for a Brush Monument|Three metres of bronze with the words: never rinsed.
Perspektiva pro začátečníky|Všechno míří do jednoho bodu. Většinou k bufetu.|Perspective for Beginners|Everything leads to a single point. Usually the buffet.
Černý čtverec, náčrt|Trval dva roky. Nejdéle zabralo rozhodnutí, že je hotový.|Black Square, a Draft|It took two years. Deciding it was finished took longest.
Studie prázdné zdi|Obraz, který tu visel, si prý někdo odnesl. Zeď je autorčina nejlepší práce.|Study of an Empty Wall|They say someone took the picture that hung here. The wall is the artist's best work.
Poslední tah|Jedna čára přes celou stránku. Nikdo neví, jestli obraz dokončila, nebo škrtla.|The Last Stroke|One line across the whole page. Nobody knows if it finished the picture or crossed it out.
Dům z jednoho listu|Osm přehybů a žádné lepidlo. Sousedy vybírej podle gramáže.|House from One Sheet|Eight folds and no glue. Choose your neighbours by paper weight.
Most přes louži|Nosnost dva jeřábi. Nestavět v dešti, stavba se rozmyslí.|Bridge over a Puddle|Carries two cranes. Do not build in the rain, the bridge will change its mind.
Klika od papírových dveří|Kreslí se tužkou. Kdo zatáhne moc, má v ruce kliku i dveře.|Handle for a Paper Door|Draw it in pencil. Pull too hard and you hold the handle and the door.
Náměstí bez kašny|Kašna v plánu byla. Pak si město vzpomnělo, z čeho je.|Square Without a Fountain|There was a fountain in the plan. Then the town remembered what it is made of.
Letiště pro vlaštovky|Dráha dlouhá jako paže. Odlety podle nálady, přílety pod skříň.|Airport for Paper Planes|A runway as long as an arm. Departures by mood, arrivals under the wardrobe.
Komín, který nekouří|A dobře dělá. Obyvatelé si topí lampičkou, hodně zdálky.|The Chimney That Never Smokes|And quite right too. The residents keep warm by a lamp, from very far away.
Parkoviště na sešívačky|Dvě místa, jedno vyhrazené starostovi. Klíče nech u vrátného.|Stapler Car Park|Two spaces, one reserved for the mayor. Leave the keys with the porter.
Kanalizace z brček|Papírových, samozřejmě. Funguje přesně jedno odpoledne.|Drains Made of Straws|Paper ones, of course. They work for exactly one afternoon.
Věž, co se neskládá|Rozměry přišly správně, papír naruby. Stojí a dívá se dovnitř.|The Tower That Would Not Fold|The measurements were right, the paper was inside out. It stands and looks inwards.
Celé město, měřítko jedna ku jedné|Plán je stejně velký jako město. Poštovné zaplatila radnice.|The Whole Town, Scale One to One|The plan is as big as the town itself. The town hall paid the postage.
Kolečko z budíku|Vyneslo tisíc rán a nikdo mu za to nepoděkoval.|Cog from an Alarm Clock|It raised a thousand mornings and nobody ever said thanks.
Kolečko navíc|Zbylo po opravě. Hodiny jdou i bez něj, a to je na tom to divné.|The Spare Cog|Left over after a repair. The clock runs without it, and that is the strange part.
Kolečko z kukaček|Má jeden zub delší. Proto kukačka kuká jen třikrát, i v poledne.|Cuckoo Clock Cog|One of its teeth is longer. That is why the cuckoo calls only three times, even at noon.
Vteřinové kolečko|Otočí se šedesátkrát, než si toho všimneš.|Seconds Wheel|It turns sixty times before you notice.
Kolečko z věžních hodin|Váží jako kolo od vozu a celé město na něj čeká každou hodinu.|Tower Clock Cog|It weighs as much as a cartwheel and the whole town waits for it every hour.
Tiché kolečko|Naolejované tak dobře, že ho hodinář dvakrát přehlédl.|The Quiet Cog|Oiled so well that the clockmaker missed it twice.
Přestupné kolečko|Pracuje jeden den za čtyři roky. Zbytek má volno.|Leap Wheel|It works one day in four years. The rest is time off.
Kolečko z hodinek po dědovi|Zastavilo se v šest. Nikdo ho nespěchal opravit.|Cog from Grandad's Watch|It stopped at six. Nobody hurried to fix it.
Kolečko, co jde pozpátku|Hodinář ho nechal být. Prý je příjemné mít jedno na své straně.|The Backwards Cog|The clockmaker let it be. It is nice, they said, to have one on your side.
Hlavní kolo|Všechna ostatní tvrdí, že by to zvládla i bez něj. Zatím to nezkusila.|The Main Wheel|All the others claim they could manage without it. So far they have not tried.
Těžítko s chatou|Zatřes a začne sněžit. Uvnitř se právě někdo zlobí, že zametal.|Globe with a Cabin|Shake it and it snows. Someone inside has just finished sweeping.
Těžítko bez sněhu|Vevnitř je léto. Kluziště z toho nemá radost.|Globe Without Snow|It is summer in there. The ice rink is not happy.
Těžítko s tučňákem|Klouže pořád dokola a tváří se, že tam opravdu má namířeno.|Globe with a Penguin|It slides in circles and looks as if it truly has somewhere to be.
Těžítko s lampou|Svítí i po vypnutí. Neptej se, kdo platí účet.|Globe with a Street Lamp|It shines even when switched off. Do not ask who pays the bill.
Těžítko s těžítkem|V tom malém je ještě menší. Dál už nikdo neviděl.|Globe in a Globe|There is a smaller one inside the small one. Nobody has seen any further.
Prasklé těžítko|Voda zmrzla dřív, než stihla utéct. Šikovné.|The Cracked Globe|The water froze before it could escape. Clever.
Těžítko s nádražím|Vlak má zpoždění od roku, kdy sklo zatavili.|Globe with a Station|The train has been late since the year the glass was sealed.
Těžítko s polární září|Mění barvu podle toho, kdo se dívá. Dnes je zelená.|Globe with Northern Lights|It changes colour with whoever is looking. Today it is green.
Těžítko z trezoru|Váží trojnásobek ostatních. To uvnitř se schovává dobře.|Globe from the Vault|It weighs three times as much as the others. Whatever is inside hides well.
Těžítko s ledovým sálem|Je v něm tenhle sál i s malým yoyem. Radši netřes.|Globe with the Ice Hall|This very hall is inside, tiny yo-yo and all. Better not shake it.
Mix na noční jízdu|Strana A je rychlá. Strana B se hraje, když dojede benzin.|Night Drive Mix|Side A is fast. Side B is for when the petrol runs out.
Vzkaz na záznamníku|Tři pípnutí a dech. Volající si to rozmyslel, kazeta ne.|Answering Machine|Three beeps and a breath. The caller thought better of it, the tape did not.
Déšť na neon, 45 minut|Nahráno pod markýzou. Ve třinácté minutě projede tramvaj.|Rain on Neon, 45 Minutes|Recorded under an awning. A tram goes by in minute thirteen.
Kazeta s tužkou|Přetáčela se ručně. Tužka je pořád uvnitř.|Tape with a Pencil|It was rewound by hand. The pencil is still in there.
Hity, které nevyšly|Dvanáct skladeb a dvanáct dobrých důvodů.|Hits That Never Were|Twelve songs and twelve good reasons.
Zkouška kapely ve sklepě|Nejlepší je pauza, ve které se hádají o název.|Band Practice in a Basement|The best part is the break where they argue about the name.
Kurz tance pro samouky|Lekce první: odsuň stůl. Lekce druhá: omluv se sousedům.|Teach Yourself to Dance|Lesson one: move the table. Lesson two: apologise to the neighbours.
Nahráno přes něčí svatbu|Mezi dvěma písničkami zazní ano. Kazeta to nikdy nesmazala.|Taped over a Wedding|Between two songs you hear an I do. The tape never let go of it.
Hučení transformátoru|Umění, tvrdí obal. Elektrikář má jiný názor.|Hum of a Transformer|Art, says the cover. The electrician disagrees.
Poslední kazeta v obchodě|Nemá popis. Kdo ji pustí, vždycky řekne: jo, tohle znám.|The Last Tape in the Shop|No label. Everyone who plays it says: oh, I know this one.
Mapa k vodopádu|Jdi za zvukem. Když zmokneš, jsi tam.|Map to the Waterfall|Follow the sound. If you are wet, you are there.
Mapa opičích zkratek|Všechny vedou vzduchem. Měřítko v banánech.|Map of Monkey Shortcuts|All of them go through the air. Scale in bananas.
Mapa nakreslená popaměti|Řeka teče do kopce a jih je tam, kde je zrovna teplo.|Map Drawn from Memory|The river runs uphill and south is wherever it feels warm.
Mapa s dírou uprostřed|Přesně tam, kde má být poklad. Mravenci mlčí.|Map with a Hole in It|Exactly where the treasure should be. The ants are saying nothing.
Mapa stínů|Platí jen v poledne. Zbytek dne je to hezký obrázek.|Map of Shadows|Valid at noon only. The rest of the day it is a nice picture.
Mapa od papouška|Diktoval ji. Každá odbočka je tam třikrát.|The Parrot's Map|It was dictated. Every turn is in there three times.
Mapa kamenných tváří|Sedm se dívá na východ. Osmá se dívá na tebe.|Map of Stone Faces|Seven look east. The eighth looks at you.
Mapa bahna|Hnědá znamená mělké. Tmavší hnědá znamená sbohem, boty.|Map of Mud|Brown means shallow. Darker brown means farewell, boots.
Mapa cesty zpátky|Jediná, kterou si nikdo nevzal s sebou včas.|Map of the Way Back|The only one nobody ever remembers to bring in time.
Mapa chrámu|Místo křížku je na ní oko. Mrklo.|Map of the Temple|It has an eye where the cross should be. It blinked.
Zrcátko z kabelky|Lichotí. Proto z ní nikdy nevypadlo.|Handbag Mirror|It flatters. That is why it never fell out.
Zrcátko se zpožděním|Ukazuje, jak to vypadalo před vteřinou. Na účes to stačí.|Delayed Mirror|It shows how you looked a second ago. Good enough for hair.
Zrcátko, co zívá|Dívej se dlouho a zívneš taky.|The Yawning Mirror|Look long enough and you will yawn too.
Zrcátko od kouzelníka|Holubice v odrazu je. V sále není.|The Magician's Mirror|There is a dove in the reflection. There is none in the hall.
Zrcátko s puklinou|Půl štěstí, půl smůly. V součtu obyčejné úterý.|The Cracked Mirror|Half luck, half misfortune. Together an ordinary Tuesday.
Zpětné zrcátko|Vidí všechno, co už je za tebou. Netrap se tím.|Rear-View Mirror|It sees everything behind you. Do not let it bother you.
Zrcátko pro zrcadlo|Aby i zrcadlo jednou vidělo, jak vypadá.|A Mirror for the Mirror|So the mirror can finally see what it looks like.
Zrcátko z bludiště|Ukazuje cestu ven. Obráceně.|Mirror from the Maze|It shows the way out. In reverse.
Upřímné zrcátko|Leží sklem dolů. Tak to všem vyhovuje.|The Honest Mirror|It lies face down. Everyone prefers it that way.
Zrcátko s cizím odrazem|Mává. Slušnost je zamávat zpátky.|Mirror with Someone Else in It|They are waving. It is polite to wave back.
Olejnička na panty|Dveře nevržou. Teď nikdo neví, kdy kdo přišel.|Oiler for Hinges|The door no longer creaks. Now nobody knows who came home when.
Olejnička pro nervózní stroje|Dvě kapky a vlídné slovo. Bez toho slova to nefunguje.|Oiler for Nervous Machines|Two drops and a kind word. Without the word it does not work.
Olejnička bez dna|Mechanici si ji půjčují tak dlouho, až zapomněli čí je.|The Bottomless Oiler|The mechanics have borrowed it for so long they forgot whose it is.
Olejnička šéfa směny|Podepsaná, očíslovaná a vždycky někde jinde.|The Foreman's Oiler|Signed, numbered and always somewhere else.
Olejnička na píšťaly|O tón výš. Strojovna to pozná a zpívá.|Oiler for Whistles|One tone higher. The engine room can tell, and sings.
Olejnička s teplým olejem|Pára ji hřeje a ona hřeje ruce. Nejoblíbenější v zimě.|The Warm Oiler|The steam warms it and it warms your hands. A winter favourite.
Olejnička na ozubená kola|Čtyřicet zubů, čtyřicet kapek. Zubař by záviděl.|Oiler for Gears|Forty teeth, forty drops. A dentist would be jealous.
Olejnička nouzová|Otevřít, jen když skřípe všechno. Už dvakrát skřípalo.|Emergency Oiler|Open only when everything squeaks. It has happened twice.
Olejnička učedníka|Víc oleje na podlaze než ve stroji. Tak se začíná.|The Apprentice's Oiler|More oil on the floor than in the machine. That is how you start.
Olejnička hlavního kotle|Kotel s nikým jiným nemluví.|Oiler of the Main Boiler|The boiler speaks to nobody else.
Vzkaz bez adresy|Komukoliv: tady dole je krásně. Vezmi si svetr.|A Message with No Address|To anyone: it is lovely down here. Bring a jumper.
Vzkaz od majáku|Bliká už sto let a ještě nikdo neodpověděl. Zkus to.|A Message from the Lighthouse|It has been blinking for a hundred years and nobody has replied. Give it a try.
Nákupní seznam kapitána|Provaz, citrony, nová loď.|The Captain's Shopping List|Rope, lemons, a new ship.
Vzkaz od chobotnice|Osm podpisů. Jeden od druhého k nerozeznání.|A Message from an Octopus|Eight signatures. Impossible to tell apart.
Dopis, který plaval moc dlouho|Zůstala dvě slova: přijeď brzy. Inkoust se omlouvá.|A Letter That Floated Too Long|Two words are left: come soon. The ink says sorry.
Mapa přílivu|Voda přijde v pět. Na schůzky chodí přesně.|Tide Table|The water arrives at five. It is always on time.
Vzkaz z ponorky|Prosíme, neklepat na okénko.|A Message from a Submarine|Please do not knock on the window.
Stížnost perlorodky|Pořád mě někdo otevírá. Napište mi předem.|An Oyster Complains|People keep opening me. Kindly write first.
Lahev v lahvi|Vzkaz uvnitř zní: dobrá práce, ještě jednu.|Bottle in a Bottle|The message inside says: well done, one more.
Poslední vzkaz z vraku|Zlato jsme odvezli. Klavír se nevešel. Hraje sám.|Last Message from the Wreck|We took the gold. The piano would not fit. It plays by itself.
Espresso|Třicet vteřin a mlčení. Mluvit se smí až po druhém doušku.|Espresso|Thirty seconds and silence. Talking is allowed after the second sip.
Káva na dlouhou noc|Dvojitá, bez cukru a bez výčitek.|Coffee for a Long Night|Double, no sugar, no regrets.
Káva pro návštěvu|Vezmi hezké hrnky. Ty oblíbené schovej.|Coffee for Guests|Use the nice cups. Hide your favourites.
Káva, která vystydla|Udělej ji, odejdi k telefonu, vrať se za hodinu. Hotovo.|Coffee Gone Cold|Make it, take a call, come back in an hour. Done.
Mléčná pěna|Šlehej, dokud neudrží zrnko. Když udrží lžičku, je z ní sádra.|Milk Foam|Froth until it holds a bean. If it holds a spoon, it is plaster.
Káva po turecku|Nemíchej, nespěchej, nedopíjej. Na dně je budoucnost a lógr.|Turkish Coffee|Do not stir, do not rush, do not finish it. The future is at the bottom, with the grounds.
Káva s kardamomem|Tři lusky. Čtvrtý převezme velení.|Cardamom Coffee|Three pods. A fourth will take command.
Ledová káva|Led přijde první, káva druhá, trpělivost třetí. Taje jen jedna z nich.|Iced Coffee|Ice first, coffee second, patience third. Only one of them melts.
Káva bez kofeinu|Recept je stejný. Nikomu to neříkej a uvidíš.|Decaf|The recipe is the same. Tell nobody and see what happens.
Káva pro vedoucí kuchyně|Vaří se jednou denně, vždycky ve stejnou chvíli. Kuchyně ztichne i s konvicí.|The Head Chef's Coffee|Made once a day at the very same moment. The kitchen goes quiet, kettle and all.
Slunečnice, noční odrůda|Otáčí se za lampou. Ráno je z toho zmatená.|Sunflower, Night Variety|It turns towards the lamp. Mornings confuse it.
Mrkev s ambicemi|Zasej do hloubky. Poroste do hloubky, do šířky i do řeči.|Carrot with Ambitions|Sow it deep. It will grow down, out and into every conversation.
Čtyřlístky|V sáčku jsou tři. Štěstí se má trochu hledat.|Four-Leaf Clovers|There are three in the packet. Luck should take a little looking.
Hrách pro netrpělivé|Vyklíčí za noc. Pak už jen popohání ostatní.|Peas for the Impatient|They sprout overnight. After that they only hurry the others.
Dýně, velikost neznámá|Sázej dál od domu. Radši ještě dál.|Pumpkin, Size Unknown|Plant it away from the house. Further than that.
Měsíčník|Kvete jednou za měsíc a jen když se nikdo nedívá.|Moonwort|It flowers once a month, and only when nobody is looking.
Máta|Zasaď ji jednou. Podruhé už nemusíš nikdy.|Mint|Plant it once. You will never need to do it again.
Tráva pro šneky|Roste pomalu, aby jim neutekla.|Grass for Snails|It grows slowly so that they can keep up.
Růže bez trnů|Zahradník jí nevěří a rukavice nesundá.|Rose Without Thorns|The gardener does not trust it and keeps the gloves on.
Semínka bez popisu|Na sáčku je jen: překvap se. Zalévej a couvej.|Seeds with No Label|The packet just says: surprise yourself. Water and step back.
Otisk listu|Milion let starý a pořád má lepší žilkování než tapeta.|Leaf Print|A million years old and its veins still beat any wallpaper.
Ulita|Obyvatel odešel. Nechal tu schodiště.|Spiral Shell|The tenant moved out. The staircase stayed.
Stopa|Pravá. Levou nikdo nenašel, zřejmě skákal.|Footprint|A right one. Nobody found the left, it must have been hopping.
Trilobit|Na světě byl dřív než světový den čehokoliv.|Trilobite|It was here before the world day of anything.
Ryba v kameni|Plave stejným směrem už od třetihor. Skoro tam je.|Fish in Stone|It has been swimming the same way for ages. Nearly there.
Zub neznámého majitele|Podle velikosti ho nikdo nejde vrátit.|Tooth, Owner Unknown|Judging by the size, nobody is going to return it.
Komár v jantaru|Od té doby neštípl. Nejslušnější komár v historii.|Mosquito in Amber|It has not bitten since. The best behaved mosquito in history.
Vejce|Kámen skrz naskrz. Sopka ho pořád zahřívá, pro jistotu.|Egg|Solid stone all the way through. The volcano keeps it warm, just in case.
Pírko v lávě|Lehčí než vzduch, těžší než vysvětlit, jak se sem dostalo.|Feather in Lava|Lighter than air, harder to explain than anything else here.
Kost, která nesedí|Do kostry nepatří žádné. Vědci ji dávají návštěvám na hádání.|The Bone That Does Not Fit|It belongs to no skeleton. Scientists use it as a riddle for visitors.
Souhvězdí Yoyo|Dvě hvězdy a provázek mezi nimi. Ten si musíš domyslet.|The Yo-yo Constellation|Two stars and a string between them. You have to imagine the string.
Mapa blízkého vesmíru|Blízkého jen podle měřítka. Svačinu s sebou.|Map of Nearby Space|Nearby only by scale. Pack a snack.
Mapa černých děr|Několik jich na ní chybí. Právě proto.|Map of Black Holes|A few are missing. That is rather the point.
Dráha komety|Vrací se za sedmdesát šest let. Vzkaz jí nech na lednici.|Path of a Comet|It returns in seventy-six years. Leave it a note on the fridge.
Souhvězdí Lžička|Hned vedle Velkého hrnku. Kreslil ho někdo z noční směny.|The Teaspoon Constellation|Right next to the Big Mug. Drawn by someone on the night shift.
Mapa tichých míst|Ve vesmíru je ticho všude. Mapa je celá zakroužkovaná.|Map of Quiet Places|Space is quiet everywhere. The whole map is circled.
Měsíce, které nikdo nepojmenoval|Číslo čtyři prosí o něco kratšího.|Moons Nobody Named|Number four would like something shorter.
Plánek k dokovacím vratům|Přiletěl rozstříhaný. Stanice dodnes netuší kým.|Plan of the Docking Gate|It arrived cut to pieces. The station still has no idea by whom.
Hvězdy podle babičky|Tahle znamená mráz, tahle déšť a tahle je letadlo.|Stars According to Grandma|This one means frost, this one rain, and this one is a plane.
Mapa domů|Jedna tečka uprostřed. Všechno ostatní je kolem.|Map Home|A single dot in the middle. Everything else is around it.
Řada 1, sedadlo 1|Vidíš všechno. Hlavně nosy.|Row 1, Seat 1|You can see everything. Noses, mostly.
Půlnoční projekce|Přišlo devět lidí. Po filmu jich odcházelo deset.|Midnight Screening|Nine people came. Ten walked out afterwards.
Lístek na vyprodáno|Platí. Jen není kde sedět.|Ticket to a Sold-Out Show|It is valid. There is just nowhere to sit.
Dvojsedačka|Druhé místo zůstalo prázdné. Popcorn se vešel.|Double Seat|The other half stayed empty. The popcorn fitted nicely.
Němý film|Prosíme o ticho. Klavírista vás slyší.|Silent Film|Please be quiet. The pianist can hear you.
Lístek z kabátu|Film si nepamatuju, tu zimu ano.|Ticket from a Coat|The film is forgotten, that winter is not.
Pozvánka na premiéru|Černá kravata, červený koberec, šedá polívka.|Premiere Invitation|Black tie, red carpet, grey soup.
Dvakrát totéž|Stejný film, stejné místo, jiný konec. Pokladní krčí rameny.|The Same Again|Same film, same seat, different ending. The box office shrugs.
Lístek pro promítače|Vstup do kabiny. Jediné místo, odkud je vidět na všechny.|The Projectionist's Ticket|Entry to the booth. The only spot with a view of everybody.
Poslední představení|Na rubu někdo napsal: ještě nechoď. Po titulcích něco přijde.|The Last Show|Someone wrote on the back: do not leave yet. There is something after the credits.`.split('\n').map(r=>r.split('|')),tjStr=(w,i)=>{const r=TJT[w*10+i]||['','','',''];return{n:[r[0],r[2]],p:[r[1],r[3]]}};
