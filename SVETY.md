# Světy plošinovky

Platí od 28. 12. 2026. Cíl je 100 světů, tady je prvních 30. Stavíme je po jednom a každý se nejdřív vyzkouší, pak teprve přijde další. Názvy i nápady jde měnit.

## Pravidla pro každý svět

1. **Deset levelů.** Každý má vlastní jméno a vlastní úkol a přidá právě jednu novou věc. Desátý je boss. Level 1 ukáže zákon světa v bezpečí, 2 až 4 ho rozvinou, 5 až 7 otočí, 8 a 9 spojí všechno dohromady.
2. **Jeden zákon světa.** Když ho z levelu vyndám, přestane dávat smysl. Žádný svět nepřevlékne úkol z jiného.
3. **Vlastní nepřátelé, předměty, prostředí, sběr i hudba.** Všechno kreslené ve stylu yoyí a obchodu: tmavé jeviště, reflektor, lak, sklo.
4. **Dvě yoya.** První představuje svět na mapě a dostaneš ho za všech deset levelů. Druhé se objeví v obchodě, jakmile se svět odemkne.
5. **Provázky jsou v sáčcích.** Provázek světa do nich přibude, když se svět odemkne.
6. Každý level jde projít i s úplně prvním yoyem a bavlnou. Lepší výbava ho jen ulehčí.

## Odměny

| Za co | Co dostaneš |
|---|---|
| Level poprvé | 60 coinů a coin za každý bonbon |
| Zlatý kousek (v levelu jsou tři) | 20 coinů |
| Pátý level světa | Základní sáček: jeden provázek |
| Celý svět | trofej, yoyo světa a Základní sáček |
| Všech 30 zlatých kousků | druhá trofej a Stříbrný sáček |
| Všech 10 tajných kousků | třetí trofej a Stříbrný sáček |
| Každý pátý svět | Zlatý sáček (doplní se se světem 5) |
| Potkaná postava | objeví se ve sbírce hned, ostatní zůstanou neznámé |

## Dovednosti a techniky

- **V každém světě získáš jednu dovednost natrvalo,** většinou po pátém levelu. Nejdřív se živě předvede, pak ji hned potřebuješ. Dál platí ve všech dalších světech, takže s každým světem přibývá způsobů, jak level projít.
- **Vracet se má smysl.** V každém levelu visí tajný kousek (v Cukrárně recept), na který dosáhneš, až dovednost máš. Všech deset je třetí trofej a Stříbrný sáček. Recept nejde vzít ani s nejlepším yoyem bez dovednosti (`testy/plosinovka_recepty.py`).
- **Každý level má aspoň dvě cesty:** bezpečnou a rychlejší, na kterou je potřeba dovednost, speciál nebo lepší provázek.
- Žádná technika se neopakuje jen v jiném převleku. Když se vrátí, musí se potkat s novou věcí a chovat se jinak.

| Druh | Techniky, ze kterých se skládají levely |
|---|---|
| Pohyb | dvojitý skok, odraz od zdi, skluz, dupnutí, vznášení, jízda po stropě, smyčka, vystřelení z děla, jízda na nepříteli |
| Provázek | houpání, švih, přitažení, lanovka mezi dvěma body, prak, lasování běžící věci, uvázání dvou věcí k sobě, tažení nákladu, přetahovaná |
| Prostředí | pás, želé, poleva, led, voda, vítr, stoupající láva, mizející plošiny, otáčení celé scény |
| Čas a rytmus | plošiny na dobu, zpomalení, přetočení zpátky, spolupráce s vlastní minulostí, jízdní řád |
| Hlavolam přímo v levelu | váhy, zrcadla a paprsek, barvy, pořadí, kopie podle předlohy, elektrický obvod, skládání slov, bludiště se stínem |
| Napětí | útěk, honička, plížení, světlo baterky, tma s lucernou, přežij minutu, křehký náklad |
| Změna hry | na chvíli hraješ za nepřítele, dvě yoya naráz, obří a maličké yoyo, let, závod s duchem vlastní nejlepší jízdy |

## Yoya: proč na nich záleží

Každé yoyo je poskládané z pěti věcí. Všechny musí být v levelu cítit a všechny jsou napsané ve výstavce.

| Co | Podle čeho | Co dělá |
|---|---|---|
| **Čísla** | rarita a materiál | skok, rychlost, vznášení, kolik nepřátel srazí jeden švih, srdíčka |
| **Druhý skok** | materiál | osm druhů, viz níž |
| **Speciál** | každé yoyo má svůj | 18 druhů, nabíjí se sbíráním |
| **Stálá vlastnost** | každé yoyo má svou | 16 druhů, platí pořád |
| **Domov** | svět, ze kterého je | dovednost svého světa umí líp než ostatní (Donut vyletí druhým skokem o 1 yo výš) |

### Co dává rarita (skutečné průměry ve hře)

| Rarita | Skok | Rychlost proti prvnímu yoyu | Vznášení | Nepřátel na švih |
|---|---|---|---|---|
| Běžné | 2,5 yo | stejná | 0,1 s | 1 |
| Neobvyklé | 2,6 yo | o 4 % víc | 0,1 s | 1 |
| Vzácné | 2,7 yo | o 9 % víc | 0,2 s | 2 |
| Epické | 2,8 yo | o 12 % víc | 0,2 s | 2 |
| Legendární | 2,8 yo | o 16 % víc | 0,3 s | 2 |
| Ultra | 3,2 yo | o 20 % víc | 0,6 s | 3 |

### Druhý skok podle materiálu

| Materiál | Druh | Co udělá |
|---|---|---|
| plast, keramika | Odraz | odrazí se podruhé |
| guma | Pružina | druhý skok je vyšší než první |
| karbon, průhledný plast | Výpad | vystřelí dopředu a chvilku mu nic neublíží |
| dřevo, perleť | Kluzák | dlouho se vznáší |
| kámen, kov | Buchar | dopadem smete nepřátele do 3 yo |
| sklo, pryskyřice | Střepy | vystřelí dolů pět střepů |
| svítící plast, hliník | Záře | do dopadu mu nic neublíží |
| titan (jen ultra) | Trojskok | ve vzduchu skočí ještě dvakrát |

