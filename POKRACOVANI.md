# Kde se skončilo a jak pokračovat

Stav k 30. 12. 2026, večer. Venku je verze **2026.12.30.95**. Hotové jsou body 1 až 8, pokračuje se bodem 9 nebo 10.
Plán a historie verzí jsou v `PLAN.md`. Hra je teď plošinovka na šířku, 17 světů po 10 levelech. `README.md` popisuje starší podobu.

## Požadavky od prvního hráče

Autorka schválila tohle pořadí.

### Chyby

1. **HOTOVO (.83). Želatiny.** Yoyo se má odrazit samo a stejně vysoko, i když hráč ve vzduchu mačká Skok.
   - Příčina podle kódu: druhý skok nastaví svislou rychlost zhruba na 11 až 13, i když yoyo letí z odrazu rychlostí až 25. Klepnutí těsně nad želatinou navíc zpomalí pád, a tím oslabí další odraz (`zelK` ve `zdroj/svet1.js` počítá sílu z rychlosti dopadu).
   - Návrh: dokud yoyo stoupá z odrazu rychleji, než umí druhý skok, klepnutí ignorovat a skok nespotřebovat. Sílu odrazu počítat z nejvyššího bodu letu.
   - Ověřit všechna odrážedla ve všech 17 světech, jednou bez mačkání a jednou s mačkáním. Vyjít se dá z `testy/rekvizity.py`.
   - Nesmí se prodloužit nejdelší dolet (`testy/dolet_vse.py`: start 15.2, donut 15.3, titan 23.0, faraon 17.4), jinak půjdou obejít úkoly.
2. **HOTOVO (.83), čeká na potvrzení na iPhonu. Hudba občas sama přestane hrát.**
   - Pravděpodobná příčina, neověřená: iPhone zvuk přeruší a hra ho obnoví jen při některých dotycích (`wake()`) nebo po návratu z pozadí.
   - Návrh: obnovit zvuk při každém dotyku a hlídat změnu stavu zvuku. Potvrdit musí autorka na iPhonu.
3. **HOTOVO (.84). Malý tutoriál byl zčásti pod ovládacími tlačítky.** Kamera v ukázce míří níž, ovladač je menší a kroky se vejdou do tabule.

### Radost ze hry

4. **HOTOVO (.85). Výraznější odměna za výhru**, i v samotném levelu u cíle. Žádné oznámení typu „Level je hotový“.
5. **HOTOVO (.85). Animace při postupu do dalšího levelu**, efektní roztočení yoya. Spojit s odměnou do jedné krátké scény, která jde přeskočit.
6. **HOTOVO (.86). Šťavnatější sbírání bonbonů a coinů:** jiskry, poskočení, tón stoupající s každým dalším kouskem. Potichu.
7. **HOTOVO (.87). Zvuk roztočeného yoya** v menu, výstavce, zkušebně a na dalších vhodných místech, potichu.

### Ozdoba

8. **HOTOVO (.88). Různé vystřelení provázku** podle provázku. Jen vzhled, síla stejná.

### Potom (autorka schválila 30. 12., až po bodech 4 až 8)

9. **HOTOVO (.105). Pozvaný hráč v editoru.** Kód pozvánky pro jednoho hráče s účtem, jde zrušit. Hráč yoyo navrhne se vším všudy a pošle autorce. Nemůže ho vydat ani si žádné přivlastnit, ani svoje. Autorka návrh vydá, upraví, nebo vrátí se vzkazem.
   - U vydaného yoya je napsané, kdo ho navrhl.
   - **Zdarma ho nedostane nikdo automaticky, ani autor.** Autorka při vydání sama vybere hráče, kteří ho dostanou, a můžou to být i jiní než autor. Jinak by si někdo navrhl nejlepší yoyo a hned ho měl.
   - Všechno hlídá databáze, ne jen hra.
   - **Počet (autorka, 30. 12.):** u každé pozvánky autorka nastaví, kolik yoyí smí hráč vytvořit. Limit hlídá databáze, ne jen hra.
   - **Cizí yoya nevidí:** pozvaný hráč v editoru nevidí žádná ostatní yoya, jen svoje návrhy. Umí jen vytvořit yoyo a poslat ho autorce na schválení.
