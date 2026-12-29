# YOYO

Mobilní arkáda s yoyem na pódiu pod reflektorem. Roztočené yoyo držíš přímo prstem a rozbíjíš s ním střepy. Provázek se táhne za ním: chytáš s ním do smyček, ale střepy ho umí přeříznout. **Yoyo ničí, provázek je tvoje slabina.**

## Ovládání

- **Táhni prstem:** yoyo jede přesně za prstem.
- **Obkruž nepřátele:** provázek se stáhne a chytí je.
- **Pusť prst:** yoyo se vrátí, znovu se roztočí a provázek je zase celý. Vrátí se i samo, když se provázek celý odvine.
- **Tlačítko dole:** speciál yoya, nabíjí se jiskrami.

## Co ve hře je

- **Šest světů po 10 levelech:** rozbité střepy musíš donést zpátky, než dojdou otáčky. Desátý level je souboj s yoyem světa.
- **Triky:** Kolem světa, Střela, Spáč, Osmička, Cikcak a Spirála.
- **169 yoyí** ve 3D s vlastními statistikami, speciálem, efektem a 3 stupni.
- **72 provázků** s délkou, pevností, rychlostí návratu a přesahem smyčky, některé mají zvláštní vlastnost.
- **Zkušebna:** kombinování yoyí s provázky a roztáčení.

Postup se ukládá do účtu, bez přihlášení jen v daném prohlížeči.

## Spuštění

Stačí otevřít `index.html`. Nic se neinstaluje.

## Kde se co mění

Všechno je v `index.html`, v části „DATA": `Y` yoya, `STR` provázky, `FOE` nepřátelé, `TRICK` triky, `LV` levely, `DEMO` ukázky. Obchod i hra čtou stejné hodnoty.

## Zkoušky

`zkousky/tri-hry.html` jsou tři starší zkušební verze hraní.

## Yoya, provázky a balíčky

169 yoyí (odemykají se do obchodu postupně podle levelu, část jen ze Secretu, yoyo světa za celý svět) a 72 provázků v šesti raritách. Ultra jsou jen titanová, odrážejí barevné reflektory (`tl`). Hodnoty yoya se počítají ze vzácnosti (`BASE`), materiálu (`MAT`) a tvaru (`SHP`). Balíčky a jejich skutečné šance jsou v `PACK`.

Testování (coiny, yoya, provázky, balíčky, světy, levely, triky, výhra jedním klepnutím, nový hráč) se odemyká tajnými kódy v Nastavení. V kódu hry jsou jen jejich otisky (`KEYS`). Skutečný postup leží stranou a testování ho nemění.

Jazyk (čeština nebo angličtina) a zvuk se přepínají v Nastavení. Čeština je přímo v datech, anglické texty jsou v `EN` a `DI`.

Při každé změně se zvedne `VER` v `index.html` a stejné číslo v `verze.txt`, podle toho hra na webu pozná novou verzi.

## Účet a ukládání postupu

Účty YOYO jsou samostatné, s Mourkem ani psí hrou se nemíchají (přezdívka a heslo, nebo Face ID). V databázi mají vlastní tabulky `yoyo_hraci`, `yoyo_relace`, `yoyo_klice` a vlastní funkci pro Face ID, viz `supabase/09_yoyo_ucty.sql` a `supabase/functions/klic-yoyo`. Klíč ve hře je veřejný, k datům se dá dostat jen přes funkce databáze. Bez přihlášení se postup ukládá v zařízení.

## Mapa světů

Číslo levelu je vzor na povrchu yoya. Vzhled každého světa je v `WST`: vzor (vrstevnice, linky, vlny), tvar a barvy. Číslice se přepočítají na vzdálenost od obrysu a vzor z ní kreslí shader. Každý svět má vlastní písmo a způsob, jakým je číslo v yoyu udělané (`PIS`): vrstevnice, broušená rytina, sníh v ledu.

Podlaha na hlavní stránce je zrcadlo (`odraz`): odráží točící se yoyo i světla, každý svět jinak silně (`ZRC`).

## Jak se hraje na body

Tah začíná přiložením prstu a končí návratem yoya. Každý další střep v jednom tahu se násobí (2×, 3×, nejvýš 10×), za každých 5 je coin navíc. Obtížnost levelů je v `LV`: `sp` rychlost střepů, `hs` jak rychle jdou po provázku, `hunt` kolik jich po něm jde, `tv` podíl tvrdých střepů, `dr` jak často ve tmě přilétají další.

Provázek: `cm` délka tahu, `pev` kolik naříznutí vydrží, `pru` pružnost (natažení na konci a rychlost návratu). Yoyo: `dmg` síla, `fs` rychlost, `size` velikost, `dur` za kolik sekund tahu dojdou otáčky (unavené yoyo zasahuje slaběji, návratem se roztočí).

## Editor yoyí

Po zadání tajného kódu přibude jako dlaždice na hlavní stránce. Rozdělané yoyo se při odchodu samo uloží a návrat pokračuje na stejném místě (`edSchovej`, `edOpen`). Yoyo se skládá z tvaru, materiálu, podkladu, až tří vrstev vzoru a tahů prstem (`cistN`, `texV`). Návrhy jsou v zařízení a na webu v tabulce `yoyo_navrhy` (`supabase/07_yoyo_navrhy.sql`). Ukládat a pouštět je do hry smí jen účet s právem `tvurce` v tabulce `yoyo_hraci`, číst vystavená yoya může každý.

