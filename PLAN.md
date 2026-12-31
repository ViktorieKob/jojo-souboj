# YOYO: plán

## Nový směr (28. 12. večer, autorka): YOYO jako plošinovka na šířku

- Dnešní hra (Aréna, 70 levelů) se nezahazuje, půjde spustit z nastavení. Mapa, obchod, výbava, editor, coiny, diamanty a účty zůstanou, jen se přestaví na šířku.
- Hraje se přímo za yoyo. Míchá se skákání jako v Mariovi, rytmus a tempo Geometry Dash a úkoly na způsob ohně a vody. Úkoly jsou **přímo v plošinovce**, žádné samostatné obrazovky jako v Mourkovi. Není to hra pro děti.
- Provázek je hlavní věc: houpání na kruzích, švih po nepříteli, přitahování kostek a madel. Lepší yoyo a provázek levely ulehčí (dosah, skok, náraz navíc), každý level ale jde projít i se základní výbavou.
- **Světy, odměny, rarity a hudba: `SVETY.md` v soukromém repozitáři `yoyo-rozpis`** (prvních 30 světů, cíl 100). Svět má 10 levelů, každý s vlastním úkolem, desátý je boss.
- Mapa je původní: yoya světů nad sebou na provázku, na yoyu je číslo levelu (`drawMap`, `SKM`). Yoyo na mapě je to, které dostaneš za celý svět.
- **Hotovo v 28.23: plošinovka je hlavní hra v `index.html`** (modul `SK_()`, světy `SKW`). Složka `plosinovka/` je původní zkouška, dál se neupravuje. Aréna a starší hry jdou zapnout v Nastavení, Hra.
- Na šířku jsou: hlavní stránka, světy, level, obchod, výstavka, sbírka, nastavení (`LSS`, `orient()`; když je telefon na výšku, otočí se celá hra). Zkušebna v plošinovce ukazuje yoyo z boku na krátké dráze, speciál i provázek (`demoKrok`, `zkUI`). **Zbývá na šířku: editor, balíčky při rozbalování, arkáda.**
- Sbírka: poznané postavy a dvě trofeje na svět, až za celý svět (`TR`): dort = Donut, bonboniéra = Stříbrný sáček. Provázky jsou jen v sáčcích.
- Každé yoyo světa vypadá jako věc z toho světa (tvary `liz, donut, mak, pap`, přidané kousky `EXT`). Totéž provázky.
- Vlastnosti výbavy jsou v levelu znát (`vyb()`): délka = dosah, pružnost = vymrštění, pevnost = jak dlouho zůstane brána, síla = dosah švihu, výdrž = vznášení při drženém Skoku, švih = skok a rychlost, velikost = sběr z dálky, životy = nárazy navíc, speciál se nabíjí bonbony. Od 28.24 má každý z 18 speciálů vlastní účinek podle jména (`SPT`, `specKrok`), test `testy/plosinovka_specialy.py`.
- **Styl levelů = styl yoyí a hlavní stránky (autorka, 28. 12. 22:20):** yoya se nemění, přizpůsobuje se level. Tmavé jeviště, reflektor jede s yoyem, lesklý lak, sklo, tenké světelné linky, pozadí kreslí `kulisy()` daného světa. Yoyo je v levelu přesně z boku. Žádné přeplněné regály ani teplé hnědé světlo.
- Speciály mají v plošinovce vlastní názvy podle účinku (`SPJ`).
- **Před každým levelem (autorka, 28. 12. 22:56: požadavky z Arény platí i tady):** 1. živá ukázka novinky, 2 až 3 kroky, u každého *co udělat* a *co se stane* s čísly podle mojí výbavy, dole svítí tlačítko, které se právě mačká; 2. doporučené yoyo i provázek s důvodem, tlačítko Vzít, případně co koupit, a **koho potkám, jak ho porazit a co se na něj hodí** (`UK`, `SKNE`, `SKLV`, `skPUI`). „Znovu“ jde rovnou hrát. Totéž je v levelu pod „?“ pro všechny dosavadní novinky a rozehraný level počká. Nový nepřítel = řádek v `SKNE` a `SKPR`, nový level = `UK` a `SKLV`. Hlídá `testy/plosinovka_ukazky.py` (každá ukázka musí předvést, co je napsané).
- **Srdíčka:** 3 a k tomu, co přidá yoyo (nejvýš 6). Náraz vezme jedno a jede se dál, pád nebo spálení vezme jedno a vrátí k vlajce. V každém levelu leží aspoň jedno na doplnění, u posledního hra varuje. Když dojdou, level končí a karta řekne, co mě dostalo a jak na to.
- **Dovednosti (autorka, 28. 12. 23:09):** každý svět naučí jednu natrvalo, seznam a techniky jsou v `SVETY.md` v soukromém repozitáři `yoyo-rozpis`. První je dvojitý skok po 5. levelu Cukrárny (`skUmi`, ukázka `UK[10]`), s ním jdou posbírat tajné recepty (`rec`).
- **Ovládání (autorka, 28. 12. 23:06):** vlevo dráha se šipkami jako v káče, ovladač je moje yoyo z boku a točí se za prstem, nahoře je nízký oblouk na míření, který se při míření rozsvítí. **Barva jeviště = barvy nasazeného yoya, jak vypadá z boku** (dva nejsilnější odstíny z obrázku; světla, lízátka, linky, hrany plošin; `jevB`). Pohled je lehce shora, vodorovná plocha je zrcadlo a yoyo se odráží jen v ní, nikdy pod ní. Rekvizity světa si barvu nechávají.
- **Míra yo (nápad autorky, 28. 12. 23:19):** 1 yo = šířka jednoho yoya v levelu (`YO1`, `yoM`). V yo se píše délka provázku, skok i sběr, nikdy v metrech. Provázek má jednu délku (4,7 až 8 yo) a platí pro kruhy i pro útok. V ukázkách a ve zkušebně ji ukazuje pravítko z obrysů yoya.
- **Míření (autorka, 28. 12. 23:20):** švih letí tam, kam tlačím ovladač, a zabije jen to, čeho se opravdu dotkne. Běžný provázek jen rovně, ostatní umí něco navíc (`skTyp`, `SKT`): Lovec si nepřítele najde sám, Bič švihne obloukem nad hlavu, Kopí prorazí všechny, Skokan přeskočí na dalšího, Kolotoč (od legendárních) opíše kruh. Síla yoya = kolik nepřátel srazí jeden švih. Hlídá `testy/plosinovka_svih.py`.
- **Yoya musí mít význam (autorka, 28. 12. 23:27):** rozdíly podle rarity a materiálu, osm druhů druhého skoku (`DSKM`, `DSK`), všech 16 stálých vlastností něco dělá (`SKPA`), yoyo světa má Domov (`DOMA`). Celý plán růstu je v `SVETY.md` v soukromém repozitáři `yoyo-rozpis`, část Yoya. Hlídá `testy/plosinovka_yoya.py`.
- **Zkušebna:** z výstavky, obchodu i editoru vede stejná (`zkUI`).
- Dál: Muzeum (svět 2) podle `SVETY.md` v soukromém repozitáři `yoyo-rozpis`, k němu hudba od autorky.

Jeden společný plán. Hlavní hra je **Aréna**. Nápady na všech 100 světů jsou v `SVETY.md` v soukromém repozitáři `yoyo-rozpis`, seznam všech yoyí a provázků ve `VYBAVA.md`.
Na webu (GitHub) i v artefaktu v Claude je vždycky stejná verze. Po každém hotovém a vyzkoušeném kroku se nahrávají obě místa.


## HLAVNÍ HRA: ARÉNA (směr schválený autorkou 27. 12. večer)

„Tohle je nejlepší směr zatím, směr je super.“ Prstem jezdíš s yoyem po mapě, provázek je útok smyčkou, yoyo útočí nárazem, korálky nabíjejí speciál. Ze hry se šipkou se bere jen ovládání, vzhled je náš.

### Pravidla, která platí pořád

1. **Všechno je propojené.** Jeden zdroj vlastností pro hru, výstavku, obchod, kartu výbavy i editor. Co je napsané, to ve hře opravdu dělá, a co je vidět na provázku (svítí, hoří, mrzne), to i umí.
2. **Každá novinka se ukáže živě**, než ji poprvé potřebuju: co dělá a jak na ni. Ukazuje se při každém spuštění levelu s novinkou, „Znovu“ jde rovnou do hry. Vše je i pod „?“.
3. **Nejvýš jedna nová věc na level** a novinky patří hlavně světům.
4. **Každý level je o trochu těžší** než předchozí a má jasný úkol. Náhodné ježdění nesmí stačit.
5. **Každý svět má něco svého:** vlastní mapu, hlavní úkol, překážku, nepřátele a bosse.
6. **Triky se učím postupně** a naučený trik mi zůstane navždy, ve všech dalších světech i při návratu do starých.
7. Každé yoyo a každý provázek přinášejí něco znatelného. Před levelem hra doporučí výbavu a řekne proč.
8. Testuje se jako člověk, na dvou velikostech telefonu.

### Základ (hotovo)

- **Pohyb:** yoyo je přesně u prstu. Zvednu prst, stojí. Mapa se posouvá, až když jsem blízko kraje.
- **Smyčka:** objedu nepřítele, provázek se zatáhne. Délka = velikost smyčky, pevnost = síla, pružnost = rychlost. Pět druhů podle nejsilnější vlastnosti.
- **Pevná pravidla (od .30, podle nahrávky autorky: stejný pohyb musí mít vždy stejný výsledek a musí být vidět na nepříteli):**
  - *Smyčka:* chytí vždy, když nepřítele objedu zhruba ze 4/5, ať je kruh malý, velký nebo křivý. Tyrkysový oblouk kolem něj ukazuje, kolik zbývá. Prázdná smyčka se nezatahuje.
  - *Klidný nepřítel:* dotyk ho jen odrazí, nic nestojí a nezničí ho.
  - *Svítí a má ostny:* dotyk bere život, vždycky, bez ohledu na věnec. Předem se to ohlásí rozsvěcením. Uzel a náprstek chvílemi, jehla při letu, klubko při kutálení, jehelníček kolem výstřelu, Velký uzel při výpadu.
  - *Každý nepřítel má svůj způsob (od 28.2, autorka: „každý nepřítel se zabíjí stejným způsobem“):* uzel objet, tuhý uzel objet víckrát, jehle přetrhnout nit za ní (vystřelí dopředu a srazí, co jí stojí v cestě), klubko chytit za volný konec a tahem rozmotat (koho s ním trefím, toho srazí), náprstek rozrazit s plným věncem (odletí a sráží), jehelníček rozrazit (jeho špendlíky srazí okolí), Velký uzel smyčkou i nárazem. Škrtič a kovový provázek chytí smyčkou úplně každého. Tyrkysová značka = tady to udělej.
  - Každý nový nepřítel se řídí stejným jazykem: ostny a záře = nesahat, oblouk = objíždím, terč = narazit.
- **Jen kroužit nestačí (od .33, autorka: „když jedu pořád dokola, tak to vždy dám“):** provázek se kroutí jako u skutečného yoya. Po zhruba dvou kolech na jednu stranu se zkroutí a nechytá, srovná ho zatáčka na druhou stranu nebo rovná jízda. Šipka kolem yoya ukazuje kam. Učí se v levelu 2. V testech hraje i hráč, který jen krouží (`JEN KROUŽÍ` v `testy/arena.py`), a od levelu 2 nesmí vyhrávat.
- **Obtížnost se ladí hráčem s lidskými chybami (od 28.1, autorka: „pátý level je skoro nereálný“):** `testy/arena_clovek.py`. Vidí jen obrazovku a se zpožděním, kruhy kreslí křivě, občas ostny přehlédne, hraje s běžným yoyem se 3 životy. Tři styly: poprvé, krouživý (podle nahrávek autorky), zkušený. Cíl pro hráče poprvé: levely 1 až 5 kolem 85 % a víc, 6 až 9 aspoň 50 %, boss kolem 50 %. Starý bot v `arena.py` je přesný jako stroj, slouží jen na chyby a na to, že kroužení a mávání nevyhrává.
- **Aby to bylo fér:** nikdy dva stejní nepřátelé naráz (jen uzly), splněný úkol vrátí život, po zásahu je 2,2 vteřiny ochrana a blízcí odskočí.
- **Jehla (od .33):** stojí zapíchnutá, čárkami ohlásí cestu, proletí po ní rovně a zase se zapíchne. Pod podlahu už nechodí.
- **Editor se neposouvá do strany,** hodnoty mají posuvníky v barvách a číslech ze hry (`testy/editor_vejde.py`).
- **Náraz:** věnec se plní až pořádným rozjezdem (asi vteřina a půl jízdy), náraz ho vyprázdní, silné yoyo ztratí míň.
- **Návod je po krocích (od .32, na přání autorky: smysluplná čeština, hezky na pohled, pomalu):** každá novinka má 2 až 3 kroky, každý krok jednu větu *co udělat* a jednu *co se stane* (`azKroky`). Mátová = tohle dělej, šedá = tohle nefunguje, oranžová = pozor. Ukázka běží polovičním časem, čárkovaná cesta ukazuje kudy jet, výsledek se napíše na jeviště. Na znak kroku jde klepnout a krok se opakuje. Věty se píšou pro každého nepřítele zvlášť, žádné šablony typu „objeď ho“.
- **Editor předvádí schopnosti opravdovou arénou** (`azEdNova`): 18 speciálů, 16 stálých schopností a 10 vlastností provázku mají vlastní scénku. Hlídá `testy/editor_ukazky.py`.
- **Stopy, světla a zrcadla jsou jen na krásu,** v aréně jsou vidět a hodnoty nemění (`testy/arena_ozdoby.py`). Stopa letí za yoyem, světlo barví jeviště, zrcadlo je broušený kruh uprostřed.
- **Panel ve výstavce se vždycky vejde a neposouvá se** (`testy/vystavka_vejde.py`, šest telefonů i s výřezem).
- **Nápověda se počítá z pravidel hry** (`azCesty`), i s mojí výbavou: kolikrát objet, kolikrát narazit. Ukázka předvádí přesně to, co je napsané. `testy/arena_napoveda.py` porovná všechny nepřátele se všemi yoyi a provázky (1757 kontrol) a všech 26 schopností.
- **Ukázky objíždějí přesně po vyznačeném kruhu (od 28.3, podle nahrávky autorky):** yoyo nesmí v ukázce jet přes nepřítele (`azKruz`). Hlídá `testy/arena_napoveda.py` na 768 ukázkách s různou výbavou.
- **Každý svět má vlastní hlavní pohyb, ne další smyčku (autorka 28. 12.: „pořád děláme jen smyčku“).** Svět 1 smyčka, svět 2 paprsek (`azPaprsek`). Než se začne stavět další svět, nejdřív se vymyslí jeho nový pohyb a uzlů v něm má být menšina.
- **Svět 2, Zrcadlová síň:** levely 11 až 20 v `AZL`, `lm` = počet lamp, `lo` = kolik svítí od začátku, `ds` = kdo chodí mimo vlny. Novinky: 11 lampa a paprsek, 12 dvojčata, 14 Odraz, 16 zhasínadlo, 20 Velké zrcadlo. Úkol „rozsviť lampy“ počítá ty, co právě svítí. Když zhasnou všechny, jedna se po 4 vteřinách rozsvítí sama. Hráč poprvé: 57 až 100 %, nejtěžší je 19. Kroužení, mávání ani náhoda nevyhrají.
- **Svět 3, Ledový sál (28.6):** levely 21 až 30, `led:1`, `ic` = kostky, `ra` = interval rampouchů. Novinky: 21 skluz a kostky, 22 sněhová koule, 24 rampouch, 26 brusle, 30 Ledové srdce. Led, koule, brusle i srdce jdou jen skluzem, ne věncem. Tečkovaná čára ukazuje, kam to pojede, a skluz se sám stočí k cíli, když je míření přibližné (`azSmer`). Skutečný tah prstem hlídá `testy/arena_skluz.py`. Hráč poprvé: 21 až 28 nad 70 %, 29 kolem 60 %.
- **Promo video (28. 12.):** 42 vteřin na výšku, česky a anglicky, celé ze skutečné hry. Scénář a záběry v `promo/film.js`, natáčení `promo/film.py`, hudba `promo/hudba.py`. Po větší změně hry jde natočit znovu.
- **Světy 4 až 6 (28.8):** levely 31 až 60, `sw` = pravidla světa (`st`, `oh`, `mo`), kód v `AZSW` (krok), `AZNP` (nepřátelé), `AZKS` a `AZK3` (kreslení), `AZKK` (návody), `AZDS` a `AZDK` (ukázky). Nový svět = přidat klíč do těchto tabulek. Zkroucený provázek kolečko pustí. Kroužení ani náhoda nevyhrávají (nejvýš 2 z 10). Skutečný dotyk hlídá `testy/arena_vir.py`. Hráč poprvé vyhrává skoro vždy, svět 5 je nejlehčí a čeká na ladění podle autorky.
- **Míření nesmí být na milimetry (autorka 28. 12.: „to míření je takové zvláštní“):** paprsek ve světě 2 se od 28.6 sám přichytí k cíli do 17 stupňů.
- **Provázek i yoyo mění nástroj každého světa (od 28.10, `azMer`, `azM`, `AZVT`, `azNit`):** délka, síla a pružnost provázku mění paprsek, skluz, závěs kolečka, plamen i vír (dosah, síla, rychlost). Materiál a vlastnost provázku se projeví při každém zásahu nástrojem, ne jen při smyčce. Velikost a výdrž yoya mění šířku a trvání. Píše to nápověda („Provázek tady“) i doporučení výbavy před levelem. Nový svět = přidat klíč do `AZVT`. Hlídá `testy/arena_provazky.py`.
- **Hudba z nahrávek autorky (od 28.15, Suno):** `hudba/menu.mp3` (Spotlight on the Void) v nabídce, na mapě a v obchodě, `hudba/hra.mp3` (Sleek Magic Show) v levelu, `hudba/boss.mp3` (The Waiting Act), dokud žije boss. Smyčky jsou střižené na dobu a šev je zahlazený v souboru (`HUD`: odkud, kam, hlasitost). V návodu a v pauze se ztiší. Nastavení: Vypnutá, Tichá, Normální. Hudbu už nikdy nepočítat v telefonu, dva pokusy se nelíbily. Další světy můžou mít vlastní skladbu. Než hra začne vydělávat, ověřit práva: skladby ze Suno zdarma jsou jen nevýdělečné. Hlídá `testy/hudba.py`. Do artefaktu v Claude patří i složka `hudba`.
- **Zvuky z materiálu, který je vidět (od 28.13, `zvuk('sklo')`):** sklo se tříští, led praská, kov zvoní, dřevo klepne, nit praskne, uzel povolí, voda šplouchne, oheň zasyčí. Každý má tři podoby, ať se neopakuje. Žádné pípání. Nový nepřítel = přiřadit materiál v `azZnic`.
- **Doporučení yoya i provázku se ukáže před každým levelem (od 28.13),** i když mám jen jedno; pak poradí, co koupit.
- **Boss nesmí padnout na ránu (od 28.16, autorka 28. 12.: „zabít bosse jedním objetím je nesmysl“):** silná výbava ubere víc, ale vždycky jen kousek (`azBd`). Velký uzel potřebuje 6 až 9 zásahů a dvakrát se utáhne: vyhodí uzly, neútočí a nic mu neubere, dokud je nerozpletu; k tomu upadne srdíčko (`azUtah`). Zrcadlo a Srdce 3 až 4, Lis 4 až 6, Kometa 5. Ukázka v návodu bosse nedorazí, ale ubere kousek a napíše, kolik zbývá. Měřeno s nejslabší výbavou: nováček 50 až 60 %, zkušená 90 až 100 %.
- **Nic nesmí zakrýt hrací plochu (od 28.16):** speciál spustí jen broušený prstenec kolem yoya, jméno je vlevo dole. Nápis „víc naráz“ je menší.
- **Odevšad vede cesta domů (od 28.17):** co jde na hlavní menu, jmenuje se „Domů“, ne „Zpět“. Karta s doporučením před levelem má nahoře Domů a Mapa.
- **Hvězdy v testu (od 28.18):** level přeskočený přes „Všechny levely“ si hvězdy pamatuje zvlášť (`sv.azt`, `azStT`). Na mapě jsou vidět, dokud je test zapnutý, do skutečného postupu ani do účtu nejdou. Hlídá `testy/arena_hvezdy.py`.
- **Svět 7, Cukrárna (28.19):** levely 61 až 70, `sw:'cu'`, `ob` = kolik bonbonů má objednávka, `sy` = louže sirupu. Ovládání `azCuPrst`, let `azCara` a `azBeh`, zásahy `azCuZas`. Yoyo se tu nevodí. Bonbony se liší barvou i tvarem. Hráč s chybami vyhraje 40 až 100 %, zkušený 70 až 100 %, čmárání naslepo od levelu 66 nikdy (`testy/arena_cukrarna.py`). Yoyo světa: Makronka. **Další na řadě:** svět 8 Papírové město (vrh a návrat), svět 9 Hodinová věž (čas běží, jen když se hýbeš).
- **Každý svět je úplně jiný (od 28.20, autorka 28. 12.: „každý svět má mít jiné nepřátele, jiný vzhled, jiné úkoly, jiné věci sbírat“):** uzly, jehly, klubka, náprstky, korálky a sklenice patří jen do Zákulisí. Ostatní světy mají v tabulce `AZOB` vlastní obyvatele, věci ke sbírání, věci k rozbíjení, střely, zvuky i slova v úkolech. Nový svět = nový řádek a nové 3D kusy, nikdy nepůjčovat z jiného světa. Nového obyvatele hra dvakrát představí jednou větou.
  - Zrcadlová síň: můry, křišťálové přívěsky; odlesky, zrcátka; hejna. Ledový sál: sněhuláčci, sáňky, ledové hvězdy; vločky, ledové sochy; vánice. Strojovna: pružinky, cívky drátu, matice; šroubky, bedny; směny. Ohňostroj: jiskry, svazky petard, ohnivé větrníky; hvězdičky, krabice s konfetami; salvy. Podmořský sál: rybky, háčky, chaluhy; mušličky, truhly; proudy. Cukrárna: mravenci (kradou bonbony), želé, pralinky, poleva (kape), lízátka; oříšky, dózy; nájezdy.