### Jak budou lepší yoya růst s pozdějšími světy

1. **Zkratky pro silnější výbavu (od světa 2).** V každém levelu dvě: vysoká police (potřebuje skok 2,8 yo), silná zeď (3 nepřátelé na švih), daleký kruh (provázek 6,5 yo), úzká chodba pro rychlé. U každé je znak a číslo, které je potřeba. Základní cestou projde každé yoyo, zkratka dá čas a poklad.
2. **Silnější speciál (svět 3).** Od epických trvá o polovinu déle, u legendárních má druhou fázi.
3. **Dvě stálé vlastnosti (svět 5).** Legendární a ultra mají místo jedné dvě, které k sobě patří.
4. **Domov (každý svět).** Yoyo světa je ve svém světě i ve všech dalších nejlepší v jedné dovednosti, takže má smysl i dlouho potom.
5. **Mistrovství (svět 4).** Yoyo, se kterým hraješ, sbírá zkušenost. Pět stupňů, pátý odemkne vlastní stopu. Oblíbené běžné yoyo se tak vyrovná čerstvému vzácnému, ale nepřeroste ho.
6. **Sady (svět 6).** Yoyo a provázek z jednoho světa spolu dostanou malý efekt navíc.

### Provázky

Délka (4,7 až 8 yo) platí pro kruhy i pro útok, pružnost vymrští, pevnost drží bránu a madla. Druh švihu: Rovný, Lovec, Bič, Kopí, Skokan, Kolotoč (od legendárních). Provázky jsou v sáčcích.

### Yoya světů

| Světy | Yoyo za svět | Yoyo v obchodě |
|---|---|---|
| 1 až 10 | neobvyklé | neobvyklé, coiny |
| 11 až 30 | vzácné | neobvyklé až vzácné, coiny |
| 31 až 60 | epické | vzácné, coiny |
| 61 až 99 | legendární | epické, diamanty |
| 100 | ultra | legendární, diamanty |

Každý desátý svět dá yoyo o stupeň vzácnější. Speciál yoya světa se hodí hned v dalším světě.

## Hudba

Jen vlastní nahrávky ze Suna, nikdy nic počítaného v telefonu. Každý svět dostane tři: **klid**, **akce**, **boss**, všechny ve stejné tónině a tempu, aby šly plynule prolnout.

| Situace | Co hraje |
|---|---|
| Stojíš nebo se rozhlížíš | klid, tlumeně |
| Jedeš | klid, naplno |
| Nepřítel nablízku, houpání | akce |
| Pás, útěk, jízda | akce, nejhlasitěji |
| Pád | zvuk se na okamžik zavře jako pod vodou |
| Boss | boss |
| Cíl | hudba ustoupí fanfáře |

Hlasitost a tlumení podle situace už ve hře fungují s dnešními třemi skladbami. Do zadání v Sunu se za styl světa vždycky přidá: `instrumental, no vocals, seamless loop, 60 seconds`, u akce `same key and tempo, more drums, higher energy`, u bosse `same key, heavier, menacing`.

## Prvních 30 světů

### 1. Cukrárna (hotovo)

- **Vzhled:** noční cukrárna, lak, lízátka, dorty
- **Zákon:** poleva chrání před tím, co má stejnou barvu
- **Nová dovednost:** Dvojitý skok (hotovo, od levelu 6). Ve vzduchu klepni na Skok znovu.
- **Nepřátelé:** Mravenec Kostka, Vosa Medula, Metla Šlehalka. **Boss:** Velká Metla
- **Sběr:** bonbony, zlaté pralinky
- **Yoya:** Donut za svět, Makronka v obchodě. **Provázek:** Cukrová vata, Lékořice
- **Hudba (Suno):** `playful dark electro swing, plucked strings, music box, sugary bells`
- **Levely:**
  1. Noční cukrárna: skoky a mravenci
  2. Na kruzích: houpání
  3. Horký karamel: poleva
  4. Želé postel: odrazy
  5. Mátová fontána: kostka na desku
  6. Běžící pás: jízda bez zastavení
  7. Vosí hlídka: švih
  8. Červené madlo: tři brány
  9. Šlehárna: běžící metly
  10. Velká Metla: boss

### 2. Muzeum

- **Vzhled:** noční muzeum, vitríny, sametové provazy, lasery
- **Zákon:** kdo stojí na podstavci, toho kamera nevidí
- **Nová dovednost:** Spáč. Drž Provázek na zemi, yoyo se točí na místě tak tiše, že ho nikdo nevidí.
- **Nepřátelé:** Kustod s baterkou, Rytíř, Kamera Oko. **Boss:** Faraon Ticho
- **Sběr:** zlaté mince, tři masky
- **Yoya:** Skarab za svět, Amfora v obchodě. **Provázek:** Muzejní lano (rudý samet)
- **Hudba (Suno):** `mysterious heist jazz, double bass, vibraphone, brushed drums`
- **Levely:**
  1. Po zavíračce: vyhni se světlu baterky
  2. Laserový sál: protančit paprsky v rytmu
  3. Podstavec: stůj jako socha
  4. Egyptská chodba: sypající se písek
  5. Vitríny: provázkem otevři sklo ve správném pořadí
  6. Dinosaurus: jízda po páteři kostry
  7. Zbrojnice: rytíř se hne, jen když se nedíváš
  8. Váhy: vyvaž dvě misky sebou a kostkou
  9. Mumie: utíkej, obvaz se rozmotává
  10. Faraon Ticho: boss, probudí ho každý hluk

### 3. Hudba