Editor ukazuje všechna yoya ve hře. Vlastní návrh nese všechna data v sobě. Původní yoyo má „úpravu" (`typ: 'u'`, řádek `n_zz…` ve stejné tabulce), která přepíše data z `J(…)`. Další pole obou: `h` ručně nastavené hodnoty, `ob` obchod (0 ne, 1 coiny, 2 diamanty), `di` cena v diamantech, `om`/`on` odměna za level nebo svět, `bl` balíčky, `kd` období (od, do, každý rok), `smz` smazané, `jm` platí jen u mě. „Jen u mě" změní hru jen v mém zařízení, „Pustit všem" ji pošle všem hráčům.

## Výstavka

Vlastní sbírka na otočném pódiu (`vUI`, `drawVys`): jen to, co hráč opravdu vlastní (půjčené testovacími kódy ne). Porovnává s tím, s čím hraje, a říká, k čemu se kousek hodí. `NA` a `MEZ` určují, co rozhoduje v kterém světě; pro Svět 1 je to síla a pevnost, změřeno hrou s robotem. Každý nový svět dostane svůj řádek.

## Světy na šňůře

Všechny světy visí na jedné dlouhé šňůře (`drawMap`, `mAt`). Tažení za yoyo otáčí levely, tažení za šňůru přejíždí mezi světy, sousedé mizí za horizontem. Každý svět vypadá přesně jako yoyo, které za něj hráč dostane (`WD[].y`, `wst`), proto každý nový svět potřebuje vlastní tvar, barvy a vzor.


Provázky se upravují stejně (`typ: 's'`, u původních `o` = jejich id), stopy, světla a zrcadla mají `typ: 'k'` a `k` = `st`, `sv` nebo `po`. Kostka (`losuj`) vymyslí celou věc v dané raritě, `cenaSama` spočítá cenu z hodnot, materiálu a vlastnosti (`au` = cena se počítá sama).

## Dones domů (hlavní levely)

Data jsou v `LVD`, ceny v otáčkách v `DC`, ukázky novinek v `DN` a jejich levely v `NOV`. Běží to na motoru volného točení, příznak je `G.dd`. Yoyo vylétá vždycky ze středu scény k prstu (`stred`, `doStredu`), a tam se yoyo vrací. Rozbité střepy se navléknou na provázek (`ddSeber`) a počítají se po návratu (`ddDomu`), při ztrátě se vrátí na scénu (`ddZtrata`). Otáčky během tahu nic nedoplní, nové dá až návrat. Tahů je kolik chci, tlačí na mě čas (`D.cas`) a tři životy. Střepy a hejna přilétají pořád (`ddHejno`, `ddPrilet`), každých 5 donesených najednou dá jeden navíc. Hvězdy jsou v `sv.sd`, režim levelů v `sv.mo`: 0 Dones domů, 1 volné točení, 2 kreslené tahy.

Cíle levelu jsou v `LVD`: `cil` střepy, `sv` světla (`zh` zhasínají), `pk` poklady, `ne` nepřátelé, `kl` uvězněné poklady (`zam` chce klíč, `ryc` praská jen od rychlého yoya). Kombinovat jdou libovolně, stav počítá `ddCile`. Světla řeší `ddSvetla`: při svícení útočí střepy (`e.ut`), rozbité před dosvícením dávají bonus, překřížená smyčka kolem světla ho na 6 vteřin zrychlí třikrát (`ddZrychli`), dosvítit se musí vždycky. Poklady a klece jsou v `ddVeci`, nepřátelé světů v `ddNepr`. Plán všech světů je v `SVETY.md` v soukromém repozitáři `yoyo-rozpis`.

Zákon světa platí ve všech jeho levelech: `tma` (`ddTma`, `ddSvit`), `zr` odraz (`ddOdraz`), `mr` mráz (`ddMraz`). Nový svět dostane svůj příznak v `LVD` a svou funkci.

Každý desátý level je souboj s yoyem světa (`ddBoss`). Útoky světů jsou v `BUT`: Reflektor výpad a paprsky, Zrcadlovka výpad s odrazem a velký kruh, Vločka rampouchy, mrazivá vlna a výpad. Zasáhnout jde jen po útoku, když zezlátne. Nový svět dostane svůj řádek v `BUT`.

## Levely na tahy

Data jsou v `LVH`, novinky s ukázkami v `HNV`, triky v `HT`. Kreslení čáry je v `hKresb`, tvary v ní pozná `hTvary`. Jeden krok letu počítá `hKr` a nic nekreslí, takže se dá level ověřit i bez obrazovky. Co dělají vlastnosti yoya, je v `hSt`, speciály v `ABH` a `hSpec`, stálé vlastnosti v `PASH`, efekty provázků v `SFH`. 3D tělesa jsou v `TELA` (díly: kov, sklo, smalt, světlo), kreslí je `zScena` jedním průchodem do vlastního WebGL plátna a bez WebGL se použije plochá kresba `hKus`. Hvězdy se ukládají do `sv.sh`. Kreslené tahy i původní volné točení (`LVT`) se zapnou v Nastavení.

## Arkáda

Tři hry jsou v bloku `ARKÁDY`: seznam `ARK`, bonusy `ABO`, krok `aStep`, kresba `aKresli`, zásah `aZas`, návod `aKarta`. Co v nich dělají speciály a stálé vlastnosti, je v `ABA` a `PASA`. Rekordy leží v `sv.ar.r` pod čísly 3 až 5. Stopy, světla a zrcadla do obchodu jsou v `KOS`, ceny podle rarity v `KCEN`.