- **A každý se poráží jinak (od 28.21, autorka: „jestli víš, že je to u některých stejné, tak to uprav“):** 14 obyvatel světů 2 až 6 má vlastní pohyb i způsob, žádný smyčkou (`AZNP`, `azHit`, kreslení navíc `azNovK`).
  - Můra sedá na lampy, sedící chytím. Přívěsek se houpe, rozbije ho paprsek. Sněhuláčci padají jako kuželky. Na sáňky naskočím. Ledovou hvězdu jen odraženým skluzem. Pružinku odstrčím do ostatních. Cívce přejedu drát třikrát. Matici odšroubuju ve směru šipek. Jiskra mi zapálí yoyo. Svazek petard zapálím a dovedu k ostatním. Větrníku proklouznu mezi rameny. Rybka uplave, chytí ji jen vír. Háčku přejedu vlasec. Chaluhu vytrhnu tahem.
  - **Hotovo v 28.22: živá ukázka s prstem ke každému** (`AZDN`: s = scéna, k = prst, klíč = krok). Kdo chodí od prvního levelu světa (můra, sněhuláček, pružinka, jiskra, rybka), je v první ukázce světa. Ostatní mají vlastní level: přívěsek 13, sáňky 23, hvězda 25, cívka 33, matice 37, větrník 43, petardy 45, háček 53, chaluha 55. Dřív se neobjeví, takže platí jedna novinka na level.
  - Opraveno: matice nešla odšroubovat vůbec (strop otáček byl pod hranicí), ukázka lampy se po druhém kole zasekla, na malém displeji se lámal počet coinů.
  - Vyváženo: bossové 20 a 30 mají delší varování a pauzu, 39 je kratší. Jiskra pálí v letu a chytá se, když stojí. Zapálený bouchač běží za hráčem, samozápal ostatním neublíží. Levely 44 až 48 mají víc větrníků, protože ty zbrklé hraní trestají nejlíp.
- **Když sbírám objednávku, musí být klid (od 28.20):** chodí jen mravenci, kteří mi nic neudělají.
- **Po výhře se mapa sama otočí na další level,** i v testovacím režimu, kde se výhra neukládá (`testy/arena_mapa.py`).
- **Speciál:** 18 druhů podle yoya, spouští se klepnutím.
- **Kombo:** zásahy a korálky rychle po sobě násobí body.
- **Víc naráz (od 28.2):** kdo padne do 0,8 vteřiny po sobě, patří do jednoho řetězu, ať ho dostala smyčka, jehla, klubko, náprstek nebo speciál. Dva = coin navíc, tři = tlaková vlna, čtyři = nabitý speciál, pět = život. Velký nápis a na chvíli zpomalený čas. Velká smyčka vezme s sebou i ty, které mám objeté aspoň ze dvou pětin.
- **Vlny místo náhody (od 28.2):** nepřátelé chodí ohlášeně ve tvarech (shluk, řada, had, kruh, kleště) a svítí všichni ze tvaru najednou, takže jde naplánovat, kde je chytit všechny. Mezi vlnami je oddech. Každý level má svoje vlny napsané v `AZL` (`vl`). Další světy dostanou vlastní tvary.
- **Obtížnost 28.2** (hráč poprvé): levely 1 až 5 92 až 100 %, 6 až 8 78 až 100 %, 9 75 %, boss 78 %. Kroužení dokola, mávání a náhoda od levelu 2 nevyhrají nikdy.

### Triky: 20 triků na 100 světů

Trik se dělá tahem. Nový přijde jednou za tři až osm světů. **Všechny naučené triky se dají používat dál a zesilují:** každým použitím sbírají zkušenost a mají stupeň I, II a III (větší dosah, víc síly, nakonec zlatá podoba). Každé yoyo má **oblíbený trik**, který dělá o polovinu silnější (seznam ve `VYBAVA.md`).

| Trik | Svět | Tah | Co udělá |
|---|---|---|---|
| Smyčka (hotovo) | 1 | objet dokola | zatáhne se kolem všeho uvnitř |
| Cesta kolem světa | zatím nezařazeno (ve světě 3 ji nahradil Skluz) | dvě kolečka hned za sebou | yoyo obletí na celé délce provázku a smete všechno okolo |
| Houpačka | 6 | rychle vlevo, vpravo, vlevo | vlna na obě strany, odhodí nepřátele |
| Venčení psa | 10 | dlouhý rovný tah | yoyo uhání dál samo a sráží, co potká |
| Osmička | 14 | nakreslit 8 | dvě smyčky najednou |
| Spáč | 18 | roztočit naplno a držet prst v klidu | přitahuje nepřátele a mele je |
| Výtah | 22 | nahoru a stejnou cestou dolů | yoyo vyskočí, nic ho netrefí, dopad otřese okolím |
| Kolébka | 26 | trojúhelník | klec z provázku, nepřátelé uvnitř nemůžou ven |
| Hvězda | 30 | pěticípá hvězda | paprsky do pěti stran |
| Prak | 35 | dozadu a prudce vpřed | vystřelí yoyo přes celou mapu |
| Spirála | 40 | kolečka zevnitř ven | vír, který vtahuje |
| Pavučina | 45 | třikrát překřížit provázek | síť, ve které se zpomaluje |
| Eiffelovka | 50 | úzké obrácené V | shora dopadne kužel světla |
| Dvojité kolo | 56 | dvě kolečka opačným směrem | druhé yoyo tě chvíli doprovází |
| Blesk | 62 | tři ostré cikcaky | přeskočí na řadu nepřátel |
| Květ | 68 | kvítek o třech lístcích | okvětí tě chrání a řeže |
| Zrcadlo | 74 | tah a hned stejný zpátky | dvojník zopakuje poslední trik |
| Kometa | 80 | velký oblouk přes půl mapy | hořící stopa |
| Nekonečno | 88 | ležatá osmička dvakrát | chvíli se točíš naplno bez zpomalení |
| Velké finále | 96 | tři naučené triky za sebou | všechny se spojí v jeden |

**Řetězy triků:** trik do tří vteřin po jiném triku násobí kombo víc než stejný dokola. Opakování jednoho triku násobí míň, ať se vyplatí je střídat.

### Speciály: spouštěč, na který se chce klepnout (hotovo v .29)

Dole není obdélník, ale **broušený kotouč v barvě yoya**. Korálky se do něj skládají jako drahokamy do prstenu, uprostřed je znak speciálu. Plný kotouč se rozsvítí a roztočí. Klepnutím se rozletí do vlastní animace: každý speciál má jinou barvu, znak, pohyb a zvuk a jeho jméno se na okamžik napíše přes jeviště.

### Materiál provázku: jak vypadá, to umí (hotovo v .29, přesný seznam je ve VYBAVA.md)

| Vzhled | Co smyčka udělá navíc |
|---|---|
| hoří, žhne (oheň, žár) | chycené zapálí, hoří ještě chvíli |
| led, polární záře | přeživší zmrazí |
| blesk | přeskočí na dalšího nepřítele mimo smyčku |
| svítí (světluška, neon, svatozář) | svítí ve tmě, osvětlí jeviště okolo celé dráhy |
| ocel, měď | nikdo ho nepřestřihne, udrží kov |
| zlato, třpyt | z chycených padají coiny navíc |
| perly, rosa | přitáhne korálky z většího okolí |
| puls | smyčka udeří dvakrát |
| noc, hvězdný prach, stín | chycené oslepí, chvíli bloudí |
| pěna | odhodí všechny okolo smyčky |
| vlasec | zatáhne se dřív, stačí skoro uzavřený kruh |
| bavlna, spletené, přechod | bez efektu, zato jsou levné a mají své délky a síly |

### Mapa světů (hotovo v .31)

- Světy arény jsou na mapě s yoyi: číslo levelu je na yoyu světa, svislým tahem se otáčí na další, po šňůře se jede mezi světy. Po výhře vede Další level přes mapu, po desátém levelu přijde oslava a yoyo světa je moje.
- Mapa ukazuje úkol, novinku a hvězdy. Světy, které se teprve staví, mají jméno a větu o tom, co se tam bude dít (`AZW`).
- Výhry v aréně odemykají totéž co dřív: yoya a provázky podle levelu, balíčky, arkády. Postup (`az2`) se ukládá i do účtu.

### Kameny vlastností (hotovo v .31)

Každá schopnost a hodnota má **svůj znak a svou barvu** (`GEM`), všude stejnou: výstavka, obchod, editor, nápověda, spouštěč speciálu. Panel se vejde na obrazovku bez posouvání: nahoře broušené kameny schopností, pod nimi jedna věta k tomu, na co klepnu, dole barevné hodnoty s rozdílem proti nasazenému. Nová vlastnost musí dostat znak, barvu a větu, hlídá `testy/arena_napoveda.py`.

### Propojení (hotovo v .29: výstavka, obchod, editor, nápověda i hra berou totéž)

- **Výstavka a obchod:** u každé věci živá ukázka smyčky, nárazu a speciálu, stejná čísla jako ve hře.
- **Editor:** záložka Vlastnosti ukazuje rovnou, co z toho ve hře bude: druh smyčky, efekt materiálu, sílu, výdrž, speciál. Tlačítko **Vyzkoušet v aréně** s nepřáteli.
- **Kostka v editoru** losuje i tyhle vlastnosti.

### Prvních 20 světů

Každý svět má jiný hlavní úkol. Levely 1 až 3 ho naučí, 4 až 7 rozvinou, 8 a 9 spojí se vším předchozím, 10 je boss.

| # | Svět | Hlavní úkol | Překážka | Nepřátelé a jak na ně | Boss | Trik |
|---|---|---|---|---|---|---|
| 1 | Zákulisí, kostymérna (hotovo) | rozplétat uzly a navlékat korálky | nit po klubkách zpomaluje | uzel: smyčka. Tuhý uzel: víc smyček. Jehla: přetrhnout nit. Klubko: chytit konec a táhnout. Náprstek a jehelníček: náraz | Velký uzel | Smyčka |
| 2 | Zrcadlová síň (hotovo, 28.5) | **rozsvítit sál paprskem:** od svítící lampy jde světlo k yoyu a od něj rovně dál, kde stojím, tím mířím | tma, vidím jen kolem sebe, kolem lamp a v paprsku, ostny září vždycky | Dvojčata: posvítit na obě naráz. Odraz: do stran jede opačně než já, posvítit na něj. Zhasínadlo: rozrazit, než zhasne lampu | Velké zrcadlo: oslnit paprskem, pak rozrazit, lampa zhasne | |
| 3 | Ledový sál (hotovo, 28.6) | **skluz:** rozjedu se, pustím prst a yoyo klouže samo, odráží se a rozbíjí led; rozbít ledové kostky | kostky stojí v cestě, z výšky padají rampouchy (stín varuje, srazí i nepřátele) | Sněhová koule: trefit skluzem, odletí jako v kulečníku. Brusle: krouží, řeže špičkou, trefit když zastaví, za jízdy z boku | Ledové srdce: prorazit skluzem štíty, pak trefit srdce | Skluz |
| 4 | Strojovna (hotovo, 28.8) | **závaží:** kolečko vozím na provázku, švihem rozrážím nepřátele a vozím ho do stroje | pásy unášejí věci, z mřížek šlehá pára | Vojáček: zezadu vytáhnout klíček. Kleště: přestřihnou provázek s kolečkem. Šroub: vyleze ze země, trefit kolečkem | Lis: uteč ze stínu, po dopadu do něj švihni | |
| 5 | Ohňostroj (hotovo, 28.8) | **plamen:** zapálím yoyo o pochodeň a sedm vteřin zapaluju rachejtle | plamen dohořívá | Bouchač: zapálit a utéct, zblízka se zapálí sám a vrátí se. Kapka: hasí plamen. Prskavka: chytit, když doutná | Kometa: jen rachejtlemi | |
| 6 | Podmořský sál (hotovo, 28.8) | **vír:** prst na místě roztočí vír, puštění všechno odhodí; vírem se tahají perly z mušlí | mušle se zavírají | Medúza: vtáhnout a pustit. Krab: vírem na záda a pak naraz. Ježek: jen silný vír | Chobotnice: utrhnout vírem chapadla, pak ji zasáhnout | |
| 7 | Cukrárna (hotovo, 28.19) | **čára:** podržím prst, čas se skoro zastaví, nakreslím cestu a yoyo po ní proletí; objednávky bonbonů v daném pořadí | sirup yoyo zastaví | Želé: rozpůlí se. Pralinka: chce dlouhý rozběh. Lízátko: dvakrát jednou čárou | Dort: sfouknout tři svíčky jednou čárou, třikrát | |
| 8 | Papírové město | **vystřihnout cestu** provázkem po čárkách | zdi z papíru | Vlaštovka: létá nad mapou, chytit při přistání. Skládačka: mění tvar i slabinu | Papírový drak | |
| 9 | Hodinová věž | **doběhnout čas:** dotekem ručiček ho přidávám | ručičky smetou, co jim stojí v cestě | Kyvadlo: počkat na krajní polohu. Budík: zazvoní a přivolá další | Hodiny | |
| 10 | Džungle | **najít ztracená vejce** podle stop | liány drží provázek | Chameleon: vidět je jen ve smyčce. Opice: krade korálky, dohnat ji | Had, který sám dělá smyčky kolem mě | Venčení psa |
| 11 | Vesmírná stanice | **spojit obvody** provázkem mezi dvěma body | bez tíže, všechno dojíždí | Dron: střílí na čáru. Magnetka: přitahuje yoyo | Satelit | |
| 12 | Karneval | **odhalit, kdo má masku** | konfety zakrývají | Harlekýn: vymění si místo. Zloděj coinů | Král masek | |
| 13 | Knihovna | **poskládat slovo** z písmen ve správném pořadí | svíčky dohořívají | Mol: žere písmena. Kniha: zaklapne | Zakletá kniha | |
| 14 | Sopka | **utéct lávě:** mapa pod nohama mizí | láva stoupá | Bublina: praskne a stříká. Kamenáč: jen náraz | Lávový obr | Osmička |
| 15 | Bambusový háj | **ochránit lucernu** | bambus se ohne a vystřelí | Panda s bubnem: vlny. Můry: letí na světlo | Tygří stín | |
| 16 | Neonová ulice | **trefit jen svou barvu**, mění se průjezdem | déšť zhasíná | Dron: má barvu. Kaluž: přebarví mě | Neonový vývěsák | |
| 17 | Pyramida | **vyhrabat poklad:** jízdou odhrnuju písek | písek se vrací | Skarab: kutálí kouli. Mumie: rozmotat smyčkou opačným směrem | Faraon | |
| 18 | Skleník | **vypěstovat květ:** přivézt vodu a držet škůdce dál | trny | Masožravka: chňape, když jsem blízko. Mšice: po desítkách, velká smyčka | Královna trnů | Spáč |
| 19 | Bouřkový mrak | **nabít hromosvody** a vést blesk provázkem | vítr | Kulový blesk: jde po provázku. Mráček: rozdělit nárazem | Bouře | |
| 20 | Loutkové divadlo | **osvobodit loutky:** přetrhnout jejich nitky | opona se zavírá | Loutka: ovládaná shora. Loutkářova ruka | Loutkář | |

Světy 21 až 100 mají nápad, překážku, nepřítele a poklad v `SVETY.md` v soukromém repozitáři `yoyo-rozpis` a do stejné podrobnosti se rozepíšou vždycky, než se začnou stavět. Všech 179 yoyí a 72 provázků je v `VYBAVA.md`.

### Pořadí práce

1. **Hotovo (.28):** ovládání přesně s prstem, svět 1 s 10 levely, živé ukázky, nápověda, opravdový provázek.
2. Spouštěč speciálů, efekty materiálů provázku, propojení s výstavkou, obchodem a editorem.
3. Svět 2: rozsvěcení ve tmě.
4. Svět 3: led a druhý trik Cesta kolem světa, stupně triků.
5. Světy 4 až 6, zvuky a hudba. Pak po třech světech.

Dřívější hry (Postava, Dřívější levely) se zapínají v Nastavení. Nápad Houpání je odložený.

## Odložená hra: levely s postavou (od 27. 12., verze .23)

Nápad autorky. Postava stojí **z boku**, chodí po jevišti od světla ke světlu a skutečnými triky sbírá krystaly. Dřívější levely zůstaly celé, zapínají se v Nastavení (Hra). Rozhodnutí, co zůstane, je na autorce.

- **Nejdřív roztočit:** rychlé švihy dolů, kolem yoya se plní věnec a běží otáčky. **Otáčky jsou čas:** triky jdou dělat jen, dokud se yoyo točí. Na level je daný počet roztočení. Rotace je vidět přímo na yoyu, při docházení zčervená a kymácí se.
- **Yoyo jde přímo za prstem** (od .25, na přání autorky: dřív se po tahu trik přehrál sám a hráč neměl pocit, že hraje). Provázek je napnutý, prst určuje směr, u podlahy yoyo běží a postava jde za ním, bez prstu se houpe samo. Trik se pojmenuje podle toho, co yoyo opravdu udělalo: venčení psa, houpačka, cesta kolem světa. Jdou spojovat za sebou.
- **Rada:** když hráč neví, prst ukáže další pohyb a text řekne co. V levelech s novinkou hned a první světlo nebere otáčky. Ukázka se sama nespouští, je pod „?“. Level nesmí jít vyhrát jen roztočením.
- **Zamotání:** kolo bez síly nebo trhnutí proti směru omotá provázek kolem yoya, rozmotá se mácháním do stran.
- **Nůžky** stříhají provázek, je potřeba počkat na chvíli.
- **Vlastnosti:** yoyo má výdrž, velikost, švih a sílu; provázek délku (zlaté krystaly navíc), pevnost (počet říznutí), pružnost (švih a rychlost rozmotání). Před levelem doporučení výbavy.
- **Lepší yoyo = lepší trik** podle vzácnosti, kreslený světlem: Výtah, Dvojité kolo, Osmička, Hvězda, Květ.
- Postava je vymodelovaná ze vzdálenostních polí (obličej, vlasy, prsty, záhyby látky), doplňky má v barvě yoya.
- Svět 1 Zákulisí: 10 levelů, 4 novinky (roztočení s venčením psa, houpačka, kolo, nůžky). Odměny: hvězdy a coiny.

- Svět 2 Zrcadlový sál (verze .24): 10 levelů, 3 novinky. **Vodorovné triky**, postava se u nich otočí čelem: **trapéza** (yoyo přivedené mezi ruce skočí na provázek a klouže za prstem), **výskok** (trhnout prstem nahoru), **yoyo na prstu** (při výskoku držet prst nahoře, pak vyrovnávat do stran). Prst dolů vrací yoyo dolů.

**Hned další:** svět 3, vlastní novinka a překážka prostředí, další triky na provázku. Zvážit výběr postavy a oblečení.

**Editor:** kostka na novém návrhu losuje i vzácnost (běžné je podle pravidel jednobarevné), pod ní je vypsáno, co padlo. Yoyo v editoru stojí a otáčí se jen prstem.

## Zadání levelů (27. 12.)

Stav: ✓ je ve hře, ◐ je ve hře a ladí se podle hraní, ○ zbývá.

**Ovládání a hraní**
- ✓ Volné točení, ne kreslené tahy. Hraje se na čas a životy, ne na počet tahů.
- ◐ Level se nesmí vyhrát sám. Obtížnost měří zkušební hráč s lidskými chybami, rozhoduje ale to, jak se hraje prstem.
- ✓ Otáčky se rozbíjením nedoplňují.
- ✓ Yoyo vylétá vždycky ze středu scény a prst jde položit kamkoliv (změna z 27. 12., dřív tah začínal pod prstem).
- ✓ Střepy pořád létají.

**Světla**
- ◐ Rozsvěcení zůstává a je těžší. Střepy při něm opravdu útočí na provázek.
- ✓ Kdo rozbije útočící střep a světlo dosvítí, má bonus.
- ✓ Světlo se nikdy nerozsvítí hned. Trik (obkroužit ho) ho jen zrychlí.

**Úkoly**
- ✓ Různé cíle: střepy, světla, poklady, nepřátelé, uvězněné poklady, dva cíle najednou, souboj.

**Bossové**
- ✓ Poslední level světa je boss a je to yoyo toho světa. Je větší, létá, útočí a výhrou ho získám.

**Světy**
- ◐ 100 světů, hotových 6 (levely 1 až 60). Každý přinese něco nového vzhledem, mechanikou, nepřítelem nebo předměty.
- ✓ Svět má význam: jeden příběh a jedno pravidlo pro všech deset levelů i bosse. Svět 1 tma a světlo, Svět 2 odraz, Svět 3 mráz, Svět 4 běžící pásy, Svět 5 řetězové výbuchy, Svět 6 proud.
- ✓ Inspirace jinými hrami je popsaná v `SVETY.md` v soukromém repozitáři `yoyo-rozpis`.

## Pravidla pro všechny levely

- Level s novinkou má živou ukázku (`DN`, `NOV` v index.html): prst, celý tah po krocích, proč, co pomáhá a co ničí. Ukáže se pokaždé, když se level pustí, i při opakování. Zkusit znovu jde rovnou hrát.
- Karta novinky vypadá jako zbytek aplikace: nahoře tenký nadpis jako logo, uprostřed scéna s ukázkou, pod ní vždycky jen jeden krok s ukazatelem a dvě malé scény s 3D předmětem (zelené světlo pomáhá, červené ničí, předměty v `DI9`).
- Level bez novinky jde rovnou hrát. Otazník během hry ukáže všechno, co v levelu je.
- **Co je v levelu, má důvod.** Střepy jsou jen tam, kde se počítají, jinde přilétají jen útočníci a lovci a po návratu zmizí. Světlo je tam, kde se rozsvěcuje jako úkol nebo něco ukrývá (level 5: hvězdy). Ve Světě 3 hoří ohně od začátku, protože hřejí. Hlídka vždycky něco hlídá. Hlídá to `testy/pravidla.js`.
- **Novinky patří světu, ne každému levelu.** Svět má nejvýš čtyři nové věci a bosse, první svět šest, protože učí základy. V jednom levelu nejvýš jedna a nic, co ještě nebylo vysvětlené. Hlídá to `testy/pravidla.js`.
- **Každý level má úkol, jen sbírat střepy nestačí.** Druhy úkolů: svítit, dostat zlato od hlídky, plná cesta (aspoň tolik najednou), kolečko kolem skupiny, chytit hlídky do kolečka, trefit víc jednou střelou, řetěz výbuchů, porazit nepřátele, osvobodit poklad, vzít perly z otevřených mušlí. A vždycky je se čemu vyhnout nebo co ubránit.
- **Náhodné máchání nesmí vyhrávat.** `testy/nahoda.py OD DO POČET bezny` hraje naslepo, `testy/clovek.py` míří. Rozdíl musí být vidět.
- Každý level je o kus těžší a musí jít prohrát.
- Za levely coiny a hvězdy, za svět jeho yoyo.
- Všechno 3D a ve stylu Reflektor: tma, světlo, broušené plošky, tenké linky.
- Vlastnosti yoya a provázku musí být při hraní znát.
- Každý level před nahráním odehraje zkušební hráč (`testy/clovek.py`): reaguje pozdě, míří nepřesně a nestíhá všechno. Nováček má vyhrát aspoň polovinu pokusů, běžný hráč aspoň tři čtvrtiny a pořád přicházet o životy.
- Útok na provázek je vždycky předem vidět (červená šipka na kraji) a sílí postupně.