- **Vzhled:** koncertní sál, obří nástroje, noty ze světla
- **Zákon:** plošiny existují jen na dobu
- **Nová dovednost:** Ozvěna. Dupni v rytmu a na chvíli se objeví schované plošiny.
- **Nepřátelé:** Metronom, Falešná nota, Paličky. **Boss:** Dirigent Forte
- **Sběr:** noty, tři houslové klíče
- **Yoya:** Gramodeska za svět, Tamburína v obchodě. **Provázek:** Struna (zlatá, zní při dotyku)
- **Hudba (Suno):** `symphonic electronic groove, staccato strings, choir stabs, clear strong beat`
- **Levely:**
  1. Ladění: skákej na dobu
  2. Obří klavír: zahraj melodii skoky
  3. Bicí: buben tě vystřelí podle síly dopadu
  4. Struny: brnkni provázkem a most se narovná
  5. Varhany: vzduch z píšťal tě nese
  6. Metronom: průchod jen v jednu chvíli
  7. Gramofon: běž proti otáčkám desky
  8. Kánon: ozvěna zopakuje tvoje skoky a otevře dveře
  9. Ticho: bez hudby musíš rytmus držet sama
  10. Dirigent Forte: boss, mění tempo

### 4. Galerie

- **Vzhled:** bílé rámy, tekoucí barvy, obrazy s hloubkou
- **Zákon:** do obrazu se dá vejít a vyjít jinde
- **Nová dovednost:** Skok do obrazu. Švih proti ploché věci tě přenese na její druhou stranu.
- **Nepřátelé:** Kaňka, Štětec, Zloděj v pruzích. **Boss:** Mistr Falzifikát
- **Sběr:** tuby barev, tři podpisy
- **Yoya:** Paleta za svět, Kubus v obchodě. **Provázek:** Plátno (barví se podle světa)
- **Hudba (Suno):** `minimal deep house with felt piano, airy textures, elegant`
- **Levely:**
  1. Vernisáž: obrazy jako dveře
  2. Čerstvá barva: stopa barvy je cesta
  3. Kubismus: pohled se otočí o čtvrt
  4. Zátiší: skládej věci podle předlohy
  5. Černobílý sál: vidíš jen to, co svítí
  6. Rám: provázkem natoč obraz a podlaha se nakloní
  7. Tečky: skákej po tečkách, které mizí
  8. Padělek: jeden obraz ze tří je falešný
  9. Zloděj: dohoň ho přes pět obrazů
  10. Mistr Falzifikát: boss, kopíruje tvoje tahy

### 5. Papírové město

- **Vzhled:** skládaný papír, nůžky, stíny
- **Zákon:** papír se dá švihem proříznout
- **Nová dovednost:** Řez. Rychlý švih provázkem prořízne papír, látku i pavučinu.
- **Nepřátelé:** Papírový drak, Nůžky. **Boss:** Skartovačka
- **Sběr:** jeřábi z papíru
- **Yoya:** Origami za svět, Krabice v obchodě. **Provázek:** Papírový řetěz
- **Hudba (Suno):** `light plucky folk electronica, paper percussion, ukulele`
- **Hlavní úkoly:** prořízni cestu, slož most, déšť rozmáčí podlahu, let na vlaštovce, útěk před skartovačkou

### 6. Hodinová věž

- **Vzhled:** mosaz, ciferníky, kyvadla
- **Zákon:** páčka vrátí čas o pět vteřin
- **Nová dovednost:** Návrat v čase. Podrž Skok po pádu a vrátíš se o tři vteřiny.
- **Nepřátelé:** Kyvadlo, Kukačka. **Boss:** Pan Půlnoc
- **Sběr:** kapesní hodinky
- **Yoya:** Orloj za svět, Budík v obchodě. **Provázek:** Hodinový řetízek
- **Hudba (Suno):** `steampunk waltz, ticking percussion, clarinet, celesta`
- **Hlavní úkoly:** jízda na ručičce, ozubená kola, vrať zbořený most, spolupráce s vlastní minulostí, dvanáct úderů

### 7. Ledový sál

- **Vzhled:** led, sníh, polární světlo
- **Zákon:** na ledu neubrzdíš, u ohně roztaješ
- **Nová dovednost:** Bruslení. Na hladkém povrchu nabereš rychlost a proneseš ji do skoku.
- **Nepřátelé:** Mrazík, Sněžná sova. **Boss:** Rampouch Král
- **Sběr:** vločky
- **Yoya:** Vločka za svět, Lední kámen v obchodě. **Provázek:** Ledový vlasec
- **Hudba (Suno):** `crystalline ambient trance, glass bells, wide pads`
- **Hlavní úkoly:** dlouhý skluz, tání dveří ohněm, krápníky, lavina, zrcadlové jezero

### 8. Neonová ulice

- **Vzhled:** déšť, neony, zadní uličky
- **Zákon:** projdeš jen zdí své barvy
- **Nová dovednost:** Barva. Švihem vezmeš barvu věci a projdeš jejími zdmi.
- **Nepřátelé:** Dron, Reklama. **Boss:** Vypínač
- **Sběr:** neonové trubice
- **Yoya:** Laser za svět, Kazeta v obchodě. **Provázek:** Neonka
- **Hudba (Suno):** `retro synthwave, driving bass, night city`
- **Hlavní úkoly:** přepínání barvy, střechy vlaků, výpadek proudu, honička s dronem, signál semaforů

### 9. Džungle

- **Vzhled:** liány, chrám, mlha
- **Zákon:** liány drží provázek i na vrcholu houpnutí
- **Nová dovednost:** Liána. Zachytíš se i stropu a rostlin, nejen kruhů.
- **Nepřátelé:** Chameleon, Dravá kytka. **Boss:** Kamenný jaguár
- **Sběr:** tygří oči
- **Yoya:** Tygr za svět, Tukan v obchodě. **Provázek:** Liána
- **Hudba (Suno):** `tribal percussion, marimba, flute, deep bass`
- **Hlavní úkoly:** dlouhé houpání, řeka s krokodýly, chrámové kameny, neviditelný chameleon, útěk před balvanem