10. **HOTOVO (.105). Přehled hráčů jen pro autorku.** Přístup je na její kód na kterémkoliv účtu (změna 30. 12.). Hráčům se to nepíše, tak to rozhodla.
11. **Nový vzhled levelů a zásahů.** Level 1 HOTOVÝ (.89, autorka schválila), levely 2 až 5 a rozpad mravence a vosy HOTOVÉ (.93, čeká na její názor). levely 6 až 10 a rozpad Velké Metly HOTOVÉ (.95). Dál sladit cukrárnu v menu, na mapě, ve sbírce, po výhře a v Honičce a sladit kreslené kulisy cukrárny v menu, na mapě, ve sbírce a po výhře. Kód `zdroj/kulisy1.js`, zapíná ho `N1()`.
    Potom svět 2, další světy až bude spokojená. Yoya a postavy se nemění, ostatní levely zatím zůstávají.
    Pozadí má světlo předpočítané (`zapec1`) a dostavuje se za jízdy (`kulS`), jinak by se hra sekala.
12. **Tajné sady.** Hotové v .91 (popis v PLAN.md). Zbývá: (a) dát tajné věci na těžší a nebezpečná místa, svět po světě spolu s novým vzhledem, celý svět 1 hotový v .95. V 6-2, 6-7 a 7-3 teď visí metr nad zemí, takže jsou moc snadné. Vždycky na ně musí dosáhnout první yoyo (`testy/tajne_dosah.py`). (b) Tajné yoyo za úplně všechny tajné věci navrhne autorka v editoru; ve hře se zatím nikde neslibuje.

## Pravidla autorky

- **Každá změna musí platit VŠUDE, kde se ta věc ukazuje:** level, ukázka před levelem, zkušebna (z menu, obchodu, výstavky i obou editorů), Honička, sbírka. Hlídá to `testy/vsude_stejne.py`, po každé změně vzhledu ji spustit.
- Odpovídat česky, krátce, bez odborných slov. Hraje se na iPhonu na výšku, hra se sama otočí na šířku.
- Styl „Reflektor“: tmavé jeviště, světla, lesklý lak, tenké písmo, všechno působí 3D. Nic dětského, žádné napodobování značek.
- **Neměnit vzhled yoyí ani hotových postav**, dokud si o to neřekne.
- GitHub a Claude mají mít stejnou verzi. Kdo do Claude nahrávat nemůže, řekne jí to.
- Před prací `git pull`, žádný force push, nepřepisovat hru starší kopií.
- Coiny jen z levelů, diamanty jen z Honičky. Úkol v levelu nesmí jít obejít. Boss má nejvýš 110 života.
- Všechny texty česky i anglicky, bez rodu, a musí přesně sedět s hrou. Zvuky potichu.
- Produkty mají mít na obrazovce nejvíc místa, žádné obří lišty, nic se nesmí posouvat jen o kousek.
- Repozitář je veřejný: nic tajného do něj nepsat. Co je tajné, řekne autorka přímo.
- Nové světy jen na její pokyn (další na řadě je Loutkové divadlo).

## Jak se hra staví

Zdroje jsou ve `zdroj/*.js`, stavba ve `zdroj/stavba/` (`pW.py`, `vloz.py`, `pKon.py`, `buildW.sh`). Stavba vychází ze starší verze hry **2026.12.29.22**, tu najdeš v historii gitu, a skripty mají cesty napevno (`/tmp/w9`, `/home/claude/zaloha`, `/home/claude/jojo-souboj`).

- Nejlepší je měnit `zdroj/*.js` nebo přidat úpravu na konec `pW.py` a hru znovu postavit. Ruční změnu v `index.html` by příští stavba přepsala.
- Kdo stavbu nerozchodí, může upravit přímo `index.html`, ale stejnou změnu musí zapsat i do `zdroj/` a poznamenat to v `PLAN.md`.
- Co se čte hned při startu (`nactiNavrhy`, `cistX`, `dejX`), nesmí používat `const` z pozdějšího místa v kódu. Na tom hra 30. 12. spadla.

## Zkoušky

Potřebují Python a Playwright s Chromiem, cesty mají taky napevno.