## Mechaniky: co na co působí a odkdy

Každá mechanika platí stejně na všechno a před levelem, kde se učí, nedělá vůbec nic. Hlídá to `testy/mechaniky.py`: kolečko kreslí nepřesným prstem a zkouší ho na každé věci.

| Mechanika | Od levelu | Co dělá |
|---|---|---|
| Start tahu | 1 | yoyo vylétá vždycky ze středu scény k prstu, ať ho položím kamkoliv; po návratu je zase uprostřed a blízko středu nic nestojí |
| Náraz | 1 | rozbije střep, klec a nepřítele až na víc nárazů, poklad sebere; červené hlídky se dotknout nesmí |
| Návrat | 1 | teprve teď se počítá, co yoyo nese; za 5 najednou 1 navíc |
| Otáčky | 2 | ubývají časem, cestou i zásahy, plné jsou až po návratu |
| Svícení | 3 | podržení plní kruh, rozdělaný kruh skoro neubývá |
| Útoky při svícení | 4 | střepy ohlášené šipkou letí na provázek; v rozsvíceném kruhu ho nikdo nepřeřízne |
| Lovci | 17 | přibývají podle toho, kolik neseš; návrat je odvolá |
| Speciál a jiskry | 37 | do té doby tlačítko ani jiskry nejsou vidět |
| Odraz | 11 (Svět 2) | rozbíjí, sbírá i svítí; hlídka mu neublíží, zásahy stojí otáčky |
| Kolečko | 13 | stačí dojet zpátky k provázku; rozbije vše uvnitř včetně hlídek, klecí a nepřátel, poklady sebere; zamčená klec chce klíč |
| Kolečko na světlo | 13 | plní se 6 vteřin třikrát rychleji, dosvítit se musí |
| Mráz | 21 (Svět 3) | kdo stojí, namrzá; pohyb a oheň pomáhají |
| Zamrzlý poklad | 25 | led kolem něj rozbije jen rychlý švih |
| Střela | 27 | puštění za jízdy; zásahy v letu jsou zdarma, zrychlí i světlo |
| Pásy | 31 (Svět 4) | unášejí střepy i provázek; po směru stojí cesta méně otáček, proti směru víc |
| Lis a tvrdé střepy | 33 | lis předem bliká a pod ním přijdu o život; tvrdý střep rozbije na dva úlomky |
| Ozubená kola | 35 | kolo se roztočí jen kolečkem a otevře svou klec |
| Výbuchy | 41 (Svět 5) | rozbitý střep zapálí sousedy |
| Puma, prskavka | 43, 45 | ocelovou klec otevře jen výbuch, od kterého se musí utéct i s provázkem; prskavka nechává jiskry |
| Proud | 51 (Svět 6) | nese střepy i yoyo kousek vedle prstu a po chvíli se otočí |
| Mušle, ježek | 53, 55 | perla jen z otevřené mušle; ježek jen kolečkem |

**V zásobě pro další světy** (hotové, vyzkoušené, teď v žádném levelu): dvojčata, velké a namrzlé střepy, rampouchy, vichřice, zhasínající ohně, zámek a klíč, hvězdy ukryté u lamp, šrouby na pásu, páka, pára, magnet, zápalná šňůra, rakety, stejná barva, světla popořadě, déšť jisker, bubliny, medúza, rybí lucerna, korály, vír.

Na pásech a v proudu stačí kolečko dojet o něco volněji. Bossové: Soukolí dupe jako lis, Rachejtle odpaluje výbuchy, Perla vtahuje; zlatí jsou vždycky chvíli po útoku.

## Ukazatel je skutečný provázek

Pod nápisem je vidět můj opravdový stočený provázek: jak je dlouhý, na začátku má očko na prst a za ním omotávky z niti, kolik jich je celých, tolik říznutí vydrží, a na konci visí moje yoyo podle toho, kolik zbývá otáček. Při říznutí jedna omotávka praskne a nit se odvine; poslední celá je červená.

**Jeden provázek, jedna páska** (`paska` v index.html): stejný obrázek používá provázek nad yoyem, kus mezi půlkami, navinutí na ose i ukazatel. Nikde nesmí být vidět spoj ani jiná barva. Kontroluje `testy/spoj.py`. Kontroluje se přes `testy/provazek.py`.

## Strojovna je stroj

Pásy mají desky, válečky a na konci drtič, do kterého střepy padají, proto je musím stihnout. Žádný pás nejede přes domovské místo yoya a jsou jen v levelech, kde po nich něco jezdí. Ozubené kolo stojí hned vedle své klece a vede k ní řetěz. Stejně promyšlené mají být i další světy: každý kus prostředí něco dělá.

**Ohňostroj:** střepy, které od sebe chytnou, spojuje doutnák; zlatý znamená, že je jich dost na řetěz. Za splněný řetěz a za rozsvícené světlo vyletí skutečný ohňostroj. Hlídka je rotující kolo z raket. **Podmořský sál:** šmouhy a řasy ukazují, kam a jak silně nese proud, a před otočením zeslábnou. Mušle sedí na kamenech, rozsvícené světlo je maják, hlídka je mina.

## Výbava před levelem

- Před každým levelem se ukáže karta s doporučením: velké jméno nahoře je yoyo nebo provázek, který hra doporučuje, a rovnou je vybraný. Yoya visí vedle sebe jako v obchodě, vlevo to, co mám teď, vpravo další nejvhodnější, a posouvají se prstem.
- Statistiky srovnávají výběr s tím, co mám teď: dutý bod = mám, plný = vybírám, zelená = lepší, červená = horší, k tomu procenta. Nahoře a bíle je to, co v levelu rozhoduje. Když je v obchodě něco ještě vhodnějšího, na co mám, napíše to.
- Dokud mám jen jedno yoyo a jeden provázek, karta se neukazuje. Zkusit znovu jde rovnou hrát, po prohře je tam tlačítko Výbava. Každý level jde kdykoliv zopakovat s jiným yoyem.
- Čísla se počítají ze stejných vzorců jako hra. Váhy jsou podle zkušebního hráče: `testy/clovek.py 27 27 20 novacek start,reflektor`. Kartu hlídá `testy/vybava.py`.
- Každý svět má zákon pro materiál: na ledu dřevo a guma namrzají pomaleji, na pásech guma neklouže, v Ohňostroji silnější yoyo dělá větší výbuchy, v proudu kov, kámen a titan drží směr. V Zákulisí rozhoduje svícení, v Zrcadlové síni velikost. Další světy dostanou svůj.

## Co dál, v tomhle pořadí

1. Odehrát prstem všech 60 levelů za sebou a doladit obtížnost Světů 1 až 6.
2. Světy 7 až 9 a pak další po třech podle `SVETY.md` v soukromém repozitáři `yoyo-rozpis`.
3. Hlídat nahoře místo: nápis, tlačítka a proužek se nesmí překrývat ani na malém telefonu.
4. Zvuky: každý materiál, provázek, střep a trik zní jinak.
5. Schopnosti podle rarity: běžné 1 vlastnost a speciál, ultra 4 vlastnosti a 2 speciály.
6. Žebříček Arkády, případně čtvrtá až šestá Arkáda, každá úplně jiná hra.

## Arkády (hotové tři)

- Tři Arkády s volným točením, každá na jiném principu, se stejnými 3D věcmi jako levely.
- Poslední světlo: 45 vteřin, lampy přidávají čas. Nekonečná síň: tři životy, bomby a uteklé střepy. Barevná revue: řady stejné barvy a potlesk.
- Yoyo rozbíjí i cestou zpátky. Bonusy v kapslích, speciál yoya na tlačítko, návod před první hrou.
- Nejsou ke každému světu. Časem jich bude 2 až 6. Vybírají se přejetím mezi visícími yoyi.

## Měny

- Coiny: běžná měna, zlatý 3D kroužek.
- **Odměny za level (od 28.7, změřené hráčem s lidskými chybami, `azOdm`):** nasbírané coiny + první dohrání 30 (boss 90) + 10 za každou novou hvězdu, to celé o čtvrtinu víc za každý další svět. Karta výhry ukazuje, z čeho se to skládá. Svět 1 dá kolem 850 coinů, svět 6 kolem 1900. Opakování levelu dá jen nasbírané, 26 až 58.
- **Hvězda za kombo:** počítá jen sražené věci, korálky kombo jen prodlouží. Cíl jsou tři čtvrtiny všeho, co se dá v levelu srazit (`azKc`). Dřív ji dostal každý.
- **Dvě měny.** Coiny (kroužek) jen za levely. Diamanty jen z Arkády: letící diamant, nasbírané hvězdy (každý další stojí víc) a jednou za čas za stupeň.
- **Jeden obchod** pro všechno: yoya, provázky, stopy, světla, zrcadla a balíčky, všude podle rarit. Do vzácných se platí coiny, od epických diamanty. Ultra kousky (duhová stuha, duhový reflektor, duhové zrcadlo) za velký obnos.
- Koupené světlo a zrcadlo je vidět i ve hře. Ve Výstavce je všechno, co vlastním: yoya, provázky, stopy, světla i zrcadla.

## Velký editor (hotový 26. 12. pro yoya, provázky, stopy, světla i zrcadla, s kostkou na celou věc a cenou, která se počítá sama)

- Vidět všechna yoya ve hře, i ta původní. Dělená podle rarity a pak na původní a moje.
- Každé jde upravit, uložit a smazat: vzhled, hodnoty, síla, speciál a co umí pořád.
- Kde se získá: obchod za coiny nebo za diamanty, odměna za level nebo svět, vybraný balíček, nebo nikde.
- Jméno vlastní, nebo náhodné kostkou.
- Období: od kdy do kdy se dá získat (třeba vánoční od 12. 12. do 6. 1.), i každý rok. Kdo ho má, tomu zůstane.
- Změny si nejdřív vyzkouším jen já, pak je pustím všem. Smazané zmizí z obchodu a balíčků, kdo ho má, tomu zůstane. Moc silné yoyo editor jen ohlásí.
- Začínáme yoyi, pak provázky, stopy, světla a zrcadla.
- Hotovo: obrázek z telefonu jako vzor (PNG i s průhledností) a 12 nových vzorů.
- Hotovo: pohled Vše, moje i původní věci dohromady, u každého druhu.
- Přehledně, skoro bez posouvání.

## Čísla levelů na yoyích světů

Každý svět má vlastní styl čísla podle svého yoya: jiné písmo, tloušťku, délku i hloubku. Číslo je menší a decentní, sedí na tvaru a nikdy nemá rámeček.

- Svět 1, Reflektor: velké tlusté číslo z vrstevnic (zůstává)
- Svět 2, Zrcadlovka: úzké vysoké číslo vybroušené do plošky
- Svět 3, Vločka: číslo vyryté v ledu a zasypané sněhem
- Svět 4, Soukolí; Svět 5, Rachejtle; Svět 6, Perla: číslo sedí na tvaru jejich yoya
- Další světy: styl se vymyslí spolu s yoyem světa

## Zálohy

- Kreslené tahy: větev `zaloha-levely-kreslene`, ve hře Nastavení.
- Původní volné točení: větev `zaloha-levely-toceni` a soubor `zaloha/levely-toceni.html`, ve hře Nastavení.
- Míření natažením se nelíbilo, je jen v historii.

## Konec levelu, balíčky a sbírka (28. 12.)

- Výsledky jsou scéna, ne tabulka: vlevo jeviště světa, yoyo se spustí na podium a kolem padají věci ze světa, vpravo se rozsvěcují pralinky, bonbony, recept a srdíčka. Kroužek na podlaze = hotové levely světa. Vzhled každého světa určuje `kon` v `SKW` (co padá, do čeho se sbírá). Nový svět musí mít svoje.
- Po prohře stojí na podiu ten, kdo hráče dostal, a vedle je rada.
- Balíček jde otevřít rovnou z výsledků. Potom: nasadit, další level, vyzkoušet, hrát znovu, mapa.
- Sbírka: prstem do stran se věc otáčí, klepnutím stojí nebo se točí. Neznámá postava je jen stín a píše, ve kterém levelu ji hráč potká.
- Tajný recept: bez dvojitého skoku je zhasnutý a hra řekne, kdy ho hráč získá.
- Test: `testy/plosinovka_konec.py`.

## Viditelná plocha (28. 12.)

Okno Claude bývá nižší, než hlásí `innerHeight`. Rozměr hry se proto bere z `videt()`, které měří skutečně viditelnou část a hlídá změny. Test: `testy/viditelna_plocha.py`.

## Boss, ovládání a zkušebna (29. 12.)

- **Boss má životy v číslech** (`#bsb`) a každá rána ukáže, kolik ubrala. Velká Metla má 100 a tři fáze: skok shora na korunu (rána podle materiálu a vzácnosti, `UMAT`), vyškubnutí madla (podle pevnosti provázku), vracení kuliček šlehačky švihem. Švih a speciál ubírají vždycky. Za jedno padnutí nejvýš dvě rány shora, gumové yoyo tři.
- **Každý další boss musí mít jiný způsob boje.** Žádný neopakuje kombinaci z jiného světa.
- **Míří se všemi směry**, i dolů. Test `testy/plosinovka_mireni.py`.
- **Speciál:** tlačítko má jeho znak a jméno, před levelem i na začátku je napsané, co umí. Klepnutí na nenabitý ho jen vysvětlí.
- **Ukázka** před levelem má stejné ovladače jako hra.
- **Zkušebna** má dvě obrazovky (`skZ.f`): 0 výběr (yoyo visí na provázku, vlevo co umí yoyo, vpravo co umí provázek, přepíná se dole pod palci), 1 zkoušení s celým ovládáním. Test `testy/plosinovka_zkusebna.py`.
- **Hlasitost:** Nastavení má dva posuvníky, Hudba a Zvuky (`sv.vh`, `sv.vz`).
- **Hra z plochy:** iPhone tam hlásí menší výšku, `STA()` v `videt()` to srovná.
- Rozhodnutí o hudbě: v levelech bude skládaná hudba se skutečnými nástroji jako v Mourkovi, Suno zůstane jen v menu.

## Honička za diamantem (29. 12.)

- Nahradila obě staré arkády. Diamanty jsou jen odsud. Otevře se po 2. levelu.
- Yoyo jede samo, diamant ujíždí (`H9.D`). Přiblíží bonbony, sražení nepřátelé a turbo, zdrží náraz a pád. Chytí se provázkem, když je na dosah. Nad 30 utekl.
- Cena roste s počtem chycených v jedné jízdě: 1, 1, 2, 2, 3 až 5. Rekord `sv.ar.h`. S půjčenými věcmi se nic neukládá.
- Trať se staví po úsecích, každý má jiné jeviště (`HKUL`).
- Testy: `testy/honicka.py` (roboti), `testy/honicka_dotyk.py`.
- Kód na všechno teď přepínače i zapne, kromě Nového hráče. Triky a Výhra z Testování pryč.

## Hudba Cukrárny (29. 12., verze .29.3)

- Levely, boss a Honička mají skládanou hudbu z opravdových nástrojů (`hudba/nastroje.json`, objekt `NAS9`). Každý level má svou tóninu, tempo a sólový nástroj, přidává se u nepřátel a k cíli, boss má vlastní skladbu ve třech stupních podle svého života. Honička zrychluje s časem.
- Suno `menu.mp3` hraje v nabídce, v mapě, v obchodě a při výběru ve zkušebně. `hra.mp3` a `boss.mp3` slouží jen jako záloha, když se nástroje nestáhnou.
- Zvuky jsou nahrané údery stejných nástrojů a materiálů. Hlasitost obojího je v Nastavení.
- Hvězdy, laso, výbuch a ozvěna se bez cíle v levelu nespálí. Ve zkušebně se ukážou vždycky a nepřátelé se tam vracejí.
- Testy: `testy/hudba_levely.py` (hlasitost každého levelu), `testy/hudba_zive.py` (co hraje kde), `testy/plosinovka_bezcile.py`.

## Jednotný vzhled a editor na šířku (29. 12., verze .29.4)

- **Celá šířka je jedno jeviště.** Vlevo scéna, vpravo skleněná deska na dvou provázcích (`--sklo`, `--hrana`), tlačítka z laku (`--kour`, `.go`). Pokračování jeviště kreslí `pozadi9()` na `#poz`. Platí pro menu, mapu, výstavku, obchod, sbírku, nastavení, ukázky, výsledky, Honičku i editor. Nová obrazovka má použít totéž.
- **Honička:** na vstupu yoyo po diamantu vystřelí a on uhne, pravidla jsou tři živé obrázky (`hoObr`).
- **Zkušebna:** každá vlastnost má svůj kámen, barvu a jméno. Písmo se zmenší samo, když je popis dlouhý (`zkFit`). Yoyo se podržením úplně zastaví a stojí.
- **Vlastnosti provázků** platí v levelech (`SKFX`, `svihVl`), test `testy/plosinovka_vlastnosti.py`.
- **Editor je na šířku** a jeho hodnoty i texty odpovídají dnešní hře (`EDH`). Stará ukázka z arény se nespouští.

## Svět 2: Muzeum (29. 12., verze .29.5)

- Zdroj světa je `zdroj/svet2.js`, do `index.html` je vložený mezi značky `/*SVET2*/`. Obecné: `SKW[].l` = svět je hotový, `VOC` = slova světa, `skL` je pořadí levelu přes všechny světy (0 až 19), `ukI()` převádí level na ukázku.
- Zákon světa: kdo stojí na podstavci (nebo je Socha, dovednost po 5. levelu), toho hlídači nevidí.
- Kustod (jen na čepici nebo zezadu), Kamera Oko (provázek nebo socha), Rytíř Rez (hne se, jen když se nedívám, provázek po něm sklouzne), Mumie (nejde porazit, jen zdržet).
- Levely: lasery, sypací desky, vitríny v pořadí, páteř dinosaura, váhy, útěk před mumií.
- Boss Faraon Ticho, 150 životů: nevidí, jen slyší. Hluk ho naláká pěstí na džbán, pak klesne hlava. Od druhé fáze vlny písku, ve třetí dvě pěsti.
- Odměny: yoyo Faraon a trofeje Zlatá maska, Sbírka masek, Knihovna svitků.
- Hudba D moll s egyptským půltónem, každý level vlastní tónina a nástroj.
- Testy: `testy/planovac.py '[10,11]'` najde průchod kterýmkoli levelem, `testy/ukazky_svety.py 0 21`, `testy/boss_robot.py 19 62`, `testy/hudba_levely.py slozka 2`.

## Svět 3: Hudba (29. 12., verze .29.6)

- Zdroj `zdroj/svet3.js`, společná tabulka světů a bossů `zdroj/svety.js` (`SVK`, `BOS`). Nový svět = zápis do `SKW`, `VOC`, `SKLAD`, `SVK`, `LVS`, `UK`, `PO`, `TR`, `SKLV`, `SKNE`, `SKPR`.
- Zákon světa: věci existují jen na dobu. Doba je `Q.dob` a drží se hudby, která opravdu zní (`testy/doba.py`).
- Levely: blikající plošiny, obří klavír s melodií (Ovčáci/Twinkle a Óda na radost, volná díla), tympány podle síly dopadu, kytarové struny, varhany, metronom, gramofon, kánon s ozvěnou, ticho.
- Falešná nota jde srazit jen, když svítí. Palička bije na dobu. Metronom jde jen zastavit.
- Dovednost Dupnutí po 5. levelu: ve vzduchu ovladač dolů, ukáže schované plošiny.
- Boss Dirigent Forte, 170 životů: přehraje rytmus na pěti bubnech, já ho zopakuju skoky, pak se zamotá a dá se švihat.
- Nástroje `hudba/nastroje2.json` z FluidR3 GM (CC BY 3.0), poděkování je v Nastavení.
- Odměna: yoyo Gramofon, trofeje Zlatá taktovka, Sbírka klíčů, Partitura.

## Svět 4: Galerie (29. 12., verze .29.7)

- Zdroj `zdroj/svet4.js`, tabulky v `zdroj/svety.js`.
- Zákon světa: yoyo nosí barvu (`Q.ba`, bity 1 červená, 2 žlutá, 4 modrá) a maluje po zemi. Dvě kaluže se smíchají, voda barvu smyje. Závěs a barevná plošina pustí jen svoji barvu.
- Levely: závěsy, bílé plátno na natření, míchání, zátiší podle předlohy, obrazy jako dveře, mizející tečky, sál ve tmě se svítícími cákanci, překlápěcí rámy, honička se zlodějem.
- Kaňku srazí jen její vlastní barva. Štětec jde srazit, když si na konci dráhy máčí štětiny. Zloděj potřebuje tři švihy.
- Dovednost Cákanec po 5. levelu: ve vzduchu ovladač dolů a Provázek, pod yoyem se namaluje plošina.
- Boss Mistr Falzifikát, 190 životů: zraní ho jen stejná barva. Od druhé fáze míchané barvy, ve třetí padělky. Louže po jeho cákanci má jeho barvu.
- Odměna: yoyo Paleta, trofeje Paleta mistrů, Kniha podpisů, Skicák.
- Pravidlo pro stavbu: před každou novou barvou, která se nemá smíchat, je voda. Po každém kontrolním bodě se dá potřebná barva získat znovu.

## Svět 5: Papírové město (29. 12., verze .29.8)

- Zdroj `zdroj/svet5.js`, tabulky v `zdroj/svety.js`.
- Zákon světa: papír se dá prořezat, přeložit a zmáčet.
- Levely: prořezávání stěn, mosty na nitkách, skládací kniha se záložkou (`Q.st5`), déšť, domek z karet, let na vlaštovce, stěny s dírou, létající jeřábi, útěk před skartovačkou.
- Nůžky jde srazit zavřené, razítko, když stojí po otisku, draka švihem.
- Dovednost Křídla po 5. levelu: ve vzduchu podržet Skok, vydrží 1,5 s.
- Boss Skartovačka, 200 životů: pás táhne do tlamy. Přestřižená sponka dojede do zubů a stroj se na pět vteřin zasekne.
- Odměna: yoyo Modrotisk, trofeje Papírový domek, Album známek, Plán města.