### 10. Zrcadlová síň

- **Vzhled:** fialové sklo, odrazy
- **Zákon:** ovládáš sebe i svůj odraz naráz
- **Nová dovednost:** Dvojník. Pustíš po provázku druhé yoyo, které zopakuje tvoje tahy.
- **Nepřátelé:** Strážce, Rozbitá tvář. **Boss:** Dvojník
- **Sběr:** střepy pravdy
- **Yoya:** Zrcadlový tunel za svět, Hranol v obchodě. **Provázek:** Stříbrná nit
- **Hudba (Suno):** `dark mirrored trip hop, reversed piano, breathy vocals without words`
- **Hlavní úkoly:** dva naráz, odraz drží plošinu, křivá zrcadla, pravá a falešná cesta, souboj s odrazem

### 11. Strojovna

- **Vzhled:** mosaz, pára, písty
- **Zákon:** pára tě nese, dokud tlačí
- **Nová dovednost:** Pára. V rozběhu se odrazíš od horkého vzduchu a vystřelíš nahoru.
- **Nepřátelé:** Lis, Šroubek. **Boss:** Kotel Barbar
- **Sběr:** zlaté šrouby
- **Yoya:** Ozubené za svět, Píst v obchodě. **Provázek:** Ocelové lanko
- **Hudba (Suno):** `industrial breakbeat, metal hits, steam`
- **Hlavní úkoly:** písty v rytmu, potrubí, ruční jeřáb, přetlak, jízda na pístu

### 12. Podmořský sál

- **Vzhled:** modrá hloubka, bubliny
- **Zákon:** ve vodě plaveš, bublina je vzduch
- **Nová dovednost:** Bublina. Ve vzduchu se zavřeš do bubliny a pomalu pluješ.
- **Nepřátelé:** Medúza, Ústřice, Úhoř. **Boss:** Oliheň Primadona
- **Sběr:** perly
- **Yoya:** Perla za svět, Ponorka v obchodě. **Provázek:** Mořská tráva
- **Hudba (Suno):** `underwater dub, soft sub bass, harp, bubbles`
- **Hlavní úkoly:** proudy, bubliny jako výtah, temná jeskyně s lucernou, vrak, vír

### 13. Noční zahrada

- **Vzhled:** rosa, květy, světlušky
- **Zákon:** květ vyroste, když ho poliješ světlem
- **Nová dovednost:** Kořen. Zapíchneš provázek do země a vyroste z něj schod.
- **Nepřátelé:** Šnek, Pavouk. **Boss:** Krtek Barón
- **Sběr:** světlušky
- **Yoya:** Květ za svět, Beruška v obchodě. **Provázek:** Popínavá réva
- **Hudba (Suno):** `organic downtempo, kalimba, crickets, strings`
- **Hlavní úkoly:** veď světlušku, rostoucí schody, pavučina, pyl, noční bouřka

### 14. Sopka

- **Vzhled:** čedič, láva, jiskry
- **Zákon:** láva stoupá, nezastavuj se
- **Nová dovednost:** Žhavý kotouč. Po dlouhém roztočení propálíš led, dřevo i vosk.
- **Nepřátelé:** Bublina, Lávový krab. **Boss:** Magma
- **Sběr:** obsidián
- **Yoya:** Láva za svět, Obsidián v obchodě. **Provázek:** Žhavý drát
- **Hudba (Suno):** `epic taiko, distorted bass, low brass`
- **Hlavní úkoly:** stoupající láva, chladnoucí kameny, gejzíry, jízda na krustě, jícen

### 15. Vesmírná stanice

- **Vzhled:** moduly, hvězdy, ticho
- **Zákon:** gravitaci otočíš spínačem
- **Nová dovednost:** Otočení gravitace. Dvakrát klepni na Skok a jezdíš po stropě.
- **Nepřátelé:** Satelit, Zbloudilý robot. **Boss:** Jádro
- **Sběr:** meteority
- **Yoya:** Kometa za svět, Kosmonaut v obchodě. **Provázek:** Optické vlákno
- **Hudba (Suno):** `spacey arpeggios, analog synth, weightless pads`
- **Hlavní úkoly:** chůze po stropě, otevřený vesmír, oprav obvod, vzduch dochází, evakuace

### 16. Kino

- **Vzhled:** plátno, projektor, filmový pás
- **Zákon:** film jde zastavit a přetočit
- **Nová dovednost:** Střih. Na vteřinu zastavíš film a posuneš jednu věc.
- **Nepřátelé:** Klapka, Kaskadér. **Boss:** Režisér Střih
- **Sběr:** filmové pásy
- **Yoya:** Projektor za svět, Popcorn v obchodě. **Provázek:** Filmový pás
- **Hudba (Suno):** `silent film ragtime turning into cinematic beat`
- **Hlavní úkoly:** němý film, western, přetoč záběr, kulisy padají, závěrečné titulky

### 17. Loutkové divadlo

- **Vzhled:** dřevo, nitky, malá okna
- **Zákon:** tahem za nitku pohneš celou scénou
- **Nová dovednost:** Loutkář. Provázkem převezmeš nepřítele a chvíli hraješ za něj.
- **Nepřátelé:** Loutka, Nůžky. **Boss:** Loutkář
- **Sběr:** dřevěná srdce
- **Yoya:** Loutka za svět, Paňáca v obchodě. **Provázek:** Loutková nit
- **Hudba (Suno):** `eerie carnival waltz, accordion, wooden percussion`
- **Hlavní úkoly:** přetni nitku, veď loutku, obrácené jeviště, stínohra, ruce Loutkáře

### 18. Šachovnice