- **Vždycky před nahráním:** `python3 testy/start.py`, musí skončit CHYB 0.
- Po změně pohybu: `python3 testy/planovac.py '[]'`, potom `dolet_vse.py`, `rekvizity.py` a `hrac.py`.
- Odrážedla: `odrazy.py 0 169`. Zvuk: `hudba_vydrzi.py`. Rychlost kreslení: `plynulost.py`. Cíl a výhra: `finale.py`. Sbírání: `sbirani.py`. Zvuk točení: `toceni.py`. Provázky: `vystreleni.py`. Ukázky před levelem: `ukazky_vejdou.py 0`, `1` a `2` (tři displeje, jdou pustit najednou).
- Po změně obrazovek: `posouvani.py 402 874 100 rychle`, `editor_vejde.py`, `detail_vejde.py`, `stitky.py`.
- Obchod a editor: `akce.py`, `editor_body.py`, `vydani.py`.

## Nová verze

1. Zapsat ji do `PLAN.md` před „Další na řadě“.
2. Zvednout číslo verze na dvou místech: `VER` v `index.html` a soubor `verze.txt`. Musí být stejné, jinak hráči nedostanou aktualizaci.
3. Pustit `testy/start.py`, commitnout a nahrát na `main`. Web se přepne za pár minut.
4. Stejný `index.html` nahrát i do Claude.

## Zpětná vazba z hraní po .95 (autorka schválila body 1 až 5)

**Upřesnění vzhledu:** pozadí smí být 2D, ve všech světech. Ve 3D s efekty mají být herní rekvizity a vše na hracím poli. Nové 3D místnosti pro světy 2 až 17 se NEDĚLAJÍ. Malované (2D) rekvizity jsou hlavně ve světech 1 až 3, částečně 4 až 6.

1. HOTOVO (.96): dort v cíli, mravenci s kostkou, zvonečky, sodovka místo mléka.
2. HOTOVO (.97): Velká Metla bez stropu, krabička s nájezdem po zemi, obojí ve 3D.
3. HOTOVO (.98) **Balíčky** (celá hra): balíček se napne, roztrhne, vyletí světlo a věc se roztočí. Vzácnější má větší show.
4. HOTOVO (.99), obrázek poslaný **Noví nepřátelé ve světě 1:** šnek s donutem místo ulity a želé, které se zásahem rozdělí na dvě. Nejdřív poslat obrázek.
5. HOTOVO (.100 a .104): ve světě 1 jsou ve 3D všechny herní rekvizity (`zdroj/rekv1.js`, `rekv2.js`) a dárek k nové Cukrárně je zapnutý (`DAR1=1` v `zdroj/darky.js`).

**Dárek k novému světu 1 (přání autorky, udělat hned po bodu 5):** každý hráč jednou dostane krabičku s yoyem a balíček zdarma a hezkou tabulku, že svět 1 je nově udělaný, s tlačítkem začít ho znovu. Postup se nemaže.

**Dárek za registraci (přání autorky, spolu s dárkem k světu 1):** kdo si založí účet, dostane jednou 500 coinů a 5 diamantů a hra mu řekne, že jsou za registraci. Kdo už účet měl dřív, dostane je teď také a taky se to dozví.
- **Pravidla z 30. 12.:** žádné stopy po jízdě na podlaze v žádném levelu. Propast s kroužkem musí mít aspoň 23,5 m (`testy/propasti.py`). Nepřítele nesmí za hráče zabít něco jiného, šnek a mravenec s kostkou jsou na dvě trefy.
- **Švih provázkem** letí vždycky rovně ven a zpátky a vlní se jako lano, nikdy obloukem ani dokola. Provázky se liší efektem okolo. Barva na podlaze v Galerii může zůstat.

## Přestavba světů: stav a pravidla (od .110)
- Cukrárna je hotová celá. Muzeum je hotové celé (.113): 3D rekvizity levelů 2 až 10 jsou v `zdroj/kulisy2v.js` (`V2K` kreslí ve 3D, `V2D` zbytek na plátně). Další světy až na pokyn autorky.
- Požadavek autorky: v KAŽDÉM světě víc druhů nepřátel, na víc zásahů a každý se ničí jinou animací. Po prvním zásahu je nepřítel chvíli omráčený, aby šel dorazit.
- Nepřátelé Muzea a jejich rozpad: `zdroj/kulisy2.js` (`prv2`, `rozK2`, `nar2`), zkouška `testy/nepratele2.py`.
- Po levelu 10 se v obchodě odemkne Lízátko a provázek Vlasec (konec `pW.py`).