## Svět 6: Hodinová věž (29. 12., verze .29.9)

- Zdroj `zdroj/svet6.js`, tabulky v `zdroj/svety.js`.
- Zákon světa: čas se dá švihem vrátit, zpomalit a přidat.
- Levely: jízda na ručičce, ozubená kola, páka vrátí zbořený most, kyvadla, minulé já na desce (`duc`), kukaččí budky, přesypávání písku, stopky (`Q.zp6`), odpočet do dvanácti (`L.cs6`, `Q.od6`).
- Budík: první švih uspí, druhý srazí. Kyvadlo jde jen zastavit. Kukačka jde srazit venku z budky.
- Dovednost Návrat v čase po 5. levelu: po pádu Skok, vrátí na poslední pevné místo, dobíjí se 10 s.
- Boss Pan Půlnoc, 210 životů: trefuje se svítící hodina na ciferníku, ručička smetá, údery pouštějí vlny, po devíti vteřinách bez zásahu si vrátí 10 životů.
- Odměna: yoyo Orloj, trofeje Malý orloj, Věšák na klíčky, Hodinový strojek.

## Svět 7: Ledový sál (29. 12., verze .29.10)

- Zdroj `zdroj/svet7.js`, tabulky v `zdroj/svety.js`.
- Zákon světa: na ledu (`led`) yoyo zrychlí a špatně brzdí (`led7`, `ryc7` v hlavním kroku). Oheň (`Q.oh7`, 7 s) taví ledové stěny i kry pod yoyem.
- Levely: dlouhý skluz, oheň a led, rampouchy jako kameny ve vodě, tenký led, vánice, sněhová koule, kry viditelné jen v odrazu, lavina, vlny polární záře.
- Sněhulák hází koule, tučňák klouže, sova se snáší dolů.
- Dovednost Bruslení po 5. levelu: za jízdy ovladač šikmo dolů, vteřinu 1,62x rychleji, dobíjí se 4 s od použití.
- Boss Rampouch Král, 220 životů: rozjede se, přeskočit, narazí do zdi a je omráčený.
- Odměna: yoyo Vločka, trofeje Ledová koruna, Křišťálová váza, Police s těžítky.

## Svět 8: Neonová ulice (29. 12., verze .29.11)

- Zdroj `zdroj/svet8.js`, tabulky v `zdroj/svety.js`.
- Zákon světa: neonová trubice (`tub8`, `P.tr8`) yoyo chytí a veze jako kolej, skok ji pustí. Původní nápad s barvami zdí už má Galerie.
- Levely: trubice, na červenou stůj, střecha vlaku, výpadek proudu (plošiny jen při záblesku), taxíky, výboje v zemi, dron prostřelí zdi, zrychlovače, závod se Šviháčkem.
- Krysa bere trubičky místo srdíčka a po sražení je vrátí. Reklama přitahuje. Dron střílí kolmo dolů.
- Dovednost Blesk po 5. levelu: ve vzduchu nahoru a Provázek, vystřelí výš.
- Boss Vypínač, 220 životů: za světla ukáže jiskřící dlaždice, ve tmě jde zranit. Tma je `L.tm4` s `L.tm8`.
- Odměna: yoyo Neon, trofeje Hlavní vypínač, Sbírka blesků, Věž kazet.

## Svět 9: Džungle (29. 12., verze .29.12)

- Zdroj `zdroj/svet9.js`, tabulky v `zdroj/svety.js`.
- Zákon světa: po liánách se dostaneš všude, po zemi číhá všechno ostatní.
- Levely: houpání, krokodýlí záda, dlaždice s očima a šipky, střílející květy (`kvt`), klády proti proudu, mušky ve tmě, bahno, jízda na balvanu přes trny, příliv.
- Chameleon je skoro neviditelný, svítí mu oči. Dravou kytku jde srazit, jen když žvýká. Opice hází kokosy.
- Dovednost Liána kdekoli po 5. levelu: ve vzduchu nahoru a Provázek, dobíjí se 4 s.
- Boss Kamenný jaguár, 200 životů: zraní ho jen dopad z liány (`Q.zl9`) na drahokam, po zásahu je 3 s krytý.
- Odměna: yoyo Tygr, trofeje Chrám v dlani, Stojan na masky, Svitky s mapami.
- Plánovač teď hraje jen s dovednostmi, které hráč v tu chvíli opravdu má.

## Svět 10: Zrcadlová síň (29. 12., verze .29.13)

- Zdroj `zdroj/svet10.js`, tabulky v `zdroj/svety.js`.
- Zákon světa: ovládáš sebe i svůj odraz.
- Levely: odraz na desce, zmenšovací a zvětšovací zrcadla (`Q.vel`), temný odraz dvě vteřiny pozadu (`L.st10`), světelný paprsek a zrcátka (`paprz`), výměna míst, prohozené směry (`Q.ob9`), pravé a falešné zrcadlo, neviditelná skla, strážce jako schod.
- Rozbitou tvář trefit dvakrát do 2 s. Strážce se hýbe, jen když se na něj nedíváš, provázek mu nic neudělá. Diskokoule točí paprsky.
- Dovednost Můj dvojník po 5. levelu: na zemi dolů a Provázek, odraz 8 s počká, stejný pohyb k němu vrátí.
- Boss Dvojník, 200 životů: opakuje pohyby zrcadlově, naveď ho na růžovou dlaždici. Kamera při něm drží celou arénu (`BOS.dvo.stred`).
- Odměna: yoyo Zrcadlový tunel, trofeje Zrcadlo pravdy, Skleněná srdce, Toaletka.

## Dovednosti platí všude (29. 12., verze .29.14)

- Zdroj `zdroj/dovednosti.js`. Ve svém světě řídí dovednost jeho modul, v ostatních světech společná část `spolA`/`spolK`. V ukázkách a v Honičce ne.
- Když provázek míří na nepřítele, Cákanec, Blesk ani Liána se nespustí a švih zasáhne nepřítele.
- V Džungli je nahoru vždycky liána, blesk tam nejde.
- Ve zkušebně z levelu jsou ukázky všech naučených dovedností, řádek se posouvá prstem.
- Test: `testy/dovednosti_vsude.py`. Nový svět musí přidat svou dovednost i do `zdroj/dovednosti.js`.

## Rozpis světů (29. 12.)

- Plán dalších světů a stránka s rozpisem jsou v soukromém repozitáři `yoyo-rozpis`. Po každém novém světě: `nastroje/export2.py`, zákon do `zakony.json`, `postav.py`, nahrát repozitář i stránku v Claude.

## Svět 11: Strojovna (29. 12., verze .29.15)

- Zdroj `zdroj/svet11.js`, tabulky v `zdroj/svety.js`, věci v `L.wq`.
- Zákon světa: pára tě nese, dokud tlačí (`try`, s ventilem `v:[[skupina,stav]]`).
- Levely: pára, písty (vystřelí), ventily, setrvačník s mostem, potrubí s křižovatkami, vozík na kolejnici, tlak v yoyu (`Q.tk11`), matice na šroubu, vor řízený stáním.
- Lis dupne a vězí, zničí ho jen skok na hlavu. Šroubek jezdí pod zemí. Konvice prská dopředu.
- Dovednost Pára po 5. levelu (`parK`): v rozběhu ovladač šikmo nahoru a Skok, 5 yo vysoko, dobíjí se 4 s.
- Boss Kotel Barbar, 210 životů: zavřít švihem všechny tři ventily, přetlak mu vezme 24. Jeden občas zase otevře.
- Odměna: yoyo Soukolí, v obchodě Převodovka (`sw:11`), trofeje Parní lokomotiva, Sada píšťal, Police olejniček.
- Yoya připravená pro další světy mají v platformeru popisek podle svého světa (`zaSv`).

## Svět 12: Podmořský sál (29. 12., verze .29.16)

- Zdroj `zdroj/svet12.js`, věci v `L.wm`. Zákon světa: ve vodě plaveš, bublina je vzduch (`Q.vz12`, 15 s, doplní ho proud bublin nebo hladina).
- Levely: ponor, proudy, těžká perla na podstavec, špunt a hladina, medúzy (třetí v řadě vyhodí nejvýš), náklon lodi (`L.nk12`), víry, hejno k sasance, ponorka s torpédy.
- Krab se musí nejdřív převrátit švihem, úhoř vyráží z díry, fugu jde srazit, jen když je malá.
- Dovednost Bublina po 5. levelu (`bubK`): po posledním skoku ve vzduchu Skok ještě jednou, 2,5 s, dobíjí se 7 s.
- Boss Oliheň Primadona, 220 životů: skořápky s lasturami, správná jí vezme 32.
- Odměna: yoyo Perla, v obchodě Vlnobití (`sw:12`), trofeje Truhla z vraku, Zlaté mušle, Lahve se vzkazem.

## Pravidla od autorky (29. 12., 6:21 a 6:25), platí pro každý svět

- **Všechno je z daného světa:** pozadí, podlaha, plošiny, překážky, věc na chytání provázku, kontrolní body i ostny. Hudba má mít klaviaturu, paličky, smyčce, kytaru přes velkou propast a triangl místo kruhu. Tabulka `REK` v `zdroj/rekvizity.js`, hotový je zatím jen svět 12.
- **Žádný úkol nejde obejít.** Vysoké brány sahají až ke stropu (`zavSt`), k ostatním úkolům patří závora `zavR(x,Y,...věci)`, která se otevře až po splnění. Hotové jsou mosty na nitkách ve světě 5, zbytek se musí projít level po levelu.
- Liána mimo Džungli neobnovuje ostatní dovednosti, dřív se s ní dalo létat donekonečna.

## Kreslení zblízka, stopy v levelech, obchod podle dnešních světů (29. 12., verze .29.17)

- Zdroj `zdroj/stetce.js`. V editoru Vzhled, Kreslit je tlačítko Kreslit zblízka: yoyo přes celou obrazovku, dvěma prsty přiblížit a posunout, 21 štětců, krytí, opakování dokola, zrcadlení, guma, zpět a znovu.
- Nový tah má `t` (štětec) a body zhuštěné v textu `e`, staré tahy se kreslí jako dřív. Návrh se musí vejít do 80 kB (limit funkce `yoyo_navrh_uloz`), editor zastaví na 76 kB.
- Šířka, krytí a dokola jsou od .29.18 svislé posuvníky přímo na ploše (`DKP`), táhne se kdekoli po sloupci.
- Štětce skládají obrysy v rovině a z ní se maluje obrazovka i textura, proto je na yoyu přesně to, co je vidět.
- Stopy z obchodu se kreslí i v levelech a v Honičce (`P.tr9`, `P.ji9` v `nadScenou`). Zrcadla jsou na hlavní stránce a ve Zkušebně, text v obchodě to říká správně.
- Druhé yoyo světa (`sw`) se odemyká podle světa a dá se v editoru celé měnit. Zamčené zůstávají jen skutečné odměny za svět (`jeOdm`).
- Testy: `editor_zblizka.py`, `stopy.py`, `obchod_urovne.py`.

## Světy celé ze svého tématu, techniky, půlky zvlášť (29. 12., verze .29.19)

- **Scény** `zdroj/sceny.js`: každý svět je místo ve dvou vrstvách, které se posouvají s kamerou. Podlahy, plošiny, háčky, ostny, kontrolní body a závory jsou z daného světa (`zdroj/rekvizity.js`, `zdroj/kulisyveci.js`).
- **Úkoly nejde obejít:** `UKL` říká, čím se level hraje a jaká část se musí opravdu použít, jinak se neotevře závora. Silné překážky jsou pevné ze všech stran.
- **Let je kratší:** slabší druhý skok a pomalejší pohyb po něm, kratší vznášení, křídla tři čtvrtě vteřiny, bublina necelé dvě. V Honičce jsou propasti s háčky širší, než kam se dá doletět.
- **Techniky** `zdroj/techniky.js`, tabulka `TEC` (level: druh). Odraz od stěny (`sach`): vchod dole, nahoru skoky ze strany na stranu, ze stejné stěny podruhé ne. Splašená jízda (`spl`): zatřese se, vyrazí, na konci včas vyskočit. Útěk (`val`): něco velkého se valí za tebou až do díry. Ve světech 1 až 11, vždy dvě na svět, učí se v levelech 4, 7 a 22.
- **Materiál u stěny** `STN`: guma se odrazí nejvýš, ale rychle klouže, kámen drží, ale odrazí nejmíň. Je to vidět v obchodě pod Stěna.
- **Načítání** (.29.20): logo pod reflektorem, yoyo se kutálí zleva doprava a táhne za sebou světelnou linku, která ukazuje skutečná procenta přečtené hry. Má být distingované, bez pruhů a pestrých barev.
- **Půlky zvlášť:** v editoru Vzor a Kreslit volba Obě, Levá, Pravá. Data: `pr` = druhá půlka, `ps` = 1, když jsou hlavní pole pravá. Tvar a materiál jsou společné.
- Stavba: `zdroj/stavba/` jsou skripty, kterými verze vznikla z .29.18.
- Testy: `techniky.py`, `editor_pulky.py`, `brany.py`, `dolet.py`. Plánovač dohrál všechny levely kromě 5, 8, 57 a 94, tam končí na hlavolamu, který řešit neumí. Bossové poraženi robotem všichni.

## Honička přes všechny světy (29. 12., verze .29.21)

- Zdroj `zdroj/honicka.js`. Jeviště se losují z odemčených světů (`honSvet`), nikdy dvakrát za sebou, s jejich scénou, podlahou, nepřáteli a hudbou.
- Tabulka `HOV`: každý svět má co zpomalí na zemi (v Cukrárně med), jedno další zhoršení a jedno vlastní vylepšení. Turbo, magnet a štít jsou všude. Účinky a délky jsou v `HOE`. Nové zhoršení vystřídá předchozí, štít ho odrazí.
- Nahoře uprostřed jsou ikony toho, co působí, s ubývajícím prstencem a vteřinami (`honIko`). Zhoršení mají šestihran.
- Nové úseky: louže, horní cesta, ostrůvky, věc, které se vyhnout. Diamant ujíždí nejvýš o určitou rychlost, takže jde vydržet dlouho.
- Odměny za výdrž `HOM`: 400 yo 1 diamant až 12 000 yo 35 diamantů, dál každých 5 000 yo 40. Jednou za život balíček za 2 500, 6 000 a 15 000 yo (`HOB`).
- Od téhle verze se staví z hotové předchozí verze: `vloz.py` vymění zdroje mezi značkami. Testy `honicka.py`, `honicka_dlouha.py` (25 minut jízdy), `honicka_svety.py`.

## Jedna dovednost na skok, zkouška bez cizích dovedností (29. 12., verze .29.22)

- V jednom výskoku platí dvojitý skok a nejvýš jedna další dovednost (`vzS`, `vzK`, `Q.vz9`). Nová se dá použít až po dopadu, zachycení nebo odrazu od stěny. Test `dolet_vse.py`.
- Testovací režim dává jen dovednosti, které by hráč v daném levelu opravdu měl (`skUmi`).
- „Úplně od nuly“ maže i levely, trofeje a recepty plošinovky včetně testovacích (`odNuly`, test `od_nuly.py`). Vlastní yoya z editoru zůstávají.
- Opraven pád menu a dalších obrazovek pro hráče ve světě 2 a výš (`ZRC`, test `obrazovky_svety.py`).

## Cukrárna od základu (29. 12., verze .29.23, schváleno autorkou v 9:07)

Zásady pro každý level každého světa: jeden vlastní nápad, na který hráč přijde sám; aspoň dvě místa, kde musí zastavit a počkat; nepřítel, kterého nejde jen přejet; pralinka schovaná za pochopením nápadu. Hra řešení neprozradí, rada `RA1` se ukáže, až když si hráč otevře otazník a vrátí se. Až autorka Cukrárnu odsouhlasí, stejně se předělají i další světy.

- Zdroj `zdroj/svet1.js`: věci v `L.w1`, `svet1a` před pohybem, `svet1b` po něm, `kres1` kreslí. Levely se přepisují přes `lv1`, ukázky přes `uk1`.
- Polevy `P.gl`: 1 karamel (láká vosy), 2 máta, 3 med (lepí na stěnách a stropech). Drží 20 vteřin, kapky po obvodu ubývají, mléko ji smyje.
- Mravenec Kostka: když drží kostku nad hlavou, odrazíš se od ní a švih neplatí.
- 1 sušenka přes marmeládu a zásuvky, 2 kruh jako protiváha, 3 sklenice medu, 4 želé vrací podle výšky dopadu, 5 polevy na přeskáčku, 6 krabice pod lisem, 7 vosy do sklenice, 8 souflé, 9 šlehací mísa, 10 Velká Metla (130 životů: karamel, pak ze stropu, pak střídavě a s mlékem).
- Změna proti návrhu: karamel oplatky neprorazí a máta nechladí, obě polevy nesou jen po svém jezeře.
- Testy: `planovac.py` dohraje 1 až 9, `cukrarna_robot.py` kruhy a vosy, `metla_robot.py` boss, `prehraj.py` vypíše, kudy plánovač jel (hledání zkratek).

### Oprava podle prvního hraní autorky (.29.24)

- Robot bez omezení nestačí: hraje na čtvrtinu vteřiny přesně. Každý level se proto zkouší i s `CLOVEK=1` (o 7 % slabší skok, rozhodnutí jen třikrát za vteřinu), pralinky se `ZLATO=1` a `pralinky.py`, bonbony s `BONBONY=3` (vypíše, co zůstalo).
- Pralinka v levelu 1 visela výš, než se dalo vyskočit. Level 1 je mírnější: zásuvky blíž a déle otevřené, přes med bez tyčí.
- Z jedoucí sušenky a pásu se skáče i s jejich rychlostí (`P.nv1`), dřív ujely pod yoyem.
- Polevy vydrží déle (čokoláda 14 s, ostatní 20 s), souflé se tak rychle nespálí, zjednodušené druhé půlky levelů 3, 4, 8 a 9.

### Sklenice medu a hráč místo robota (.29.27)

- Přání autorky (11:11): místo čokolády med, zavařovací sklenice s víčkem, které se nejdřív omotá provázkem a odšroubuje. Všechno 100% krásné a nápady vymýšlet samostatně.
- `skm(x, …)`: provázek (`P.la.t==='vk'`) se namotá na víčko, odjížděním se odmotává a víčko se šroubuje (`skmK`), pak luskne a zůstane ležet jako schod. Uvnitř je med hustý a ven se leze po skle, tím se hráč sám naučí lepení.
- Yoyo se maluje přes 3D scénu, proto se věci, do kterých má padnout, malují ve 2D ve dvou vrstvách: `spod1` za yoyem, `vrch1` před ním.
- Obal `obal1` (med, karamel i máta), táhnoucí se vlákna `vlakno1`, stopy `stopy1`, mléko z kohoutku `mleko1`.
- **Hráč** `testy/hrac.py`: vidí hru o čtvrt vteřiny pozdě, mačká nepřesně, jde zamýšlenou cestou a každý level hraje mnohokrát. Vypíše, kolikrát došel a kde ztrácí srdce. Tohle je hlavní zkouška, plánovač jen hledá zkratky. `metla_robot.py` má stejné zpoždění.

### Sirupový bar, fondue a podlaha každého světa (.29.29)

- Přání autorky (11:38, 11:41): yoyo se neodráží tam, kde to nedává smysl, každý svět má na podlaze svůj původní jev, žlutý čtverec pod fontánami pryč, polevu spouští něco opravdu z cukrárny.
- **Sirupový bar** `pum(x,t)`: skleněné láhve MALINA, KARAMEL, MÁTA se štítkem, obrázkem a barvou. Skok na zlatou hlavičku ji zamáčkne, sirup teče 2,6 s a yoyo se namočí průjezdem. Malina je chyták (na polevách nedrží). Level 5 dvakrát, pokaždé v jiném pořadí.
- **Fontána na fondue** `fond2`, mezi ostrůvky **konvičky** `konv2`: kde se polevy střídají, jsou dvě, nakloní se jedna a před výměnou se zachvějí.
- Všechny věci v Cukrárně malované ve dvou vrstvách: želé (nejdřív se prohne, pak vystřelí), souflé, šlehací mísa, krabice, lis, vosí sklenice, mramorové zásuvky.
- **Podlahy** `zdroj/podlahy.js`: čokoláda koleje a prasklá tabulka, písek brázdy a znaky, struny osnovy a noty, tahy barev, tužka a pomačkaný papír, rysky ciferníku, rýhy po bruslení, svítící dlaždice, tráva a květy, vlny v zrcadle, rozžhavené koleje, plankton a bublinky. Zrcadlí jen Ledový sál a Zrcadlová síň (`ODR9`). Nový svět potřebuje vlastní jev.
- Zámek pohybu po odrazu od stěny se dřív někdy neuvolnil, opraveno v .29.28. `testy/opice.py` mačká zběsile a hledá zaseknutí.

### Cukrářské váhy, mravenčí rytíři, nová Metla (.29.30)

- Přání autorky (12:02): stopy na podlaze jen na pevné zemi. `podK` bere jen `P.na.g`, kreslení je oříznuté na obrys země, takže nic nevisí ve vzduchu ani na plošinách. Platí pro všechny světy.
- Přání autorky (12:05): v editoru je pozadí černé (`pozadi9`, `cer`), odznaky rarit větší a čísla světlejší.
- Level 2 = **cukrářské váhy** `vahy2`: rameno s kladkami, ciferník s ručičkou (výška misky a zbývající čas, pod třetinou zčervená a miska se chvěje), miska s krajkovou dečkou. Miska klesá pomaleji.
- **Mravenčí rytíř** `mrav2` a kostka cukru `kostka2`: hořká čokoláda, zlatá přilba s chocholem. Stejný mravenec nese i sušenku.
- **Velká Metla** `metla2`: chromové dráty, zlatá maska, koruna, oči podle fáze, karamel na drátech, vír. Kamera je v boji výš, aby byla vidět.

### Obchod: ikony schopností na kartě, skok na raritu (.29.31)

- Přání autorky (12:08, 12:10): na kartě yoya i provázku jsou pod cenou stejné drahokamy schopností jako v detailu (`skK9` je jediný zdroj, `skMini` je zmenší). Zamčené karty je neukazují.
- Klepnutí na raritu ukáže nadpis i celou první řadu. Karty jsou nižší, aby se vešly na 859 × 395 i 568 × 320.

### Oprava levelu 1, původní mravenec, obchod (.29.32)