- **Vzhled:** černá a bílá, dlouhé stíny
- **Zákon:** nepřátelé se hnou, jen když se hneš ty
- **Nová dovednost:** Jezdec. Skok do L: nahoru a pak ostře do strany.
- **Nepřátelé:** Pěšec, Jezdec, Věž. **Boss:** Dáma
- **Sběr:** šachové koruny
- **Yoya:** Šachy za svět, Věž v obchodě. **Provázek:** Dvojbarevný splet
- **Hudba (Suno):** `tense minimal orchestral, pizzicato, clock`
- **Hlavní úkoly:** tah za tahem, skok jezdcem, šach v běhu, oběť figury, mat

### 19. Tančírna

- **Vzhled:** disko koule, světelná podlaha
- **Zákon:** v rytmu jsi rychlejší
- **Nová dovednost:** Beat. Trefíš úder hudby a další skok je dvojnásobný.
- **Nepřátelé:** Diskokoule, Vyhazovač. **Boss:** DJ Nula
- **Sběr:** desky
- **Yoya:** Disko za svět, Roztleskávačka v obchodě. **Provázek:** Třpytka
- **Hudba (Suno):** `funky nu disco, slap bass, claps`
- **Hlavní úkoly:** světelná podlaha, laser v rytmu, výtah v basech, tma mezi údery, poslední píseň

### 20. Knihovna

- **Vzhled:** staré knihy, svíčky, žebříky
- **Zákon:** písmena jsou plošiny a skládají slova
- **Nová dovednost:** Slovo. Posbíraná písmena položíš jako plošinu.
- **Nepřátelé:** Mol, Inkoust. **Boss:** Tichý knihovník
- **Sběr:** zlaté záložky
- **Yoya:** Kniha za svět, Kalamář v obchodě. **Provázek:** Záložka
- **Hudba (Suno):** `gentle dark chamber music, harpsichord, page rustle`
- **Hlavní úkoly:** slož slovo, otáčení stránek, inkoustová potopa, zakázané oddělení, kniha, která čte tebe

### 21. Pyramida

- **Vzhled:** písek, hieroglyfy, pasti
- **Zákon:** písek se sype a mění cestu
- **Nová dovednost:** Zrcátko. Na provázku nastavíš zrcadlo a pošleš paprsek za roh.
- **Nepřátelé:** Skarab, Šipkař. **Boss:** Sfinga
- **Sběr:** zlatí skarabi
- **Yoya:** Slunce za svět, Hieroglyf v obchodě. **Provázek:** Zlatý provaz
- **Hudba (Suno):** `middle eastern trap, oud, hand drums, deep bass`
- **Hlavní úkoly:** sypká chodba, hádanka sfingy, zrcadla a slunce, řítící se kámen, hrobka

### 22. Bouřkový mrak

- **Vzhled:** šedé nebe, blesky
- **Zákon:** blesk nabije provázek
- **Nová dovednost:** Bleskový provázek. Nabitý provázek přeskočí mezi dvěma kruhy sám.
- **Nepřátelé:** Blesková koule, Kroupa. **Boss:** Hromobití
- **Sběr:** kapky deště
- **Yoya:** Blesk za svět, Kapka v obchodě. **Provázek:** Drát hromosvodu
- **Hudba (Suno):** `stormy drum and bass, strings, thunder textures`
- **Hlavní úkoly:** výtah z mraků, hromosvody, vítr proti, kroupy, oko bouře

### 23. Kovárna

- **Vzhled:** žhavé železo, kovadliny
- **Zákon:** rozžhavené yoyo taví, studené unese úder
- **Nová dovednost:** Kladivo. Z výšky dupneš a prorazíš podlahu.
- **Nepřátelé:** Kladivo, Uhlík. **Boss:** Kovář
- **Sběr:** podkovy
- **Yoya:** Kovadlina za svět, Podkova v obchodě. **Provázek:** Řetěz
- **Hudba (Suno):** `heavy blues stomp, anvil hits, slide guitar`
- **Hlavní úkoly:** žár a voda, kladiva v rytmu, odlévej most, řetězy, výheň

### 24. Metro

- **Vzhled:** tunely, světla vlaků
- **Zákon:** vlaky jezdí podle řádu, nauč se ho
- **Nová dovednost:** Výhybka. Švihem přehodíš koleje i dveře na dálku.
- **Nepřátelé:** Krtek, Revizor. **Boss:** Poslední vlak
- **Sběr:** žetony
- **Yoya:** Žeton za svět, Turniket v obchodě. **Provázek:** Kabel
- **Hudba (Suno):** `dark techno, train rhythm, station bells`
- **Hlavní úkoly:** mezi vlaky, na střeše, výhybky, výpadek, konečná

### 25. Kouzelnická věž

- **Vzhled:** karty, klobouky, dým
- **Zákon:** klobouk tě přenese do jiného
- **Nová dovednost:** Klobouk. Necháš na místě značku a kdykoliv se k ní přeneseš.
- **Nepřátelé:** Králík, Karta. **Boss:** Velký Iluze
- **Sběr:** esa
- **Yoya:** Klobouk za svět, Karta v obchodě. **Provázek:** Hedvábný šátek
- **Hudba (Suno):** `whimsical dark cabaret, theremin, piano`
- **Hlavní úkoly:** klobouky, rozpůlená cesta, zmizelá podlaha, karetní dům, velký trik

### 26. Trezor

- **Vzhled:** ocel, lasery, zlato
- **Zákon:** ticho: rychlý pohyb spustí poplach
- **Nová dovednost:** Tichý krok. Po zemi jedeš bez zvuku, senzory tě neslyší.
- **Nepřátelé:** Kamera, Zámek. **Boss:** Ředitel
- **Sběr:** cihličky zlata
- **Yoya:** Trezor za svět, Ingot v obchodě. **Provázek:** Titanové lano
- **Hudba (Suno):** `slick spy funk, muted trumpet, tight drums`
- **Hlavní úkoly:** po špičkách, laserová mříž, číselný zámek, čas do poplachu, útěk s lupem

### 27. Horská dráha