- **Vzhled mravence se nemění** (12:14: "ten předtím byl dobrý"). Namalovaný rytíř z .30 zakryl sušenku na zádech, proto nešel level 1 projít. 2D malba se kreslí přes 3D, takže nová malba nesmí ležet přes 3D plošinu.
- Tester nevidí obraz. Po každé změně kreslení povinně `testy/film.py level [[x,y],…]` a snímky si projít očima.
- Marmeláda má vlastní text i ukázku (`mar`), v ukázce levelu 1 přibyla marmeláda a jízda na sušence. "Ukázat, jak na to" u karamelu vede na polevy.
- Obchod (12:17): ikony schopností nad yoyem, karty skoro čtvercové. Na telefonu na výšku se hra otáčí, proto v CSS nikdy `vh`. Zkoušet i 395 × 859.

### Kontrola očima (.29.33)

- Levely 1 až 10 prošlé snímky přes `testy/film.py`, plošiny a cesta jsou všude vidět. Ciferník vah je níž, aby nelezl pod srdíčka.

### Bez otisků po dopadu (.29.34)

- Autorka (12:37): otlačení po dopadu není hezké a nedává smysl. Na zemi po dopadu nezůstává nic; jen v některých světech se hned rozplyne prach, nota, světlo, lístky nebo vlnky (`PDO`). Útržky kolejí kratší než 1,2 se nekreslí, linky jsou bez švů.

### Bonbony, na které se nedalo dosáhnout (.29.35)

- Level 3: dva bonbony pod vyšším stropem visely mimo dosah menšího yoya (12:40), jsou výš. `testy/bonbony_vse.py` vypíše bonbony, které hráč nikdy nesebral (zkoušet s nejmenším dosahem, start), `testy/bonbon_dosah.py` u nich ověří, že k nim vede cesta. Pouštět u každého nového levelu.

### Želé je opravdové těleso (.29.36)

- Autorka (12:43): želé nefunguje. Dalo se do něj zajet zboku, yoyo na něm stálo a želé blikalo. Teď ho řeší `zelK`: kopečkový vršek (`zelY`) vždycky odrazí, bok je pružná stěna, barva po velkém odrazu plynule zbledne (`zelB`).
- Tester želé dřív jen projel. `testy/zele_strkac.py` do něj naráží, tlačí a nechává na něm stát, `testy/strkac.py` totéž zkusí s každou věcí v Cukrárně a vyfotí to. **Pouštět u každé nové věci a snímky si prohlédnout.**

### Sršni zůstanou v medu, tester na všechno (.29.37)

- Autorka (12:52): chycené sršně mají ve sklenici zůstat. Teď se přilepí do medu na dně, sklenice se znovu otevře pro další a po poslední se zavře a odjede. Když je prázdná, hra řekne proč.
- Provázek chytí víčko i tehdy, když ho držím už při dojezdu.
- **PRAVIDLO od autorky (12:53): testovat všechny rekvizity ve všech světech, vším možným způsobem, ne jen správně. I u každé nové věci.** `bash testy/vse.sh` před každým nahráním: `rekvizity.py` (každý druh věci v každém levelu, 9 způsobů zacházení, hlídá zaseknutí, yoyo uvnitř věci, blikání, odmrštění, pády), `strkac.py svět` (snímky nárazů, prohlédnout očima), hráč s pomalým i rychlým yoyem, boss, ukázky, dotyk, Honička.
- Stav světů: **od základu předělaná je jen Cukrárna.** Další na řadě je Muzeum, pak postupně 3 až 12, stejným způsobem (vlastní nápad v každém levelu, malované věci, tester).

## 2026.12.29.38: Muzeum od základu, první tři levely

- Level 11 Stíny: lampa na kolejích zvětšuje stín pyramidy, po stínu se šplhá. Zavěšená lampa houpe stín lodi, třetí lampa natahuje most.
- Level 13 Usměj se!: fotoaparát tě vyfotí. Fotka na zemi je závaží na kamennou desku (a kustod na ni zírá), fotka ze skoku je schod.
- Level 17 Zbrojnice: rytíř jde za tebou, když se nedíváš. Pohledem ho zastavíš na kamenné desce, tam zůstane a neublíží.
- Každý má tři pralinky, ukázky, nápovědu u otazníku. Testovací hráč umí celé levely, i jízdu a šachtu na konci.
- Texty Magnetu a Zlata platí ve všech světech.
- Zbývá: 12 lasery v prachu, 14 písek, 15 váza ze střepů, 16 kostra, 18 skarab, 19 mumie, 20 Faraon.

## 2026.12.29.39: Velká Metla je férovější

- Na začátku druhé i třetí části dostaneš srdíčko. Metla má 110 životů místo 130.
- V poslední části hází dvě kuličky šlehačky místo tří, pomaleji, na zem, a kroužek ukáže, kam dopadnou. Mléko ze stropu tu už není.
- Šipka ukazuje, kam jít: do karamelu, do medu, nebo kam skočit. Texty říkají přesně, co dělat.

## 2026.12.29.40: Muzeum, další čtyři levely od základu

- Level 12 Neviditelný strážce: paprsky nejsou vidět, ukáže je prach z urny. Zrcadlo dotlačené pod zlatý paprsek otevře mříž odrazem.
- Level 14 Tekoucí písek: švih do zátky nasype dunu, ta tě vyveze nahoru a pomalu ubývá. Pískem jde zasypat i kustoda.
- Level 15 Rozbitá váza: střepy se nosí po jednom, na podstavci svítí obrys toho, který patří na řadu.
- Level 16 Kostra se probouzí: dones jí chybějící kost, ožije a veze tě na hlavě. Provázek je otěž, držíš a hlava stoupá.
- Zbývá: 18 skarab, 19 mumie, 20 Faraon.

## 2026.12.29.41: Muzeum celé od základu

- Level 18 Skarabova koule: na kouli běžíš obráceně, doleva jede doprava. Převeze tě přes tekutý písek, smete hlídače a v jamce otevře mříž.
- Level 19 Mumie na nitce: každý švih odmotá kus obvazu, ten se napne jako most nebo schody a mumie je menší.
- Level 20 Faraon Ticho: 110 životů, od druhé části se na hlavu skáče z jeho pěsti. Šipka ukazuje, kam jít, na začátku každé části dostaneš srdíčko. Před ním se skládá malá váza.
- Celé Muzeum (11 až 20) je hotové. Dál Honička.

## 2026.12.29.42: Honička předělaná

- Světy na sebe navazují branou se zlatým rámem: starý svět odjíždí doleva, nový vjíždí zprava, nic se nezastaví. Platí i pro stejný svět dvakrát po sobě.
- 23 druhů úseků v zamíchaném balíčku, žádný se neopakuje, dokud nepřijdou ostatní dostupné. Nové: kopečky, plošiny, věž s pružinou, slalom, lávky, dlouhý seskok, falešná cesta, sladká vlna.
- Každý svět má dvě vlastní vylepšení a dvě zhoršení. Nová: duch, vítr v zádech, vznášení, protivítr, bez druhého skoku, utíkající věci.
- Sbírané věci jsou 3D předměty ze světa, 50 modelů. Zlatý kruh pomáhá, trnitý škodí. Ikona je jen nahoře.
- Svět se staví po kouscích za jízdy, ať přechod netrhne.

## 2026.12.29.43: Hudba od základu, první čtyři levely

- Level 21 Ladění: skákáním na měch se vysouvá snižec obřího pozounu. Když trefíš tón z notové osnovy, zůstane jako most.
- Level 22 Obří klavír: akordy, klávesy musí být dole naráz. Jednu podrží klavírní stolička, na druhou se postavíš.
- Level 23 Bicí: počet švihů do šlapky určí sílu, tečky ukážou dráhu a buben tě vystřelí.
- Level 24 Obří struna: stojatá vlna. V uzlu stojíš, kmitna tě vyhodí nahoru.
- Zbývá: 25 varhany, 26 metronom, 27 gramofon, 28 kánon, 29 ticho, 30 Dirigent.

## 2026.12.29.44: Hudba 25 až 30, celý svět od základu
- **25 Varhany:** registr (`vrhN`) přepíná jen píšťaly na svém plánku, foukat začnou až všechny naráz. Jeden hod přepne vždy jen nejbližší registr, i když má provázek odraz.
- **26 Metronom:** švih mění tempo celého sálu (`Q.tp9`: Largo, Andante, Presto). Mříže chtějí tempo z cedule, píst v Prestu vystřelí až na zeď vysokou 11,4.
- **27 Gramofon:** běh doleva po desce přetočí čas a rozbitý most se na pár vteřin složí.
- **28 Kánon:** magnetofon nahraje jízdu, ozvěna pak drží desku, otevře mříž nebo udrží výtah. Výtah jede, jen dokud na desce někdo stojí, bez ozvěny se nahoru nedá dostat.
- **29 Ticho:** plošiny i zvonky ukáže jen zvuk ze švihu a z dopadu.
- **30 Dirigent Forte:** 110 životů, šipka na další buben po chybě nebo váhání.
- Vysoké zdi v Hudbě sahají až dolů a mají dřevěné kazety. Zdroj `zdroj/svet3p.js`, ukázky 26 až 31, programy hráče `LV[24]` až `LV[28]`.

## 2026.12.29.45: spouštění k roztočené Metle
- Hráčka: „boss v cukrárně bere srdíčka, když jsem nalepená na stropě a spouštím se za ním“. Příčina: dráty měly zásah v celé šířce i výšce, koruna platila jen při rychlém pádu a po ráně na ni 2,4 s bolelo sáhnout.
- Teď: korunu trefí i pomalé spuštění a spuštění na provázku, po čerstvé ráně jen odpruží, po drátech yoyo ze vzduchu sklouzne bez ztráty. Srdíčko bere, jen když yoyo stojí na zemi a Metla do něj najede (0,9 s po dopadu nic), a padající Metla nebere, když je yoyo na stropě.
- Zkouška `testy/metla_spust.py`: 306 spuštění, dřív vzalo srdíčko 138, zbývající jsou jen případy, kdy yoyo po dopadu stojí a neuhne.

## 2026.12.29.46: Galerie od základu, levely 31 až 34
- Zdroj `zdroj/svet4n.js`. **31 Vernisáž:** obří tuba, každý tvrdý dopad vytlačí 1,5 sloupu barvy, nejvýš 8, barva se chytí na yoyo a dvě tuby se smíchají. **32 Čerstvá barva:** celé modré plátno pruží, celé červené rozjede na rychlost 19. **33 Míchání:** kapky z trubek do rytmu, voda smyje barvu i plošinu. **34 Zátiší:** mramorový blok z kostek 1,6, jeden hod jedna kostka, horní spadnou, zlaté drží, zvonek přiveze nový kámen.
- Barva se u vlajky uloží (`Q.bv`) a po pádu vrátí. Závěs jde zprava vždycky odhrnout, takže se nedá zaseknout bez barvy.
- Vlajka se chytí i při doskoku až 16 dílků za ní, ve všech světech.
- Nejslabší yoyo dvojskočí jen 4,6 vysoko, nejsilnější 7,4: schody mít do 4, zdi nad 7,4.
- Metronom (26): poslední nota nahrazená srdíčkem.

## 2026.12.29.47: Galerie 35 až 40, celý svět od základu
- Zdroj `zdroj/svet4p.js`. **35 Obrazy jako dveře:** obraz vyplivne yoyo stejnou rychlostí, jakou do něj spadlo, výhybka přepíná, kam vede. **36 Jedním tahem:** dráha skoku tuhne v čáru, drží 14 s, nejvýš čtyři. **37 Černobílý sál:** každý skok i dvojitý prohodí černé a bílé plošiny. **38 Triptych:** švih otočí obraz o čtvrt, cesta drží, jen kam zleva navazuje, mříž chce celou. **39 Zloděj:** schovává se v portrétech, pravý se otáčí, třese se, nebo mu koukají boty. **40 Mistr Falzifikát:** 110 životů, pomalejší cákance, šipka ukazuje kaluž, kterou zrovna potřebuješ.
- Provázky s obloukem (bič) trefí jen cíle nad yoyem: cíl na šikmé cestě dávat aspoň 1,1 nad ni.
- `mu2v` (šipky bossů) se kreslí i v levelech bez věcí v `L.m2`.

## 2026.12.29.48: Papírové město od základu, levely 41 až 45
- Zdroj `zdroj/svet5n.js`. **41 První střih:** papírová věž se přelomí tam, kde ji provázek přestřihne, nízký střih = dlouhý most, vysoký = kratší, ale vede výš, švih do pahýlu ji složí znovu. **42 Na nitkách:** protiváhy vyvezou a vymrští plošinu, košík jede po nitce. **43 Skládací kniha:** stránka se obrátí jen po tvrdém dopadu a vynese podle vzdálenosti od hřbetu. **44 Papír a déšť:** kapka spustí déšť, voda zvedá loďku, ta se po 13 s rozmočí; bez vody odpluje zpátky pod kapku, takže se nedá uváznout. **45 Domek z karet:** vějíř vyskakuje v rytmu a mizí.
- Plošina, na kterou se má najet ze země, musí mít výšku nejvýš .02.
- V `L.m2` nikdy nepoužívat vlastnost `t` na čas, je to druh věci (čas je `tt`).
- Robot hráč umí levely 41 až 45, tři yoya, rekvizity 78 věcí bez nálezu, ukázky 0 až 48 v pořádku.

## 2026.12.29.49: Papírové město 46 až 50, celý svět od základu
- Zdroj `zdroj/svet5p.js`. **46 Let na vlaštovce:** dolů zrychlí, nahoru zpomalí, zlatá obruč ji rozjede, přes domy a pod mraky. **47 Vystřihovánky:** vystřižené okýnko spadne jako schod a zbude po něm díra, okýnka vedle díry už stříhat nejde; pod moc vysokou hromádkou přijede nový arch, z kapsy za archem se dá vždycky ven. **48 Origami:** švih přeskládá papír na jeřába (nahoru), žábu (po špendlících) a harmoniku (most), i za jízdy. **49 Útěk:** shozený šanon skartovačku na dvě vteřiny zdrží. **50 Skartovačka:** 110 životů, šipka ukazuje sponku, kterou švihnout.
- Po návratu k vlajce se věci na jízdu vrátí na začátek (`P.zp5`), skartovačka čeká, až se yoyo rozjede.
- Nůžky a razítka na vyvýšené zemi stojí nahoře (`w.yb`), dřív byly schované v zemi.
- Stěna z dílků pod sebou musí být jedna pevná věc (`arcP`), jinak se yoyo zachytí o spáru.
- Každá změna starší věci znamená znovu `rekvizity.py` na celý svět: odhalila pád programu v levelu 42.

## 2026.12.29.50: Hodinová věž od základu, levely 51 až 55
- Zdroj `zdroj/svet6n.js`. **51 Jízda na ručičce:** korunky posouvají ručičky obřích hodin, vodorovná je most, na dvojce rampa nahoru. **52 Natáhni strojek:** běh na kole natáhne pero, to chvíli pohání vrata, výtah nebo vozík. **53 Čas jde s tebou:** hodiny jdou, jen když se yoyo hýbe (`L.st6`, `Q.st6`), nuluje se v `postav`. **54 Odbij správnou hodinu:** kolik úderů, tolikátá budka vyjede, venku zůstanou dvě. **55 Já a včerejší já:** minulé já opakuje poslední čtyři vteřiny, drží desku a dá se na něj vyskočit.
- Svět 6 má napojené `L.m2` a po návratu k vlajce začínají stroje znovu (`P.zp6`).
- Terče na počítání (korunka, zvon) berou nejvýš jeden zásah za půl vteřiny, odrazové provázky by jinak daly dva.
- Vysoké zdi věže jsou domalované až dolů, budík stojí i na vyvýšené zemi.
- Robot hráč umí levely 51 až 55 (`mj6`, `cas6x`, `zaz6` a další), tři yoya, rekvizity 78 věcí bez nálezu, ukázky 0 až 65 v pořádku.

## 2026.12.29.51: Hodinová věž 55 až 60, celý svět od základu
- Zdroj `zdroj/svet6p.js`. **55 Písek v komorách:** jeden písek se přesypává tam, kde yoyo je, a vyveze ho. **56 Strom času:** hodinky přidají stromu roky, semínko, stromek, strom na šplhání, padlý kmen jako most. **57 Průvod orloje:** jízda na hlavách figur, král veze, trubač u praporku vyhodí, kostlivec se rozsype. **58 Rozhoupej kyvadlo:** zabírat ve směru pohybu, vystřelí přes propast nebo prorazí zeď. **59 Čas jsou peníze:** vrata a mosty se kupují za vteřiny. **60 Pan Půlnoc:** 110 životů, šipka na svítící hodinu, vrací si jen 5 životů po dvanácti vteřinách.
- Původní nový level 55 (minulé já) nahrazený, ozvěna už je v Hudbě (`lop`). **Před vymýšlením levelu projít seznam níž.**
- Věci, které se počítají, přepíná jen vlastní švih (`sv6()`), ne schopnosti yoya, co míří samy.
- **Použité principy, neopakovat:** ozvěna jízdy (Hudba), přetáčení deskou (Hudba), metronom, ticho, varhany, obrazy jako dveře, čára za yoyem, černá a bílá, triptych, zloděj v portrétech, papírová věž, protiváha, košík, stránka, loďka v dešti, vějíř karet, vlaštovka, vystřihovánky, origami, útěk se šanony, ručičky hodin, strojek na pero, čas podle pohybu, zvon a budky, písek, strom času, průvod, houpání kyvadla, nákup za čas.

## 2026.12.29.52: Ledový sál 61 až 65 od základu
- Zdroj `zdroj/svet7n.js`. **61 Gejzír:** voda stoupá a klesá, švih do vločky ji zmrazí v té výšce, ve které zrovna je. **62 Curling:** kámen do kruhů, zblízka silná rána, zdálky jemná, jízda před kamenem zametá, prasklinu přejede jen rychlý kámen. **63 Zmrzlý provázek:** švih do krystalu a provázek zmrzne v lávku od yoya přes krystal, sklon dává místo švihu. **64 Vratká kra:** plavba s vyvažováním, přisedá tuleň. **65 Nevzbuď medvěda:** hluk jízdy, dopadů a švihu, střepy křupou, závěj tlumí.
- Dlouhé provázky berou vždy nejbližší vločku ve směru švihu. Kra se u břehu ukotví a kdo sjede z hrany, opravdu spadne.
- Zkoušky: tři yoya dojedou všech pět levelů, všechny věci světa 7 všemi způsoby bez nálezu, ukázky, obrazovky a opice bez chyb.
- **Další použité principy, neopakovat:** gejzír, curling, zmrzlý provázek jako lávka, vratká kra, spící medvěd.

## 2026.12.29.53: výsledková karta po bossovi
- Karta s odměnami je širší, nadpis má vedle sebe pralinky, odměny jsou ve sloupcích, pozadí je skoro neprůhledné. Když by se nevešla, sama se zmenší (`konVejde`). Zdroj `zdroj/stavba/pKon.py`, zkouška `testy/karta_vysledek.py`.

## 2026.12.29.54: Ledový sál 66 až 70, celý svět od základu
- Zdroj `zdroj/svet7p.js`. **66 Obalené yoyo:** v hlubokém sněhu se yoyo obalí, velká koule prorazí led a propadne se tenkým ledem, ale nevyskočí vysoko, švih sníh sklepe. **67 Rolba:** jede podle náklonu, drtí krápníky, nabírá závěje a vysype z nich schody. **68 Za mamutem:** vánicí se dá projít jen v jeho závětří, mamut čeká. **69 Sněžítko:** zatřesením vyletí velké vločky a pomalu klesají, skáče se po nich.
- **70 Rampouch Král** má 110 životů místo 220 a nový způsob boje: švihem ho poslat po ledu do svítícího krystalu (24). U zhasnutého krystalu rány neberou. Šipka ukazuje, kam se postavit, na začátku každé části srdíčko.
- Pozor: `ck(x)` bere jen souřadnice x, každé číslo je další vlajka. `dyn` přepisuje vlastnost `x0`. `B.kl` patří Metle.
- Zkoušky: tři yoya dojedou celý svět, všechny věci všemi způsoby bez nálezu, ukázky, obrazovky a opice bez chyb.
- **Další použité principy, neopakovat:** nabalování sněhu na yoyo, vozidlo podle náklonu, vysypané schody, pohyblivé závětří, zatřesené sněžítko, boss na skluzu do krystalu.

## 2026.12.29.55: Neonová ulice 71 až 75 od základu
- Zdroj `zdroj/svet8n.js`. **71 Rozcestí trubic:** za jízdy se ovladačem vybírá větev, která svítí. **72 Rozsviť nápis:** písmeno se dopadem rozsvítí, dalším zhasne, vrata pustí jen celý nápis. **73 Výherní automat:** kleště visí kousek před yoyem, švih chytí krabici a dalším švihem ji pustí, ze složených krabic jsou schody, deska chce váhu. **74 Ekvalizér:** tvrdý dopad pošle vlnu, předběhnout ji a nechat se u zdi vynést. **75 Chyť si taxík:** zavěsit se pod letící taxík, ovladačem se přitahovat a spouštět.
- Dopad na desku i při okamžitém odrazu hlásí `dop8(w)`. Dupnutí se nespustí na trubici (`P.tr8`) ani pod taxíkem (`P.tx8`).
- Zkoušky: tři yoya dojedou všech pět levelů, všechny věci světa 8 všemi způsoby bez nálezu, ukázky, obrazovky a opice bez chyb.
- **Další použité principy, neopakovat:** rozcestí kolejí, rozsvěcování nápisu dopadem, jeřáb s krabicemi a deska na váhu, vlna v ekvalizéru, závěs pod vozidlem.

## 2026.12.29.56: Neonová ulice 76 až 80, celý svět od základu
- Zdroj `zdroj/svet8p.js`. **76 Plus a minus:** švih přepíná náboj yoya, stejná deska ho odpuzuje do výšky, opačná drží, stropní kolej drží jen opačný náboj. **77 Pinball:** páčka vystřelí tím výš, čím blíž ke špičce se skočí, nárazníky, tři terče otevřou vrata. **78 Prodlužovačka:** zástrčka se táhne za yoyem, v zásuvce pohání most, vrata nebo větrák, kabel má délku. **79 Figuríny:** hýbou se, jen když se na ně yoyo nedívá, jsou z nich schody a závaží na desku.
- **80 Vypínač** má 110 životů místo 220 a nový způsob boje: švihem rozsvítit všechny lampy naráz, zkrat ubere 24. Vypínač je chodí zhasínat, ve třetí části jsou lampy čtyři. Šipka ukazuje nejbližší zhasnutou.
- Oprava pro celou hru: kdo drží Skok už při dopadu, má po odrazu zase i dvojitý skok.
- Zkoušky: tři yoya dojedou celý svět, všechny věci všemi způsoby bez nálezu, ukázky, obrazovky a opice bez chyb.
- **Další použité principy, neopakovat:** náboj plus a minus, pinballové páčky a nárazníky, terče na dotyk, kabel se zástrčkou, figuríny podle pohledu, boss přetížený světly.

## 2026.12.29.57: Neonová ulice, poslední nápis v levelu 72
- Písmena posledního nápisu jsou blíž u sebe, nejslabší yoyo je přeskočí s rezervou.

## 2026.12.29.58: Džungle od základu, levely 81 až 85
- 81 Kokosové palmy: opice hází tam, kde stojí yoyo. Kokos v hlíně vyroste v palmu, další ji zvedne o patro, nakonec i na voru.
- 82 Na zádech anakondy: had leze přes rokli, trny se přeskakují, místy se noří do vody.
- 83 Žabí jazyk: moucha na provázku, žába ji chytí a přitáhne i yoyo. Červená žába je past, prochází se, když spí.
- 84 Pavučina: jízda všemi směry, díry, pavouk běží za chvěním a švihem se dá odlákat.
- 85 Padající velikáni: váhou v koruně se strom překlopí, spadne jako most nebo vyrazí vrata, některé kmeny se potopí.
- Zdroj zdroj/svet9n.js, roboti a zkoušky rozšířené na 81 až 85.
- **Další použité principy, neopakovat:** nalákané kokosy a rostoucí palmy, jízda na hadovi, přitažení jazykem, pavučina všemi směry a odlákání chvěním, překlopení stromu vahou.

## 2026.12.29.59: Džungle hotová, levely 86 až 90
- 86 Mušky a poupata: ve tmě se švihem posílají mušky na poupě, rozsvícené se otevře a nese.
- 87 Voda po listech: překlápění listů vede vodu do studny, leknín v ní stoupá. Na konci šachta.
- 88 Kamenné oči: pyl dá yoyu barvu, když hlava kouká, schovává se před květy stejné barvy.
- 89 Tukaní vejce: vejce praskne tvrdým dopadem, na mechu ne. Tukanka pak přenese přes rokli.
- 90 Kamenný jaguár: 110 životů, skáče po provázku. Švihem se navnadí na dlaždici a kámen nad ní mu ubere 24.
- Opravené texty částí u Vypínače, Rampouch Krále a jaguára, aby seděly na nové souboje. Důvod prohry otevírá správnou ukázku i u novinek Džungle.
- Listy, mušky a návnada se řídí směrem ovladače (zam9), aby fungovaly i s provázky, které si cíl hledají samy.
- Zdroj zdroj/svet9p.js, roboti 81 až 89.
- **Další použité principy, neopakovat:** posílání světla na poupata, voda po překlápěcích listech, schování v barvě před pohledem, křehké vejce, let s tukanem, boss navnaděný provázkem pod kámen.

## 2026.12.29.60: Zrcadlová síň od základu, levely 91 až 95, a přehledná obrazovka před levelem
- Obrazovka před levelem: název a úkol levelu, srdíčka jako obrázky, vlevo tři řádky výbavy, vpravo koho hráč potká. Vejde se na všech velikostech, hlídá testy/pred_levelem.py (všechny levely, oba jazyky, všechna yoya a provázky).
- Seznam nepřátel byl u 35 levelů jiný než skutečnost, teď se bere z levelů (testy/kdo_v_levelu.py zapisuje zdroj/stavba/kdo.json, po každé změně levelů pustit a postavit znovu). Levely 34 a 38 měly obrazovku rozbitou.
- 91 Zastavený výbuch, 92 Překlop svět, 93 Jen v odrazu, 94 Rozladěný odraz, 95 Najdi rozdíl. Zdroj zdroj/svet10n.js, roboti 90 až 94.
- **Další použité principy, neopakovat:** zastavené střepy, překlápění kolem osy, cesta viditelná jen v zrcadle na stropě, odraz zaražený o blok, hledání rozdílu v nekonečném sále.

## 2026.12.29.61: dlouhá jména na nejmenších mobilech
- Obrazovka před levelem: i nejdelší jména yoyí a provázků zůstanou na jednom řádku.

## 2026.12.29.62: chybějící angličtina
- Šest věcí z Cukrárny (tři yoya, tři provázky) mělo v angličtině české jméno nebo popis. Zkouška pred_levelem.py: 0 chyb.

## 2026.12.29.63: Zrcadlová síň hotová, levely 96 až 100

- Level 96 Za zrcadlem: dva pruhy, před sklem a za sklem. Švihem do zrcadla se přechází mezi nimi, vepředu platí jen růžové věci, vzadu modré.
- Level 97 Diskotéka: světla od zrcadlové koule nesou, ale jedou proti hráči. Švih do koule je otočí.
- Level 98 Slož obraz: dílky se otáčejí švihem, správně složený obraz otevře cestu.
- Level 99 Souměrnost: bedna na jedné straně osy má dvojče na druhé. Co posuneš tady, posune se zrcadlově i tam, přes propast vede cesta jen po odrazech.
- Level 100 Dvojník (110 životů): střílí, švihem se zrcadlo otočí lesklou stranou k němu a vlastní střela mu vezme 24. Zrcadlo pak chvíli není použitelné. Druhá část má dvojitou střelu, ve třetí mění strany.
- Testovací hráč umí všech pět levelů, rekvizity 95 až 99 zkoušené oběma yoyi bez nálezu.
- **Další použité principy, neopakovat:** dva pruhy za sklem, plošinky ze světel koule, skládání obrazu otáčením, souměrné bedny, boss zasažený vlastní střelou.
- Od základu předělané: světy 1 až 10. Zbývá 11 Strojovna a 12 Podmořský sál.

## 2026.12.29.64: Strojovna od základu, levely 101 až 105

- Level 101 Řemen: švihem se yoyo napojí na kolo a je motorem. Ovladač do strany vysouvá most, zvedá výtah, řídí vozík mezi lisy. Jednou táhne řemen dvě věci proti sobě a hledá se střed.
- Level 102 Slévárna: prázdná forma nenese. Švih do pánve nalije kov do formy, která jede pod ní, po vychladnutí se na odlitku jede.
- Level 103 Pod lisem: lis udělá z yoya placku. Projede škvírou, pára ji unese, ve vzduchu plachtí. Zelená tryska ji nafoukne.
- Level 104 Regulátor: čím rychleji se točí, tím výš a dál jsou misky. Zpomalováním vezou ke středu.
- Level 105 Děrný štítek: šipkami se naprogramuje plošina. Každý hlavolam má řešení ověřené výpočtem, ve třetím jsou dvě šipky zrezlé.
- Na nízkou plošinu se vjede ze země bez skoku (`vjed`).
- Bedny v levelu 99 jsou z broušeného skla.
- **Další použité principy, neopakovat:** yoyo jako motor na řemeni, lití kovu do jedoucích forem, placka a plachtění, odstředivé misky, naprogramovaná plošina.
- Zbývá: 106 až 110 a nový souboj s Kotlem Barbarem.

## 2026.12.29.65: Strojovna hotová, levely 106 až 110

- Level 106 Soukolí: švih do středu kolo připojí a vyklopí sedačky. Sousední kola se točí proti sobě, přesedá se tam, kde se potkají.
- Level 107 Vlak: rozjede se s hráčem, píšťala na lokomotivě zvedá závory, pytle se přeskakují, v tunelu se musí být dole na vagónu. Po pádu vlak čeká ve stanici.
- Level 108 Čtyři kapky: z louže čtyři kapky oleje, skok jednu setřese, zrezlý kloub jednu spotřebuje. Výtah, mosty a vrata na táhlech.
- Level 109 Spojené písty: píst pod hráčem klesá a zvedá ostatní, kohout je zastaví. Nejvyšší poloha je omezená tak, aby z každého stavu vedla cesta dál.
- Level 110 Kotel Barbar (110 životů): pět plátů, na každém šroub. Švihem se yoyo napojí a ovladačem ho vytočí po směru šipek, každý šroub bere 22. Uhlíky, od druhé části vlny páry, u posledního šroubu dva uhlíky naráz.
- **Další použité principy, neopakovat:** přesedání mezi protiběžnými koly, jízda vlakem s píšťalou, skoky za kapky, spojené písty, rozšroubování bosse.
- Od základu předělané: světy 1 až 11. Zbývá 12 Podmořský sál.

## 2026.12.29.66: Podmořský sál od základu, levely 111 až 115

- Level 111 Jeden nádech: švihem do vaku se vydechne kus vzduchu, plný vak zvedne vrata. Některé vaky uchází. Vzduch se doplňuje v bublinách.
- Level 112 Měsíční příliv: voda se vzdouvá pod měsícem. Švih do měsíce z vrcholu vlny ho pošle dál a kopec vody přenese hráče přes skálu. Když vlna uteče, měsíc se vrátí.
- Level 113 Mina na provázku: švih minu uváže, plave za hráčem, další švih ji hodí. Na závalu vybuchne, umí odpálit i sousední minu. Nová se vrací na stejné místo.
- Level 114 Velryba: veze hráče na zádech, švihem do ploutve se ponoří a vynoří. Kotvy shora, skaliska zdola, na konci hráče vyfoukne na útes. Když spadne, velryba počká.
- Level 115 V síti: síť se zavře a jede nahoru, je potřeba přeříznout všechny uzly.
- Hladina může být zakřivená (`hlaM`), dosah švihu u věcí v `m12` určuje `dos` (jméno `r9` patří nápovědě).
- **Další použité principy, neopakovat:** vlastní vzduch jako platidlo, kopec vody pod měsícem, tažení miny, velryba s řízenou hloubkou, uzly ve stoupající síti.

## 2026.12.29.67: Podmořský sál hotový, levely 116 až 120. Všech 12 světů je od základu

- Level 116 V bublině: zéva vydechuje velké bubliny. Bublina nese hráče i proti proudu, pomalu se zmenšuje, švihem nebo o ježka praskne.
- Level 117 Na háčku: kdo se chytí, toho rybář navíjí nahoru. Pustit se musí před červenou značkou. Háček má vlastní model.
- Level 118 Poklad v písku: čím blíž je poklad, tím rychleji yoyo pulzuje, švih u dna kope. Poklad pulzuje zlatě, stará bota oranžově. Místa jsou pokaždé jiná.
- Level 119 Živá zásuvka: úhoř míří do výšky hráče. Výboj do elektrody otevře bránu.
- Level 120 Oliheň Primadona: 110 života. Levé chapadlo vylákat doprava, pravé doleva, zauzlí se a dostane 22. Od druhé části inkoustové kaňky. Vzhled zůstal.
- **Další použité principy, neopakovat:** let v bublině proti proudu, háček s navíjením, hledání pokladu podle pulzování, úhoř zapínající elektrody, zauzlování chapadel.

## 2026.12.29.68: opravy ve starších levelech

- Level 17: rozbitý rytíř, kterého potřebuje kamenná deska, se po chvilce složí. Dřív zůstal rozbitý a brána se už nedala otevřít. Zkouška `testy/rytir_zpet.py`.
- Level 25: švih přepne registr na té straně, kam míří ovladač v okamžiku švihu.
- Level 8: poslední dvě zásuvky zůstávají vysunuté déle.
- Level 44: nůžky stojí dál od místa, kam se padá z vysokého břehu.

## 2026.12.29.69: svět 13, Kavárna v kuchyni, levely 121 až 130

- Zákon: horká káva zrychlí a rozpustí máslo, studená zpomalí, teplo vyprchá. Nová dovednost po 125: Espreso, na zemi švih rovně nahoru zpomalí svět na vteřinu a půl.
- 121 Dokud je horká, 122 Věž z cukru, 123 Toustovač, 124 Domino, 125 Páka, 126 Trik s ubrusem, 127 Na pešeka, 128 První prasknutí, 129 Poklička, 130 Kávovar Barista (110 života, tři objednávky najednou ho ucpou, rána 22).
- Nepřátelé: Zrnko Robusta, Kapsle Pešek, Mlýnek Drtič. Yoya: Kávové za svět, Kapsle v obchodě. Provázek: Utěrková nit. Vlastní hudba, scéna, podlaha, háček, minutka, vidličky, závora.
- Zdroje: `svet13.js` (kostra), `svet13n.js` (121 až 125), `svet13p.js` (126 až 130), `svet13u.js` (postavy, trofeje, ukázky).
- **Další použité principy, neopakovat:** teplota yoya, věž rozpouštěná odspodu, shazované kostky do kávy, budík s výškou výstřelu, domino s mezerami, natahování páky na dálku, pomalé tažení proti trhnutí, předávání baby, zrnka praskající pod nohama, štít podle ovladače, poklička na páře, boss zahlcený úkoly.

## 2026.12.30.70: svět 14, Noční zahrada, levely 131 až 140

- 131 Půjčené světlo: květ roste jen, dokud má světlo. Švihem se světlo dá i vezme zpátky, takže se nosí od květu ke květu.
- 132 Houby po dešti: kde yoyo dopadne na vlhkou hlínu, vyroste houba. Každý další dopad ji zvětší a odraz je vyšší, po třetím praskne.
- 133 Prak: yoyo se přiváže k proutku, odjede dozadu a pustí se. Tečky ukazují let, vzdálenost určuje sílu i úhel.
- 134 Housenka má hlad: prokousává živý plot a švih jí ukáže směr. Její chodba je cesta.
- 135 Souhvězdí: dvě světlušky se propojí provázkem a čára unese. Drží jen dvě poslední čáry.
- 136 Tři semínka: fazole roste nahoru, dýně pruží, šlahoun vede do strany. Hráč vybírá, co kam zasadí.
- 137 Nebuď nejvyšší: blesk uhodí do nejvyšší věci v okolí. Schovat se k vyšší, nebo sklonit slunečnici a nalákat blesk na korouhvičku, která otevře závoru.
- 138 Včelí tanec: včela tancem ukáže směr a počtem zavrtění vzdálenost ke správnému květu.
- 139 Můry: letí za světýlkem, které hráč hází, a vezou ho na zádech.
- 140 Krtek Barón (110 života): květináči mu hráč zakrývá díry, až zbude jediná a v ní uvázne.
- Dovednost Kořen: na zemi švih šikmo nahoru, před yoyem na čtyři vteřiny vyroste schod.
- Yoyo Květ za svět, Beruška v obchodě, provázek Popínavá réva. Nepřátelé Šnek Expres, Pavouk Tkadlec, Ježek Bodlin.
- Sbírají se světlušky, zlaté čtyřlístky a sáčky se semínky. Hudba složená pro celý svět i bosse.
- Oprava pohybu pro všechny světy: v úzké šachtě z kostek se yoyo mohlo zaklínit o hranu, teď se nahoru vyhoupne, jen když je nad ním volno.
- Když švih míří na věc ze zahrady, nespustí se přitom žádná jiná dovednost.
- Zkoušky: hráčský robot s třemi yoyi projde levely 131 až 139, Krtka porazí za 24 až 34 vteřin, náraz do všech věcí bez nálezu, ukázky, obrazovky a tabulky postav v pořádku.

## 2026.12.30.71: svět 15, Sopka, levely 141 až 150

Zákon světa: láva tuhne tam, kde nejsi.

- 141 Kůra: deska na lávě roste, když na ní nikdo není, a pod yoyem taje. Střídáním dvou desek se dá vylézt nahoru.
- 142 Dupni: dopad z výšky zatřese horou. Čím vyšší pád, tím vzdálenější krápníky spadnou do lávy a stojí v ní jako kameny.
- 143 Kouřové kroužky: proletíš kroužkem a poslouchá tě směr, kterým míří.
- 144 Srážka desek: švihem posouváš zemské desky. Kde se srazí, vyroste hora, kde se rozejdou, je průrva.
- 145 Lávové bubliny: spojíš dvě v jednu, větší vystoupá výš.
- 146 Mlok jde domů: ohnivzdorný mlok jde pořád dopředu a otvírá cestu. Švihem ho otočíš.
- 147 Balvan: valí se za tebou. Schovej se do výklenku a nech ho prorazit cestu.
- 148 Doutnák: jiskra běží po šňůře k náložím. Stihni stát na poklopu, až dorazí.
- 149 Fénixovo vejce: hodíš vejce, skočíš do lávy a znovu se narodíš tam, kde vejce leží.
- 150 Magma (110 života): polyká, co na ni padá. Žhavé kameny odpaluješ, studené jí necháš, až ztuhne.
- Dovednost Žhavý kotouč: vteřina plné jízdy yoyo rozžhaví, první nepřítel se o něj popálí.
- Yoyo Láva za svět, Obsidián v obchodě, provázek Žhavý drát. Nepřátelé Krab Žhavák, Uhlík Skokan, Netopýr Popelka.
- Sbírají se uhlíky, zlaté krystaly a zkameněliny. Dotyk lávy bere srdíčko hned u hladiny a vrací k vlajce.
- Magma: červené kruhy ukazují, kam plivanec dopadne. Testovací robot ji devětkrát z devíti porazil za 41 až 59 vteřin.
- Zkoušky: hráčský robot se třemi yoyi projde levely 141 až 149, náraz do všech věcí bez nálezu, celá sada testy/vse.sh bez pádu programu.
- Ověřeno i ze světa 14: všechny zlaté čtyřlístky v levelech 134 a 139 se dají sebrat.

## 2026.12.30.72: svět 16, Vesmírná stanice, levely 151 až 160

Zákon světa: tíha tu míří jinam, než čekáš.

- 151 Vzhůru nohama: světelné clony a panely obracejí tíhu, jezdí se střídavě po podlaze a po stropě.
- 152 Akce a reakce: v beztíži tě švih odstrčí na opačnou stranu. Jinak se tam řídit nedá.
- 153 Planetky: každá přitahuje k sobě. Obejdeš ji dokola a skočíš na další.
- 154 Přechodová komora: otevřená jsou vždycky jen jedna vrata. Únik vzduchu vystřelí ven všechno, co se nedrží.
- 155 Robotická ruka: u pultu neřídíš sebe, ale ruku, která staví bedny.
- 156 Zmenšovač: malé yoyo projde trubkou a vynese ho větrák, velké prorazí přepážku.
- 157 Přistání: modul s tahem a palivem. Dosednout se musí pomalu. Palivo se doplní na zemi.
- 158 Laso: s tryskami létáš volně a dron chytíš tím, že ho obletíš dokola.
- 159 Jeden modul: pružina, kotva, nebo tryska. Do yoya se vejde jen jeden, další si vezmeš u stojanu a o předchozí přijdeš.
- 160 Jádro (110 života): bojuje se na kulaté dráze kolem něj. Vypneš čtyři pojistky a udeříš do otevřeného oka.
- Dovednost Otočení gravitace: na zemi švih šikmo dolů, yoyo na chvilku spadne nahoru a u stropu se vteřinu udrží.
- Yoyo Kometa za svět, Kosmonaut v obchodě, provázek Optické vlákno. Nepřátelé Satelit Špion, Vysavač Hltavec, Sliz Trojočko.
- Sbírají se meteority, zlaté hvězdy a hvězdné mapy.
- Zkoušky: hráčský robot projde levely 151 až 159, robot porazil Jádro se třemi yoyi, náraz do všech věcí bez nálezu, celá sada testy/vse.sh bez pádu programu.

## 2026.12.30.73: svět 17, Kino, levely 161 až 170

Zákon světa: film běží, jak chceš ty.

- 161 Převíjení: švihem posouváš film o políčko dopředu nebo dozadu a s ním se hýbou plošiny i dveře.
- 162 Pomíchaná políčka: obraz je rozstříhaný. Švihem prohodíš dvě políčka, až z nich vznikne cesta.
- 163 Stíny na plátně: stín je pevný. Čím blíž je lampa, tím je větší, a vyveze tě nahoru.
- 164 Zelené plátno: klapkou měníš pozadí. Moře, vesmír, nebo vichřice, a podle toho se hýbeš.
- 165 Záběr: co není v záběru, neexistuje. Kameru posíláš švihem doleva a doprava.
- 166 Kulisy padají: na zem spadne celý dům. Stůj tam, kde má okno.
- 167 Ostření: každým skokem se zaostří druhá vrstva plošin.
- 168 Závěrečné titulky: řádky jedou vzhůru, přelézej z jednoho na druhý.
- 169 Film stojí, když stojíš: překážky se hýbou jen tehdy, když se hýbeš ty.
- 170 Režisér Střih (110 života): poslouchej jeho pokyny na plátně, po třech povedených záběrech sjede dolů.
- Dovednost Přetočení: ve vzduchu švih šikmo dolů, yoyo se vrátí tam, kde bylo před vteřinou a půl.
- Políčka se prohazují na malém pultu nad yoyem, takže jsou všechna vidět najednou.
- Yoyo Projektor za svět, Popcorn v obchodě, provázek Filmový pás. Nepřátelé Klapka Kousavka, Kaskadér Boule, Kelímek Křup.
- Sbírá se popcorn, zlaté cívky a lístky do kina.
- Zkoušky: hráčský robot se třemi yoyi projde levely 161 až 169, robot porazil Režiséra Střiha se třemi yoyi, náraz do všech věcí bez nálezu, celá sada testy/vse.sh bez pádu programu.

## 2026.12.30.74: přehled ikonek v obchodě

- Nahoře v obchodě u yoyí i u provázků je panel „Co znamenají ikonky“. Skupiny jsou ve stejném pořadí jako ikonky na kartičkách, u každé ikonky je jméno a věta.
- Panel je při první návštěvě otevřený, tlačítkem Schovat zůstane jen úzký řádek. Hra si to pamatuje zvlášť pro yoya a pro provázky.
- Texty bere ze stejného místa jako detail yoya a provázku, takže se nemůžou rozejít.
- Provázky, které švihnou celý kruh, mají vlastní ikonku. Dřív měly stejnou jako rovný švih a jiné.

## 2026.12.30.75: na kartičce yoya jen speciál

- V obchodě je na kartičce yoya jen ikonka speciálu. Druhý skok, stálou schopnost a odraz od stěny má každé yoyo, proto jsou až v detailu.
- Přehled ikonek nahoře v obchodě to říká stejně.

## 2026.12.30.76: štítky a výběr yoyí v obchodě