- **Vzhled:** koleje, žárovky, výšky
- **Zákon:** rychlost si neseš z kopce dál
- **Nová dovednost:** Smyčka. V plné rychlosti vyjedeš zeď i celý kruh.
- **Nepřátelé:** Utržený vozík, Klaun. **Boss:** Smrtící smyčka
- **Sběr:** zlaté jízdenky
- **Yoya:** Vozík za svět, Balonek v obchodě. **Provázek:** Kolejnice
- **Hudba (Suno):** `fast big beat, carnival organ, adrenaline`
- **Hlavní úkoly:** první sjezd, smyčka, přeskok koleje, tma v tunelu, rekordní jízda

### 28. Křišťálová jeskyně

- **Vzhled:** drúzy, ozvěny
- **Zákon:** tón rozezní krystaly na chvíli jako plošiny
- **Nová dovednost:** Tón. Podržením Provázku zazpíváš a krystaly ztuhnou na most.
- **Nepřátelé:** Krystalový krab, Netopýr. **Boss:** Královna drúza
- **Sběr:** ametysty
- **Yoya:** Ametyst za svět, Geoda v obchodě. **Provázek:** Křišťálová nit
- **Hudba (Suno):** `ethereal glass harmonica, deep reverb, slow beat`
- **Hlavní úkoly:** zpívající most, ozvěna ve tmě, lom světla, padající krápníky, srdce jeskyně

### 29. Zatmění

- **Vzhled:** černé slunce, zlatý okraj
- **Zákon:** světlo a stín se střídají a mění, co je pevné
- **Nová dovednost:** Stín. Proměníš se ve stín a projdeš pod dveřmi.
- **Nepřátelé:** Požírač světla, Stín. **Boss:** Černé slunce
- **Sběr:** sluneční prstence
- **Yoya:** Zatmění za svět, Měsíc v obchodě. **Provázek:** Sluneční vlákno
- **Hudba (Suno):** `dark cinematic pulse, low choir, solo cello`
- **Hlavní úkoly:** dva světy v jednom, stínová cesta, úsvit na deset vteřin, ztracená barva, korona

### 30. Velké divadlo

- **Vzhled:** zlato, samet, všechna světla
- **Zákon:** všechno, co ses naučila ve světech 1 až 29
- **Nová dovednost:** Cesta kolem světa. Provázek opíše celý kruh a spustí všechny naučené dovednosti naráz.
- **Nepřátelé:** hosté ze všech světů. **Boss:** První yoyo
- **Sběr:** zlaté masky
- **Yoya:** Zlatá maska za svět, Reflektor v obchodě. **Provázek:** Zlatá nit
- **Hudba (Suno):** `grand orchestral electronic finale with full choir`
- **Hlavní úkoly:** předehra, dějství první, dějství druhé, přídavek, První yoyo

---

# Zásoba nápadů pro světy 31 až 100

Původní seznam z doby Arény. Co už je mezi prvními třiceti, to se odsud nebere.

## 100 světů (původní návrh)

**Každý svět je jeden nápad.** Má příběh a jeden zákon, který platí ve všech jeho deseti levelech a hraje podle něj i boss. Úkoly, nepřátelé a poklady se střídají, ale vždycky slouží tomu zákonu. Tabulka je návrh, pořadí i nápady se dají měnit.

### Oblouk světa

Inspirace: Nintendo staví levely na čtyřech krocích (ukaž, rozviň, otoč, uzavři) a v Celeste má každá kapitola vlastní mechaniku spojenou s tématem.

Každý z deseti levelů přidá nejvýš jednu novou věc a zbytek je z toho, co hráč už zná.

1. Level 1 zákon bezpečně ukáže (jen Svět 1 má před tím dva levely na základy: tah a otáčky).
2. Levely 2 až 4 ho rozvinou: jiný úkol, víc tlaku.
3. Levely 5 až 7 ho otočí: nepřítel nebo poklad, kvůli kterému musím zákon použít jinak.
4. Levely 8 a 9 všechno spojí.
5. Level 10 je yoyo světa, které zná stejný zákon.

Zkouška, jestli svět drží pohromadě: když z levelu zákon vyndám, musí přestat dávat smysl.

### První tři světy

| | 1 Zákulisí | 2 Zrcadlová síň | 3 Ledový sál |
|---|---|---|---|
| Příběh | Reflektor zhasl divadlo | Zrcadlovka schovala poklady na obě strany | Vločka zmrazila sál |
| Zákon | Je tma. V rozsvíceném kruhu ti nikdo nepřeřízne provázek. | Hraješ ve dvou, odraz rozbíjí a sbírá na druhé straně. | Kdo zpomalí, namrzá. Teplo je jen u ohně. |
| Nepřítel | nůžky jdou po provázku, světla se bojí | strážce kryje štítem tebe, odraz ne | mrazík střílí, když váháš |
| Otočení | zlato a klece schované ve tmě | hlídky odrazu nevadí, zlato vezme on | oheň musíš zapálit, a to znamená zpomalit |
| Boss | drží si světlo pro sebe | útočí ve dvou a trefí ho i odraz | vlny a rampouchy tě nutí být v pohybu |

### Všechny světy