- Každé yoyo má na kartičce štítek, v čem je lepší než většina yoyí stejné vzácnosti: Silák, Plachtař, Skokan, Sběrač, Na bosse, Tvrďák. Anglicky Bruiser, Floater, High jumper, Collector, Boss hitter, Survivor.
- Nad yoyi je řádek s výběrem. Klepnutí nechá jen yoya s daným štítkem, prázdné vzácnosti se schovají.
- Štítky se počítají ze skutečných hodnot (`stZ` v `zdroj/ikonky.js`). 52 yoyí bylo ve všem průměrných, dostala malý přídavek k jedné hodnotě (tabulka `SILA`). Skok nikomu nepřibyl a nejdelší dolet je stejný jako předtím.
- Výdrž se v detailu píše na dvě desetinná místa, aby byl vidět rozdíl.
- Zkouška `testy/stitky.py`: každé yoyo má štítek, sedí s hodnotou a výběr ukáže přesně ta správná.

## 2026.12.30.77: přehledný detail yoya

- V detailu yoya jsou jen tři věci celou větou (speciál, druhý skok, umí pořád) a čtyři čísla: síla švihu, výška skoku, na bosse, srdíčka. To, v čem yoyo vyniká, svítí. Vedle čísla je rozdíl proti nasazenému yoyu.
- Pryč jsou Výdrž (jak dlouho se yoyo vznášelo při držení Skoku) a Sběr (z jaké dálky sbíralo). Obojí mají teď všechna yoya stejné. Odraz od stěny je taky pro všechna stejný a v detailu se nepíše.
- Vtahuje se jmenuje Magnet. Čtyři yoya, která by měla Magnet dvakrát, mají jiný speciál: Popcorn Výbuch, Kosmonaut Meteory, Obsidián Skleněné střepy, Beruška Roj.
- Štítky jsou čtyři: Silák, Skokan, Na bosse, Tvrďák (Bruiser, High jumper, Boss hitter, Survivor). Tabulka `SILA` je přepočítaná, nejdelší dolet je stejný.
- Na nižším displeji se detail sám zmenší (`skVejde`), aby byla vidět i čísla.
- Level 3: kdo zeď přeskočil bez čokolády, zůstal před zavřenou bránou. Brána se teď otevře i jemu.
- Zkouška `testy/detail_vejde.py`: detail všech yoyí a provázků, česky i anglicky, čtyři velikosti.

## 2026.12.30.78: editor s body

- Hodnoty v editoru jsou stejné jako v detailu: síla švihu, výška skoku, na bosse, srdíčka a k tomu nabití speciálu. Provázek má dosah, bránu a vymrštění. Přidává a ubírá se tlačítky plus a minus.
- Každá vzácnost má svůj počet bodů (`BOL`): yoya 3, 6, 7, 6, 6, 1 a provázky 2, 3, 4, 4, 3, 2. Stupně (`BOT`) nejdou přes nejlepší yoyo a provázek stejné vzácnosti.
- Body se ukládají v návrhu jako `bo`. Starší návrhy a původní yoya bez bodů mají hodnoty jako dřív, dokud se jim v editoru nezmění hodnota, tvar, materiál nebo vzácnost.
- Tvar mění jen vzhled. Materiál rozhoduje o druhém skoku.
- Magnet nejde dát zároveň jako speciál i jako stálou schopnost. Kostka limit dodržuje.
- Zkouška `testy/editor_body.py`.

## 2026.12.30.79: v obchodě a editoru jsou vidět hlavně produkty

- Seznam v obchodě a v editoru: kategorie jsou v úzkém sloupci vlevo, vzácnosti a výběr v jedné tenké řadě nahoře, zbytek displeje mají kartičky (`.sezn`, `#edp.sez`). Nadpis stránky a velká spodní lišta jsou pryč, Nové a kostka jsou vlevo dole.
- Přehled ikonek otevírá otazník vpravo nahoře, sám od sebe se neotvírá. Druhé klepnutí na štítek výběr zruší.
- Balíčky jsou pod sebou na celou šířku.
- Nic se neposouvá do strany jen o kousek: editor, jeho záložky i ostatní obrazovky. Hlídá `testy/posouvani.py` (projde obrazovky, na každé klepne na všechny druhy tlačítek).
- Nová obrazovka se seznamem má použít stejné rozložení.

## 2026.12.30.80: Co je venku

- Nastavení, Testování, Co je venku: po zadání kódu editoru (nebo kódu na všechno) se dá vybrat, které světy a levely lidé hrají. Ostatní mají nápis Coming soon na mapě, ve sbírce i v obchodě. Kód `zdroj/vydani.js`.
- Uložit pro všechny smí jen účet tvůrkyně na webu. Data leží mezi návrhy (`yoyo_navrhy`, id `n_vydanilevelu`, pole `vy.v`), databáze se neměnila. Verze v Claude na server nemá přístup, tam jde jen zkouška v zařízení.
- Zkusit jen u mě: zámky jen v tomhle zařízení. Se zapnutým Všechny levely se hrají i zamčené.
- Zamčený level uprostřed světa se přeskočí, další vydaný se odemkne po předchozím vydaném. Level 1 je venku vždycky.
- Dokud nic uloženého není, je venku všechno. Potom je každý nový svět zamčený, dokud ho tvůrkyně nepustí.
- Mapa u světa, na který hráč ještě nedošel, píše, že má nejdřív projít předchozí svět.
- Zkouška `testy/vydani.py` (napodobený server, i starší verze hry).

## 2026.12.30.81: hra se zase načte

- Chyba od .78: návrh s body uložený v editoru se při startu četl dřív, než existovala tabulka `BOT`/`BOL`, a hra zůstala viset na 94 %. Tabulka je teď před `cistX`.
- `nactiNavrhy()` je v pojistce, jeden špatný návrh hru nezastaví.
- **Před každým nahráním pouštět `testy/start.py`**: start se všemi druhy návrhů v paměti, prázdná i rozehraná hra, web i Claude, dvakrát po sobě.
- Co čte `nactiNavrhy` a `cistX`, musí být v kódu nad nimi (`const` níž ještě neexistuje).

## 2026.12.30.82: hlídání ceny a akce

- Editor má záložku Cena. Hlídá, jestli cena sedí ke vzácnosti (`ceRoz`, meze změřené na věcech ze hry), a ukáže cenu podle bodů (`ceBody`). Když nesedí, je u záložky vykřičník. Uložit jde i tak. Počítat sama teď počítá z bodů.
- Akce: nová cena, od, do. V obchodě je běžná cena přeškrtnutá, vedle nová, na kartičce červený štítek se slevou, nahoře oddíl Akce, na tlačítku do kdy platí, v menu u Obchodu nápis Akce. Pro yoya, provázky, stopy, světla i zrcadla. Kód `zdroj/akce.js`.
- Po skončení se vrátí běžná cena sama. Vylepšení yoya a coiny za dvojníka se počítají z běžné ceny.
- Zaseknuté načítání: hra si sama jednou stáhne čerstvou verzi, podruhé ukáže tlačítko Načíst znovu.
- Zkoušky `testy/akce.py`, `testy/start.py` (i návrh s akcí).

## 2026.12.30.83: odraz, hudba, tabule v menu, plynulost na počítači

- **Odraz:** dokud yoyo stoupá rychleji, než umí druhý skok, klepnutí na Skok se ignoruje a skok se nespotřebuje. Krátké klepnutí odraz nezkrátí. Platí všude (úprava v `krok`). Bublina se ve vzduchu spustí až při pomalém stoupání, dřív odraz zastavila.
- Želatina, buben, pružné plátno a tuba počítají sílu z nejvyššího bodu letu (`dop9` ve `zdroj/dovednosti.js`), takže ji klepnutí ani vznášení těsně nad nimi nezmenší.
- Zkouška `testy/odrazy.py`: najde odrážedla ve všech 17 světech a porovná odraz s mačkáním a bez něj.
- Nejdelší dolet se nezměnil. `dolet_vse.py` teď u Titanu najde 23.0 místo 21.3, ale stejné tahy dají 23.0 i ve verzi .82, zkouška je dřív jen nenašla.
- **Hudba:** iPhone smí zvuk pustit až při zvednutí prstu, hra to zkoušela při položení. Teď se obnovuje při každém zvednutí prstu, klepnutí i sama každou vteřinu. Když zvuk stojí, i když tvrdí, že běží, založí se nový (`acHlidej`, `acDotyk`, `acNovy`). Zkouška `testy/hudba_vydrzi.py`. Na iPhonu musí potvrdit autorka.
- **Menu:** tabule visí uprostřed výšky, na počítači není přes celou půlku a má větší ikonky.
- **Plynulost:** velké okno má strop počtu bodů, a když snímky nestíhají, ostrost se sama sníží a po čase vrátí (`KVA`, `ostr`, `kvaTik`). Když to nepomáhá (úsporný režim iPhonu), zůstane ostrá. Zkouška `testy/plynulost.py`.
- Stavba `zdroj/stavba/buildW.sh` sama doplní číslo verze a zkontroluje kód.

## 2026.12.30.84: ukázka před levelem není pod ovladačem

- Příčina: ovladač na obrázku zakrýval zem i yoyo ve 292 z 309 kroků. Kamera v ukázce teď míří níž (`UVY`), takže zem je na obrázku výš, a ovladač je menší.
- U ukázek s více kroky text přetékal nahoře z tabule, na malém iPhonu asi u 80 ukázek. Když se kroky nevejdou, popis má jen ten, který se právě předvádí (`uvVejde`, třídy `hus` a `hu2`).
- Zkouška `testy/ukazky_vejdou.py` projde všech 187 ukázek na třech displejích, česky i anglicky.
- Pozor: `plosinovka_ukazky.py` hlásí 8 nesplněných kroků se základní výbavou (ukázky 3, 7, 8, 10, 16, 32, 142, 149). Stejně to hlásí i verze .82 a .83. Zatím nezjištěno, jestli je chyba v ukázkách, nebo ve zkoušce.

## 2026.12.30.85: cíl v levelu a finále po výhře

- **Cíl přímo v levelu** (`zdroj/cil.js`): yoyo vystřelí provázek, udělá dvě zrychlující světelné smyčky, rozezní cíl a vyletí nahoru z obrazu. Tlačítka se na tu chvíli schovají.
- **Finále** (`zdroj/finale.js`) na to naváže: yoyo spadne shora na jeviště světa, roztočí se, vybuchnou světla. Dopadnou zlaté věci z levelu, přiletí coiny a světlo přeběhne po provázku k dalšímu levelu. Teprve potom přijede tabule. Celé trvá 3,7 vteřiny, klepnutím se přeskočí. Prvního půl vteřiny klepnutí neplatí, protože hráč ještě mačká Skok.
- **Autorka nechce oznámení typu „Level je hotový“.** Místo něj je krátký výkřik podle jízdy (`finKrik`).
- Kdo má v telefonu vypnuté animace, vidí rovnou tabuli.
- Odměny ani počty coinů se nezměnily, jen se ukazují.
- Zkouška `testy/finale.py`.

## 2026.12.30.86: šťavnatější sbírání

- `zdroj/sber.js`: kousek poskočí a vletí do yoya, jiskry v barvě kousku. S každým dalším v řadě stoupá tón, po vteřině bez sběru začne znovu. Každý pátý v řadě se ukáže u yoya (5×, 10×). Počet kousků ani nabíjení speciálu se nezměnily.
- V levelech leží bonbony (nebo věci světa), coiny ne. Ty se počítají až po výhře a přilétají ve finále.
- Zkouška `testy/sbirani.py`.

## 2026.12.30.87: zvuk roztočeného yoya

- `zdroj/toceni.js`: tichý šum a hukot podle skutečné rychlosti otáčení největšího yoya na obrazovce. Zní v menu, zkušebně, editoru a ve finále, tedy všude, kde se yoyo opravdu rychle točí. V klidu a v levelu mlčí. Kov a sklo zní výš, dřevo, guma a kámen níž.
- Zkouška `testy/toceni.py`.

## 2026.12.31.112: sál stoupá s patrem
- Ve vysokém patře visely lampy u podlahy a končila stěna. `salY` (kulisy1.js) teď zvedne celý sál (stěnu, obrazy, sloupy, lampy, páru) na patro, kde hráč stojí. Platí pro Cukrárnu i Muzeum v novém vzhledu. Podlahy pod 3 yo se nepočítají, při skoku a nad dírou se sál nehne.
- Zkouška `testy/sal_patro.py`.

## 2026.12.31.111: oprava, level 11 nešel spustit
- Po „Dál“ v ukázce levelu 11 se hra zasekla: obrazovka „koho tu potkáš“ neměla radu (`SKNE`) pro Skaraba a Živou vázu. Doplněno. Nepřítel bez rady teď dostane obecnou, takže tohle už obrazovku neshodí.
- Popisek pod názvem yoya (vzácnost, „s tímhle hraješ“, Design: přezdívka) už neleze do názvu ani se neuřízne: když se nevejde vedle, je pod ním. Zkouška `testy/popisek_vejde.py`.
- Skarab má ve sbírce a na obrázku krovky (`skc9`), kroky ukázky levelu 11 jsou kratší.
- NOVÝ NEPŘÍTEL potřebuje i záznam v `SKNE`. Zkouška `testy/pred_levelem.py [od] [do]` projde „Dál“ až do hry u všech 170 levelů.

## 2026.12.31.110: Muzeum, ukázka nového vzhledu v levelu 1 (Stíny)
- Jen první level Muzea a jeho ukázka. Zbytek světa 2 čeká, až autorka vzhled schválí. Zapíná se přes `cis1()===10` (tedy `N1()` i pro svět 2), vše nové je v `zdroj/kulisy2.js`.
- Sál: tapeta, mramorové sloupy, 4 obrazy, prosvětlené vitríny, výklenek s faraonem, kostra po jednotlivých kostech, okno do noci, zelené lampy. Pozadí se počítá předem jako v Cukrárně.
- Podlaha: leštěný mramor, vínový koberec, lotosová římsa, kazety se zlatými znaky. Lampa na kolejích, exponáty, schody ze stínu, most, loďka a visací lampa jsou skutečná 3D tělesa (`mzKr`).
- Nepřátelé na dva zásahy (`prv2`, `rozK2`): kustod přijde o čepici a baterku, pak praskne jako sádra. Noví: Skarab Klenot (`skb2`, odletí krovky, pak mozaika a zlatý prach) a Živá váza (`vaz2`, z rozbité vyletí duch, ten skončí ve víru). Po prvním zásahu je každý 1,6 s omráčený (`om2`): stojí, neublíží, jde dorazit.
- Požadavek autorky pro VŠECHNY světy: víc druhů nepřátel, na víc zásahů, každý s jinou animací zničení. Dělat při předělávce každého světa.
- Zkouška `testy/nepratele2.py [snimek] [kustod|skarab|váza|zbytek]`.

## 2026.12.30.109: zadané kódy patří účtu
- Kód zadaný na účtu platí jen pro něj (`dlTu`, `yoyo-tu-<id>`). Při přepnutí nebo odhlášení se odemčené věci schovají a s účtem se vrátí. Pamatuje se to v zařízení, na jiném telefonu se kód zadá jednou znovu.

- **Editor:** kostka háže jména anglicky, tlačítko EN/CZ vedle ní to přepne (`jmEn`). Level pro obchod i odměnu je nejvýš počet hotových levelů (`lvMx`, teď 170), kostka ho volí podle vzácnosti (`lvLos`). Zkouška `testy/editor_generator.py`.

- **Náhled před levelem byl rozmazaný:** `obr`/`kus` přepnuly společné plátno na 256 bodů a scéna v něm zůstala. První náhled si navíc bral šířku z menu. Teď si `kresli` bere skutečnou velikost okna v každém snímku. Zkouška `testy/nahled_ostry.py`.
- **Nové v obchodě** (`zdroj/novinky.js`): po dohraném levelu okénko s tím, co se odemklo ke koupi, s cestou rovnou na detail. Vestavěná yoya a provázky mají level nejvýš 170 (dřív až 1000, polovina nešla nikdy koupit). Zkouška `testy/novinky.py`.
- **Honička nešla z menu pustit** (od .82): funkce `akKlik` byla ve hře dvakrát, akce v obchodě přebily Honičku. „Co je venku" se s kódem tvůrkyně neotevřelo. Zkouška `testy/tlacitka_menu.py` proklepe menu a hlídá dvojitá jména funkcí.
- Dárek za registraci se při zapnutém testování přičítal znovu, opraveno.

## 2026.12.30.108: zadané kódy jdou zase vypnout
- Nastavení má u odemčeného editoru tlačítko „Vypnout editor", Testování má „Zamknout Testování". Opraveno: s kódem tvůrkyně se Testování z Nastavení podruhé neotevřelo. Zkouška `testy/testovani_kod.py`.

## 2026.12.30.107: pozvánka rovnou pro existující hráče
- Nová pozvánka nabízí hráče, kteří už mají účet, jde vybrat i víc najednou. Editor se jim otevře bez kódu a v menu dostanou jednou oznámení. Bez výběru vznikne kód jako dřív. Databáze `supabase/11_yoyo_pozvani.sql`.

## 2026.12.30.106: kód k přehledu přes Hesla v iPhonu
- Okno kódu je teď opravdový formulář s políčkem na heslo (`new-password`), takže telefon nabídne silné heslo a uloží ho pod jménem „YOYO přehled". Na jiném účtu stačí do Tajného kódu napsat `přehled` a otevře se okno, které Hesla vyplní. Napsat kód rovnou do Tajného kódu jde dál.
- Tlačítka „Co je venku“ a „Kód k přehledu hráčů“ odemyká vlastní tajný kód (`tu.o`), editorový kód je neukáže. **Bez zadaného kódu hráč vidí v Nastavení jen políčko na kód.** Od .109 patří odemčení účtu. Uložit cokoliv může stejně jen účet tvůrkyně, to hlídá databáze. Zkouška `testy/testovani_kod.py`.

## 2026.12.30.105: pozvánky do editoru, došlé návrhy a přehled hráčů
- Kód `zdroj/dilna.js`, databáze `supabase/10_yoyo_pozvanky.sql` (jen nové tabulky a funkce). Obrazovky používají rozložení editoru. `edM`: '' běžný editor, 'h' pozvaný hráč, 's' přehled, 'd' úprava došlého návrhu.
- **Přístup tvůrkyně je na kód, ne na účet** (její přání): kód nastaví v Nastavení → Testování → Kód k přehledu hráčů, potom ho jde zadat jako Tajný kód na kterémkoliv účtu. Aspoň 10 znaků, v databázi jen otisk (bcrypt), 5 špatných pokusů na účet = čtvrt hodiny pauza, nový kód zruší ostatní přístupy. Nastavit ho může jen účet `tvurce`. Kód nikdy nepsat do repozitáře.
- **Pozvánka:** kód pro jednoho hráče s účtem, počet yoyí 1 až 50, jde zrušit i obnovit. Hráč ho zadá jako Tajný kód. Vidí jen svoje návrhy, rozdělané jsou v telefonu, poslaný se počítá, vrácený se znovu nepočítá, zamítnutý místo nevrátí. Návrh se nikdy nezapíše do hry ani do sbírky.
- **Došlé návrhy:** uložit úpravu, vrátit se vzkazem, zamítnout, vydat. U vydaného je „Design: přezdívka" (pole `nvr`). Zdarma ho dostane jen ten, koho tvůrkyně vybere, autor sám nic.
- **Hráčům se nepíše, že tvůrkyně vidí jejich postup** (její rozhodnutí 30. 12.).
- Zkoušky: `testy/pozvanky_db.sql` (práva, počty, kód) a `testy/pozvanky.py` (hra proti místní databázi, části 1 a 2). Nikdy je nepouštět na ostrou databázi, mažou účty.

## 2026.12.30.104: zbytek rekvizit světa 1 ve 3D a dárek k nové Cukrárně

- Nový modul `zdroj/rekv2.js` (`rek4`): cukrářské váhy s řetězy a ciferníkem, konvičky a fontána s polevou, louže polevy, láhve sirupu s pumpičkou, sodovka, mísa se šlehačkou, budík, vosí sklenice, karamel u Metly. Malované verze jsou ze `svet1.js` pryč. Nárazové plochy ani pravidla se nezměnily.
- Tekoucí věci mají v osvětlení vlnky, které běží dolů (šestý údaj `dr` = 2).
- Budík: pole, kdy šlehač vypnout, je zelené. Sklenice počítá chycené sršně obrázky včel místo čísla. Sirup má na štítku obrázek místo nápisu.
- Yoyo ve šlehačce a v medu zakrývá jen jeho obrys (`zastM`, `zastS`).
- Dárek k nové Cukrárně je zapnutý (`DAR1=1`): Krabička s yoyem a Stříbrný balíček, jednou, pro hráče s aspoň jedním dohraným levelem.
- Zkouška `testy/rekvizity_foto.py`. Kreslení na procesoru je asi o desetinu pomalejší, na iPhonu neověřeno.

## 2026.12.30.103: provázek vždycky vystřelí ven a vrátí se

- Každý švih letí rovně od yoya, na konci se zastaví a vrátí se (`SVK9` = fáze, `svihKrok`). Bič už nejezdí od země nad hlavu a Kolotoč kolem yoya.
- Druhy se liší efektem (`provaz.js`): Rovný hvězda, Lovec zaměřovač, Bič prásknutí, Kopí hrot, Skokan pružina, Kolotoč kruh. Bič a Kolotoč trefí na konci i okolo špičky (`SVR9`), Kolotoč si bez míření najde nejbližšího, Bič nejbližšího před sebou a nad sebou. Texty v obchodě upravené.
- Provázek je lano (`vln9`): ven se vlní jemně, zpátky se povolí a vlny běží k yoyu. Efekty jedou po stejné vlně.
- Barva na podlaze v Galerii zůstává, autorka ji schválila.
- Zkouška `testy/svih_rovne.py`.

## 2026.12.30.102: propasti nejde přeskočit, šnek a mravenec na dvě trefy, bez stop na zemi

- **Propasti s kroužkem** (levely 2, 15, 17, 20, 34) mají 24 m a tři kroužky za sebou, zbytek levelu je posunutý. Nejsilnější yoyo se všemi dovednostmi doletí nejvýš asi 22 m. Hlídá `testy/propasti.py` (šířky ve všech levelech; s čísly levelů zkouší přeskočení bez kroužků). U vah brání závora.
- **Mravenec s kostkou** potřebuje vždycky dvě trefy: cukr, potom mravenec (v Honičce stačí jedna, když nese kostku před sebou).
- **Šnek Donut** potřebuje dvě trefy: první srazí donut (`m.bez`), druhá šneka. Donut už nikoho nezabije, mravence převalí na 2,6 s na záda (`m.ot9`) a rozdrobí se. V Honičce stačí šnekovi jedna.
- **Stopy po jízdě jsou pryč** ve všech levelech i v Honičce, i medové na podlaze (`podlahy.js`). Zůstal jen krátký efekt dopadu, stopy na stěnách z polevy, barva v Galerii (ukazuje, čím yoyo maluje) a koupené stopy z obchodu.
- Na dárku je „Převzít dárek“ (z .101, vyšlo spolu).

## 2026.12.30.101: tlačítko u dárku za registraci je „Převzít dárek“

## 2026.12.30.100: sklenice medu, želé a souflé ve 3D, dárky (`zdroj/rekv1.js`, `zdroj/darky.js`)
- **Rekvizity ve 3D** (autorka schválila): `rek3()` kreslí `skm`, `zel` a `sou` v GL, nárazové plochy se neměnily. Sklo = položka `dr` s tk -1 (přičítá se jen odlesk). Yoyo je na plátně nad scénou, proto ho uvnitř medu a želé zastírá `zast9` jen v jeho obrysu.
- **Dárek za registraci:** 500 coinů a 5 diamantů, jednou na účet, i zpětně. Příznak `sv.sk.be.s902`.
- **Dárek k nové Cukrárně** (Krabička s yoyem a Stříbrný balíček, okno s tlačítkem Hrát svět 1): hotový, ale VYPNUTÝ (`DAR1=0`). Zapnout, až bude celý svět 1 ve 3D. Příznaky `s901` (má), `s903` (začal až po novince).
- Krabička zdarma: `sv.pk.krabicka`, v Obchodě mezi čekajícími, otevře se bez placení.
- Zkoušky: `testy/darky.py [slozka] [cast]`, `testy/sklenice.py`.

## 2026.12.30.99: noví nepřátelé světa 1 a cestička k bedýnce (`zdroj/nepratele1.js`)
- **Šnek Donut** (`m.n9='sne'`, stavba `sne(x,a,b,h)`): zásah ho srazí a donut se odkutálí (`Q.dn9`), skokem směrem jízdy, provázkem od yoya. Srazí mravence, vosy i želíčka.
- **Želíčko Hopík** (`'zem'`, `zem9(...)`): hopsá, zásahem se rozdělí na dvě malá (`m.ma`), ta jsou 0,6 s nezranitelná a neškodná (`m.gr9`), pak stačí jeden zásah.
- Jsou v levelech 2 až 10, v ukázkách levelu 2 a 4, na obrazovce před levelem, ve Sbírce a v Honičce v Cukrárně (tam se želíčko jen rozprskne). Mravenců je zhruba třetina.
- Mapa světů: místo teček proužek k odměnám (recept, 10 dílků, bedýnka v půlce, trofej na konci), klepnutí otevře Sbírku, Tajné.
- Zkouška: `testy/nepratele1.py [snimek]`.

## 2026.12.30.98: roztržení balíčku a nový balíček v Obchodě (`zdroj/roztrhni.js`)
- Rozbalování (všechny balíčky a bedýnky, z obchodu i po výhře, na šířku i na výšku): balíček se napíná a šev praská světlem, roztrhne se na kusy obalu, záblesk a kruhy, věc vyletí a roztočí se. Vzácnější věc: delší napětí, víc paprsků, kruhů, střípků a tónů. Omezený pohyb v systému: krátce, bez letících kusů a záblesku. Šance a odměny beze změny.
- Číslo u Obchodu = neotevřené balíčky. V Obchodě jsou nově první, pod nadpisem „Čeká na otevření“, svítí, a číslo je i na záložce Balíčky.
- Ikona Obchodu: nasazené yoyo a cívka nasazeného provázku, celé. Číslo je v rohu mimo ikonu.
- Zkoušky: `testy/balicky.py [snimek] [s|v] [balíčky]`, `testy/obchod_ceka.py [slozka]`.

## 2026.12.30.97: Velká Metla a krabička, nové ovládání a 3D (`zdroj/metla.js`)
- **Metla bez stropu:** karamelový strop i mísy s medem z arény zmizely. První třetina jako dřív (nalákat do karamelu). Potom stav `toci`: roztočí se a skáče za yoyem (3 skoky, v poslední třetině 4 rychlejší), kruh na zemi ukazuje dopad, když je nahoře, jde pod ní projet. Na zemi jen odstrčí. Pak se motá (`lezi`, `B.mo`) a koruna je na dosah. Když skočí do karamelu, přilepí se hned. V poslední třetině střídá kuličky a skoky. Zapíná to `L.bs.tc`.
- **Metla je 3D** (`mt3*`, `metla3()`), vzhled podle původní malované. Život 110 zůstal.
- **Krabička je 3D** (`kra9`, `kra9v`, `krab3`): yoyo k ní dojede z kterékoli strany a samo naskočí (`krabN`, `krabK`), víko se zavře, yoyo je vidět okénkem (`krabKl`). Skok ho vymrští. Před koncem pásu krabička varuje.
- Nový krok v ukázce Metly, krok ukázky může mít vlastní limit `tl`. Zkoušky: `krabice.py`, `metla_robot.py` přepsaný, `metla_spust.py` smazaný (strop už není).

## 2026.12.30.96: opravy podle zpětné vazby z hraní
- **Dort v cíli** stojí na podlaze ve všech 170 levelech (`L.cz` v `naZem`, `cilM`); ve 27 levelech s vyvýšeným koncem byl utopený.
- **Mravenec s kostkou nad hlavou:** první zásah (skok i provázek) roztříští cukr (`kosR`, `m.nk`), mravenec se 0,9 s motá a nezraní, druhý zásah ho rozbije. S kostkou před sebou stačí jeden.
- **Zvonečky** zazvoní i dotykem yoya. Sklenice se zavře, jen když je v ní sršeň, jinak se hned ukáže rada.
- **Sodovka místo mléka:** průhledný proud s bublinkami, pěna a 3D sifon s páčkou (`sif1`, `sif1p`, `SIFZ`). Funkce stejná: smyje polevu.
- Zkouška `testy/opravy96.py`. Starých 8 nesrovnalostí v `plosinovka_ukazky.py` je stejných jako v .95.

## 2026.12.30.95: levely 6 až 10 v novém vzhledu, Velká Metla se rozletí na kusy

- **Místnosti** (`zdroj/kulisy1c.js`, připojuje se k `VA1` a `MO1`): 6 balírna, 7 vosí skleník, 8 pekárna, 9 šlehárna, 10 sál Velké Metly. Stejné jsou i v ukázkách; ukázka dvojitého skoku je v balírně, protože se učí před levelem 6. Celý svět 1 má teď nový vzhled.
- **Velká Metla:** každá rána urazí kousky zlata a šlehačky (`metRana`), poslední ji rozebere na dráty, korunu, masku a rukojeť (`metKon`). Síla, život ani vzhled se nezměnily.
- **Recepty 6 až 10** jsou nad propastí, nad horkým karamelem nebo mezi metlami.
- Zkoušky: `testy/metla_konec.py snimek.png`, `testy/mistnosti.py` (levely 1 až 10). `testy/tajne_zive.py` nově uzná i odevzdání rovnou u vlajky.
- **Zbývá ve světě 1:** kreslená cukrárna v menu, na mapě, ve sbírce, po výhře a v Honičce.

## 2026.12.30.94: yoyo na zavřené sklenici stojí na víčku, ne za ním

- **Sklenice medu:** přední sklo a víčko se kreslily přes yoyo vždycky. Teď jen když je yoyo uvnitř otevřené sklenice (`skVen(w)` v `zdroj/svet1.js`). Platí v levelu 3, u bosse, v ukázkách i ve zkušebně.
- **Pravidlo autorky:** plocha rekvizity musí sedět u všech věcí a ve všech jejich stavech. Hlídají to `testy/sklenice.py snimek.png` (9 stavů) a `testy/stani.py od do snimek.png` (yoyo na každém druhu plošiny, snímky projít očima).

## 2026.12.30.93: levely 2 až 5 v novém vzhledu, rozpad v celém světě 1, těžší recepty

- **Každý level má svou místnost** (`zdroj/kulisy1b.js`, tabulka `VA1`: barvy, pořadí kusů, velké věci vepředu; kusy nábytku `MO1`): 2 vážírna (váhy, skříň se zásuvkami), 3 medový sklad (plástve, sudy), 4 želé dílna (bábovky, válce s želé), 5 polevárna (nádrže, kotle). Ukázka před levelem má stejnou místnost. Kterou, říká `cis1()`.
- **Rozpad patří k nepříteli, ne k levelu:** mravenec i vosa se rozpadají v celém světě 1 (i v levelech 6 až 10, v ukázkách a v Honičce). Vosa: pruhovaný krunýř, křídla, med.
- **Recepty v levelech 1 až 5 visí nad propastí.** Zkouška `testy/tajne_zive.py level...` hledá jízdu, která recept sebere a dostane se s ním živá na pevnou zem.
- Rychlost levelů 2 až 5 je na procesoru stejná jako u levelu 1. Další zkouška: `testy/mistnosti.py`.

## 2026.12.30.92: karta po výhře jen o tomhle levelu

- Připomínka autorky: u tajné věci stálo 4 / 5 (počet za celý svět), ale karta hodnotí level. Teď je tam jen Máš / Chybí / Později. Postup sady je na mapě a ve Sbírce.
- U Tajné bedýnky je napsané, za který svět je (přijde i za starší nálezy odjinud). Bedýnka na kartě už není useknutá.

## 2026.12.30.91: tajné sady, bedýnky a čtení receptů

- **Nápad autorky.** 5 tajných věcí v jednom světě = Tajná bedýnka (provázek, 60 coinů, občas yoyo). Všech 10 = trofej a balíček jako dřív. Aspoň jedna věc z 5, 10 a 15 různých světů = Velká tajná bedýnka (200 coinů a provázek, který jinde není: Zlatá pečeť, Šifra, Půlnoční klíč). Starší nálezy se počítají, bedýnky za ně přijdou po nejbližší výhře. Vydané bedýnky jsou v `sk.be`.
- **Donášení:** tajná věc krouží kolem yoya a uloží se až u vlajky nebo v cíli. Ztracené srdíčko ji vrátí na místo. V ukázkách a ve zkušebně se nenosí (`zdroj/tajne_level.js`).
- **Vidět je to:** ikonka v liště (šedá, při nesení pulzuje, potom svítí), pět teček u bedýnky na mapě, počet na kartě po výhře, bedýnky v obchodě mezi Balíčky a nová záložka **Tajné** ve Sbírce. Tam jde každý nález otevřít a přečíst: 170 textů česky i anglicky (`zdroj/tajne_texty.js`, řádek = svět × 10 + level).
- **Opravy starších chyb:** ve 23 levelech bylo srdíčko utopené ve vyvýšené podlaze a nešlo sebrat, tamtéž byly schované i vlajky (`naZem()`). Podmořský sál 4 měl lahev zazděnou v podlaze, Cukrárna 4 měla recept moc vysoko. Sbírka u světů 13 až 17 ukazovala u tajné trofeje počet do 30 místo do 10.
- Zkoušky: `testy/tajne_sady.py`, `testy/tajne_dosah.py [od] [do]` (první yoyo dosáhne na všech 170 věcí).

## 2026.12.30.90: nový bonbon a ikonky v liště

- **Bonbon (přání autorky, starý byl moc obyčejný):** lesklé tělo se zatočenými pruhy a zlatou linkou, zlaté stažení, nařasené vějíře se zlatým lemem, pět barev (`zdroj/bonbon.js`). Vybírá ho `dr()`, takže platí všude: level, ukázky, zkušebna, scéna po výhře, rozbalení při sběru.
- **Horní lišta:** místo slova „Bonbony“ a kosočtverců jsou ikonky toho, co se v daném světě sbírá (běžná věc a tři zlaté; nesebraná je šedá, sebraná poskočí a svítí). Stejné ikonky jsou na mapě světů. Kreslí je `ikVe()` z modelu věci, nový svět je dostane sám.
- Zkouška: `testy/ikonky_sberu.py` (volitelně složka na snímky).

## 2026.12.30.89: nový vzhled levelu 1 a sbírání podle světa

- **Level 1 (schváleno autorkou podle ukázky):** 3D noční cukrárna, lesklá podlaha s odrazy, houpající se lampy, pára z pece, rozpad mravence na kousky (`zdroj/kulisy1.js`, zapíná `N1()`). Platí i v ukázce před levelem a ve zkušebně. Ostatní levely mají zatím starý vzhled.
- **Sbírání (všech 17 světů):** bonbon se rozbalí a obal odletí, pralinka praskne a vyteče karamel. Každý další svět má vlastní (tabulka `SBA` v `zdroj/sber.js`): mince, noty, barva, jeřáb odletí, kolečka, led, neon, listí, střepy, šrouby, bubliny, káva, světlušky, uhlíky, hvězdy, popcorn.
- Zlatý kousek se rozletí na skutečné střípky svého modelu a yoyo je nasaje. Tajný předmět a srdíčko yoyo obletí a vletí do něj.
- Počty, dosah ani odměny se nezměnily. Zkoušky: `testy/sbirani_svety.py` (volitelně snímek všech světů), `testy/vsude_stejne.py`.

## 2026.12.30.88: každý provázek vystřelí jinak

- `zdroj/provaz.js`: tvar podle druhu (rovný švih, Lovec, Bič, Kopí, Skokan, Kruh), částice podle materiálu (blesk, plamínky, vločky, perly, rosa, pěna, svatozář, neon, třpyt a další), barvy z provázku. Ukáže se při švihu i při chycení kruhu.
- Jen vzhled. Zkouška `testy/vystreleni.py` ověřuje, že kreslení nemění pohyb ani dosah.

## Další na řadě

- Techniky přidávat průběžně, ne v každém levelu, a vracet je. Principy se můžou inspirovat plošinovkou Mourka, věci a podoba jsou vlastní.
- Svět 18: návrh deseti úplně nových úkolů, pak stavba (téma podle rozpisu světů).

## 2026.12.31.113: celé Muzeum v novém

- Nový sál mají všechny levely Muzea i jejich ukázky (`cis1()` vrací 10 pro celý svět 2). Každá místnost začíná jiným kusem výstavy.
- Všechny rekvizity jsou ve 3D (`zdroj/kulisy2v.js`): urna, zrcadlo na vozíku, fotoaparát a fotky, deska, násypka a duna, skládaná váza, kostra dinosaura, skarabova koule, tekutý písek, mumie a most z obvazu. Na plátně zůstává prach, obrázek uvnitř fotky, šipky a vodítko mostu.
- Kamera a rytíř na dva zásahy. Kamera praskne, jiskří a chvíli nehlídá, pak vidí jen kousek. Rytíři odletí přilba a teprve potom na něj platí provázek. Rytíř jde za hráčem i z větší dálky, aby nezůstal stát mimo obraz.
- Mumie se na konci rozmotá ve víru. Faraonovi odlétají při ráně kousky a na konci se rozpadne. Hlavu nechá dole o necelou vteřinu déle.
- Skarabi a živé vázy jsou i v dalších levelech.
- Odměna za Cukrárnu: po levelu 10 se odemkne Lízátko a provázek Vlasec.
- Známé: robot `hrac.py` neumí kruhy v levelech 15 a 17 (stejně dopadl i na staré verzi).

## 2026.12.31.114: Sběrač a dárek pro tvůrkyni

- Vlastnost Sběrač (`fx: sbirka`) chytá švihem drobnosti, srdíčka i zlaté odměny a při návratu je přitáhne navlečené na provázku. Tajné věci ne, ty mají zůstat riskantní. Srdíčko a zlatou odměnu nevezme přes zeď. Kód je v `zdroj/sber.js` (`sbSvih`, `sbDolet`, `sbVrat`), vzhled švihu v `zdroj/provaz.js`.
- Mají ji: Světluška, Papouščí, Filmový pás, Optické vlákno, Žhavý drát (vzácný), Popínavá réva a Pastelová duha. V editoru ji jde dát i vlastnímu provázku.
- Tvůrkyně dostane jednou Pastelovou duhu zdarma (`darProv` v `zdroj/darky.js`, příznak `s904`). Pozná se podle přístupu k Přehledu, který ověřuje databáze.
- Oprava: šest zvuků ve hře neexistovalo (třeba zásah šneka) a se zapnutým zvukem to přerušilo snímek hry.
- Zkouška: `testy/sberac.py`.

## 2026.12.31.115: přílet nové věci a ukázka schopnosti

- Každé nově získané yoyo nebo provázek přiletí shora (tma, stahující se jiskry, dopad, roztočení, oslava podle vzácnosti) a hned potom předvede na skutečném jevišti, co umí. Pak jde rovnou do zkušebny.
- Pozná se to porovnáním toho, co hráč má, s tím, co už viděl (`sk.be`, klíče `y_id` a `s_id`), takže je jedno, odkud věc přišla. Kdo už věci má, uvidí je po spuštění hry zpětně za sebou v kratší verzi a může je přeskočit. Při testování se nic nepouští.
- Znovu jde pustit tlačítkem Ukázka v Obchodě a ve Výstavce.
- Jeviště a scénáře: `zdroj/schopnost.js` (`SLSP` speciály, `SLFX` vlastnosti, `slTy` druh provázku). Obrazovka a přílet: `zdroj/ukazkaveci.js`. Schopnosti dělá herní kód, ukázka je jen řídí. Nový speciál nebo vlastnost potřebuje i svou scénku.
- Zkouška: `testy/ukazka_veci.py` (y speciály, s provázky, u obrazovky).

## 2026.12.31.116: zkušebna se už neroztahuje

- Při cestě z Obchodu do zkušebny se plocha měřila dřív, než se přepnula obrazovka, takže jeviště mělo jen půl šířky a obraz se roztáhl. Měří se teď až po přepnutí v `go()` a znovu při každém spuštění levelu, zkušebny i ukázky.
- Zkouška: `testy/roztazeni.py`, poměr stran pláten ze všech cest, naležato i nastojato.

## 2026.12.31.117: čistý přechod z příletu do ukázky

- Úvod se ztrácel podle časovače dřív, než bylo jeviště postavené, takže na okamžik prosvitl starý snímek. Teď zmizí, až je nová scéna nakreslená (třída `pryc`).
- Úlomky z minula (`RO1`) se mažou při každém spuštění levelu, zkušebny i ukázky. Opakování ukázky se prolne.

## 2026.12.31.118: každá vzácnost má svůj přílet, ukázku mají i stopy, světla a zrcadla

- Přílety jsou v `zdroj/prilety.js` (`PRL` časy, `slvPrilet` kreslení). Běžné spadne na provázku, Neobvyklé se přikutálí po světelné dráze a udělá smyčku, Vzácné se vyklube z krystalu, Epické vyletí z portálu, Legendární dopadne jako kometa se sloupem světla a zlatým deštěm, Ultra vznikne z šesti hvězd a vybuchne do duhy. Platí pro všech pět druhů věcí a každá vzácnost má i svůj zvuk.
- Stopy, světla a zrcadla se hlásí stejně jako yoya (`sk.be`, klíče `st_id`, `sv_id`, `po_id`). Ukázka běží na jevišti z Výstavky (`slvJev`): nejdřív bez nové věci, pak se rozsvítí. `SLK` na tu chvíli přebije nasazenou věc v `kosNa`.
- Tlačítko Ukázka je u nich v Obchodě i ve Výstavce, po získání jde věc rovnou Použít.
- Při zpětném přehrání sbírky přiletí naplno první věc z každé vzácnosti, ostatní zkráceně.
- Zkouška: `testy/ukazka_veci.py <složka|-> k`.

## 2026.12.31.119: Vzácné má gejzír, zrcadla přiletí rovnou na jeviště

- Vzácné (modrá) místo krystalu: kapky padají do temné hladiny, voda se vzdouvá, vytryskne gejzír s vodní korunou a věc vynese nahoru (`pramen`, `koruna`, `kapka` v `zdroj/prilety.js`).
- Zrcadla už nemají plochý obrázek na černém pozadí. Přílet se kreslí průhledně přes živé jeviště (`na`) a zrcadlo se ve velkém okamžiku objeví rovnou pod yoyem (`S.od`).
- Nadpis ukázky stop, světel a zrcadel je vlevo, ať přes něj nevede provázek.

## 2026.12.31.120: dárky od tvůrkyně a ikona ukázky pod lištou telefonu

- V Přehledu je záložka Dárky a tlačítko Poslat dárek i na kartě hráče. Poslat jde yoyo, provázek, stopa, světlo, zrcadlo, diamanty (nejvýš 5 000) a coiny (nejvýš 100 000), jednomu nebo víc hráčům, i se vzkazem. Seznam ukazuje, co je převzaté, nepřevzaté jde vzít zpět.
- Hráč dostane v menu 3D krabici s mašlí (`PST.darek`), rozbalí ji a věc přejde do příletu a ukázky. Coiny a diamanty se vysypou. Vše v `zdroj/posta.js`.
- Databáze: `supabase/12_yoyo_posta.sql`. Posílat smí jen účet se zadaným kódem přehledu, hlídá to server. Převzetí se značí v `sk.be` klíčem `g_…`, takže se dárek nepřipíše dvakrát ani neztratí.
- Oprava: stopy, světla a zrcadla z editoru (jméno `n_…`) po uložení mizely ze sbírky, `cistAr` je teď nechá.
- Oprava: když telefon stojí na výšku a hra se otočí sama, ukázka i okna dárků počítají odsazení od lišty telefonu na správné straně (`--il`, `--ir`, `--it`).
- Zkouška: `testy/posta.py` proti místní databázi (09 až 12).

## 2026.12.31.121: svět 3 Hudba, ukázka nového vzhledu v levelu 1
- Nový sál jen pro level 1 světa 3 a jeho ukázku (`zdroj/kulisy3.js`, `cis1()` = 20): noční opera s lóžemi, varhanami, harfou, křídlem a gramofonem, lustry, podlaha z kláves. Levely 2 až 10 čekají na schválení autorky.
- Ve 3D: pozoun se snižcem, měch, notová osnova, plošiny na dobu. Pravidla ani nárazové plochy se nezměnily.
- Nepřátelé na dva zásahy, každý se rozpadne jinak: falešná nota (praporek, pak se rozlije do osnovy), palička (plst, pak třísky), noví Bubínek Virbl (blána, pak dužiny a obruče) a Činel Chramst (horní talíř, pak se spodní dotočí jako mince). Noví jsou i ve Sbírce a na obrazovce před levelem.
- Omráčená palička visí nahoře a dolů se vrátí až ve své době.
- Zkoušky: nová `testy/nepratele3.py`, `mistnosti.py` hlídá i svět 3, robot `hrac.js` v Hudbě vidí i chodící nepřátele.