| č. | Svět | Vzhled | Zákon světa | Nepřítel | Poklad |
|---|---|---|---|---|---|
| 1 | Zákulisí (hotovo) | opona, reflektory | tma, ve světle je provázek v bezpečí | nůžky | hvězda |
| 2 | Zrcadlová síň (hotovo) | fialové sklo | hraje s tebou tvůj odraz | strážce se štítem | koruna |
| 3 | Ledový sál (hotovo) | led a sníh | kdo zpomalí, namrzá | mrazík | vločka |
| 4 | Strojovna (hotovo) | mosaz, ozubená kola, pára | pásy unášejí yoyo i provázek | lis, který dupe | zlatý šroub |
| 5 | Ohňostroj (hotovo) | noční nebe, rachejtle | střepy vybuchují a zapalují sousedy, řetězy přidávají čas na zápalné šňůře | prskavka | kometa |
| 6 | Podmořský sál (hotovo) | modrá hloubka, bubliny | proudy táhnou yoyo do strany | medúza | perla |
| 7 | Cukrárna | růžová poleva, lízátka | sirup zpomaluje provázek | želé, které se dělí | makronka |
| 8 | Papírové město | skládaný papír | papír se dá proříznout a otevřít cestu | papírový drak | origami jeřáb |
| 9 | Hodinová věž | ciferníky, kyvadla | čas běží pozpátku po každém návratu | kyvadlo | kapesní hodinky |
| 10 | Džungle | listy, liány | liány chytí provázek jako kotvu | chameleon, který mizí | tygří oko |
| 11 | Vesmírná stanice | kovové moduly, hvězdy | oprav obvod: spoj dva body provázkem | satelit | meteorit |
| 12 | Karneval | masky, konfety | cíl se schovává pod maskami | harlekýn | peříčko |
| 13 | Knihovna | staré knihy, svíčky | rozbij písmena ve správném pořadí | molice | zlatá záložka |
| 14 | Sopka | láva, čedič | láva stoupá, zbývá čím dál míň místa | lávová bublina | obsidián |
| 15 | Bambusový háj | mlha, bambus | bambus se ohne a vystřelí yoyo | panda s bubnem | nefrit |
| 16 | Neonová ulice | neony, déšť | světla mění barvu, trefuj jen stejnou | dron | neonová trubice |
| 17 | Pyramida | písek, hieroglyfy | přesýpací písek zasypává poklady | skarab | zlatý skarab |
| 18 | Skleník | rosa, květy | květ se otevře, jen když u něj chvíli vydržíš | masožravka | orchidej |
| 19 | Bouřkový mrak | blesky, šedá obloha | blesk nabije provázek a ten pak ničí | blesková koule | kapka deště |
| 20 | Loutkové divadlo | nitky, dřevo | nepřátelé visí na nitkách, přeřízni je | loutka | dřevěné srdce |
| 21 | Kaňon ozvěn | červené skály | zopakuj tah: ozvěna projede cestu znovu | sup | geoda |
| 22 | Akvapark | tobogány, voda | skluzavka zrychlí yoyo | vodní dělo | plavecký kruh |
| 23 | Včelí úl | šestiúhelníky, med | med slepí nesené střepy do balíku za víc bodů | sršeň | plástev |
| 24 | Hřbitov lodí | vraky, mlha | kotva drží yoyo na místě | duch námořníka | kompas |
| 25 | Hračkárna | kostky, vláčky | vláček veze poklady po kolejích | cínový vojáček | medvídek |
| 26 | Polární záře | zelené a fialové nebe | záře ukazuje neviditelné střepy | sněžná sova | úlomek záře |
| 27 | Kuchyně | hrnce, dlaždice | teplota: studené nejdřív ohřej | poklička | zlatá naběračka |
| 28 | Šachovnice | černá a bílá pole | nepřátelé se hýbou jen při tvém tahu | jezdec | šachová dáma |
| 29 | Metro | tunely, světla vlaků | vlak projede scénou podle jízdního řádu | krtek | žeton |
| 30 | Zámek duhy | sklo a paprsky | hranol rozdělí yoyo na tři | stín | duhový krystal |
| 31 | Houbový les | svítící houby | veď světlušku bezpečně k lampě | výtrusnice | světluška |
| 32 | Kovárna | žhavé železo | yoyo se rozžhaví a taví zámky | kladivo | podkova |
| 33 | Oblaka | bílé měkké mraky | mraky pruží a odrážejí | vichřík | nebeský zvonek |
| 34 | Laboratoř | baňky, bubliny | smíchej dvě barvy v jedné smyčce | sliz | elixír |
| 35 | Zimní trhy | světýlka, sníh | řetěz žárovek: rozsviť je v jednom tahu | uličník se sněhulemi | perníček |
| 36 | Korálový útes | pestré korály | korál doroste, když ho necháš | ježura | mušle |
| 37 | Divoký západ | prkna, prach | duel: počkej na signál a buď rychlejší | kaktus | šerifská hvězda |
| 38 | Ledová jeskyně | tyrkysové krápníky | ozvěna zvuku ukáže cestu ve tmě | netopýr | safír |
| 39 | Trezor | ocel, lasery | lasery se vypnou jen na chvíli | hlídací kamera | cihlička zlata |
| 40 | Kolotoč | koníci, žárovky | celá scéna se otáčí | splašený koník | zlatý lístek |
| 41 | Lví aréna | písek, praporce | přežij vlny a neztrať provázek | gladiátor | vavřín |
| 42 | Čajovna | porcelán, pára | křehké konvičky nesmíš rozbít | čajová dračice | zlatý šálek |
| 43 | Noční město | střechy, okna | rozsviť okna do daného vzoru | kocour | klíč od města |
| 44 | Magnetárna | cívky, póly | póly přitahují a odpuzují | magnet | siločára |
| 45 | Louka | tráva, motýli | pyl se přenáší z květu na květ | čmelák | čtyřlístek |
| 46 | Katedrála | vitráže, varhany | trefuj tóny podle melodie | chrlič | vitráž |
| 47 | Tržiště | plachty, koření | vyměň, co neseš, za to, co potřebuješ | zloděj, který krade z provázku | koření |
| 48 | Asteroidy | kameny, prázdno | kameny mají vlastní přitažlivost | raketka | hvězdný prach |
| 49 | Maják | moře, kužel světla | nepřátelé jsou vidět jen ve světle majáku | kraken | lucerna |
| 50 | Velké divadlo | zlato, samet | nejlepší novinky ze světů 1 až 49 | režisér | zlatá maska |
| 51 | Bahenní lázně | bahno, bublinky | vyčisti plochu od bahna | bahňák | lázeňský kámen |
| 52 | Pixelové pole | velké pixely | yoyo se hýbe po mřížce | vetřelec | pixelové srdce |
| 53 | Zahrada soch | mramor, živý plot | sochy se hnou, jen když se nehýbeš | socha | mramorová růže |
| 54 | Jeviště stínů | siluety | stín zopakuje tvůj tah o vteřinu později | stínová ruka | stříbrná nit |
| 55 | Sladovna | sudy, měď | sudy se kutálejí a drtí | kutálející se sud | chmelová šiška |
| 56 | Plameňáčí laguna | růžová voda | vlny zvedají a potápějí poklady | plameňák | růžové pero |
| 57 | Observatoř | hvězdné mapy | spoj hvězdy do souhvězdí | kometa | dalekohled |
| 58 | Bazar koberců | vzory, třásně | létající koberec poveze yoyo | džin | zlatý střapec |
| 59 | Kostková hora | kvádry | odebírej kostky, ať se věž nezřítí | kostkáč | diamantová kostka |
| 60 | Tančírna | disko koule | hraj do rytmu a zásahy stojí míň | diskokoule | gramodeska |
| 61 | Mravenčí tunely | hlína, chodby | prokopej cestu k pokladu | mravenec | jantar |
| 62 | Balonky | pastelové nebe | balonek zvedá poklad, praskni ho včas | jehla | zlatý balonek |
| 63 | Pavučina | rosa, vlákna | vlákna chytí yoyo, vytrhni se | pavouk | rosná kapka |
| 64 | Skladiště | bedny, jeřáb | jeřáb přenáší bedny a kryje cestu | vysokozdvižák | tajná bedna |
| 65 | Solná poušť | bílá pláň, zrcadlení | fata morgána: polovina pokladů není pravá | přelud | růže pouště |
| 66 | Rybářská vesnice | sítě, lucerny | vytáhni poklad z hloubky pomalu | štika | zlatá rybka |
| 67 | Kaligrafie | tuš, papír | stopa yoya zůstane a působí jako zeď | inkoustová kaňka | pečeť |
| 68 | Elektrárna | turbíny | drž turbínu v otáčkách, dokud svítí město | zkrat | pojistka |
| 69 | Tundra | mech, stáda | nažeň stádo do ohrady | polární liška | parožní korálek |
| 70 | Palác větru | sloupy, závěsy | každý tah začne jiný směr větru | vzdušný vír | větrník |
| 71 | Noční můra | křivé dveře | najdi rozdíl: jeden kus nepatří | strašák | lapač snů |
| 72 | Ovocný sad | stromy, koše | zralé plody spadnou samy, chytej je | kos | zlaté jablko |
| 73 | Tiskárna | válce, barvy | otiskni tvar podle předlohy | tiskařský šotek | olověné písmeno |
| 74 | Horská dráha | koleje, smyčky | yoyo jezdí po kolejích | utržený vozík | zlatá jízdenka |
| 75 | Studna přání | kámen, mince | hoď část úlovku a získej bonus | žabí král | mince přání |
| 76 | Křišťálová jeskyně | drúzy | krystaly rezonují: rozezni je naráz | krystalový krab | ametyst |
| 77 | Pirátská loď | plachty, děla | děla střílejí po celé šířce | papoušek | dublon |
| 78 | Mlýn | obilí, lopatky | lopatky mlýna otevírají průchod | potkan | zlatý klas |
| 79 | Kouzelnická věž | karty, klobouky | poklad se teleportuje mezi klobouky | králík | esová karta |
| 80 | Zatmění | černé slunce | světlo a tma se střídají a mění pravidla | požírač světla | sluneční prstenec |
| 81 | Ropná plošina | ocel, příboj | doprav bednu přes scénu | racek | černá perla |
| 82 | Origami oceán | papírové vlny | složené lodě nesou poklady | papírový žralok | papírová loďka |
| 83 | Vrakoviště robotů | rez, jiskry | poskládej robota z dílů | vysavač | procesor |
| 84 | Lucernový festival | stovky luceren | vypusť lucerny ve správném pořadí | můra | papírová lucerna |
| 85 | Ruiny bouře | sloupy, liják | sloupy padají, použij je jako most | bouřný pták | žeton boha |
| 86 | Hedvábná cesta | duny, karavana | chraň karavanu před střepy | písečný had | hedvábí |
| 87 | Zoo hvězd | zvířata ze souhvězdí | každé zvíře má jinou slabinu | hvězdný štír | hvězdná stopa |
| 88 | Kino | plátno, projektor | film se dá zastavit a přetočit | klapka | filmový pás |
| 89 | Mlžný přístav | bóje, sirény | siréna ukáže okolí jen na okamžik | mlžný úhoř | lodní zvon |
| 90 | Zrcadlo světů | svět 1 naruby | pravidla ze začátku platí obráceně | tvůj dvojník | dvojhvězda |
| 91 | Kořeny světa | obří kořeny | zachraň strom: zapoj všechny kořeny | červotoč | semínko |
| 92 | Skleněná poušť | roztavený písek | stopa yoya ztuhne na sklo | skleněný hroznýš | skleněná růže |
| 93 | Hudební skříňka | válec, hřebínek | každý zásah hraje tón, slož melodii | baletka | malý klíček |
| 94 | Prázdnota | skoro nic, tma | vidíš jen to, čeho se dotkneš | ticho | jiskra |
| 95 | Srdce stroje | ocel a rubín | srdce bije, úder hýbe scénou | pojistný ventil | rubínový píst |
| 96 | Planetárium | prstence, planety | yoyo obíhá, gravitaci měníš ty | měsíc | malá planeta |
| 97 | Koruna bouře | blesky, zlato | tři počasí najednou | bouřný obr | bouřková koruna |
| 98 | Síň mistrů | portréty, medaile | bez nápovědy, jeden dlouhý tah | mistr | medaile mistra |
| 99 | Rozbité světy | kusy všech světů | mechaniky se střídají během levelu | všichni strážci | úlomek světa |
| 100 | Velké finále | celé pódium svítí | deset soubojů s nejlepšími bossy | První yoyo | Zlatá nit |
