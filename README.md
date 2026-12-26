# YOYO

Mobilní arkáda s jojem na pódiu pod reflektorem. Roztočené jojo držíš přímo prstem a rozbíjíš s ním střepy. Provázek se táhne za ním: chytáš s ním do smyček, ale střepy ho umí přeříznout. **Jojo ničí, provázek je tvoje slabina.**

## Ovládání

- **Táhni prstem:** jojo jede přesně za prstem.
- **Obkruž nepřátele:** provázek se stáhne a chytí je.
- **Pusť prst:** jojo se vrátí, znovu se roztočí a provázek je zase celý.
- **Tlačítko dole:** speciál joja, nabíjí se jiskrami.

## Co ve hře je

- **Svět 1, Zákulisí:** 10 levelů s hvězdami. Každý přidá nejvýš jednu novinku a před ním běží živá ukázka tahu.
- **Triky:** Kolem světa, Střela, Spáč, Osmička, Cikcak a Spirála.
- **157 yoyí** ve 3D s vlastními statistikami, speciálem, efektem a 3 stupni.
- **40 provázků** s délkou, pevností, rychlostí návratu a přesahem smyčky, některé mají zvláštní vlastnost.
- **Zkušebna:** kombinování joj s provázky a roztáčení.

Postup se ukládá jen v daném prohlížeči.

## Spuštění

Stačí otevřít `index.html`. Nic se neinstaluje.

## Kde se co mění

Všechno je v `index.html`, v části „DATA": `Y` joja, `STR` provázky, `FOE` nepřátelé, `TRICK` triky, `LV` levely, `DEMO` ukázky. Obchod i hra čtou stejné hodnoty.

## Zkoušky

`zkousky/tri-hry.html` jsou tři starší zkušební verze hraní.

## Joja, provázky a balíčky

157 yoyí (část za levely, část jen ze Secretu, ostatní ke koupi) a 40 provázků v šesti raritách. Hodnoty joja se počítají ze vzácnosti (`BASE`), materiálu (`MAT`) a tvaru (`SHP`). Balíčky a jejich skutečné šance jsou v `PACK`.

Testovací režim s neomezenými coiny se odemyká tajným kódem v Nastavení, v kódu hry je jen jeho otisk. Po vypnutí se vrátí původní sbírka.

Jazyk (čeština nebo angličtina) a zvuk se přepínají v Nastavení. Čeština je přímo v datech, anglické texty jsou v `EN` a `DI`.

Při každé změně se zvedne `VER` v `index.html` a stejné číslo v `verze.txt`, podle toho hra na webu pozná novou verzi.

## Účet a ukládání postupu

Účet je společný s Mourkem a psí hrou (přezdívka a heslo, nebo Face ID). Postup YOYO má v databázi Supabase vlastní sloupec, viz `supabase/06_yoyo.sql`. Klíč ve hře je veřejný, k datům se dá dostat jen přes funkce databáze. Bez přihlášení se postup ukládá v zařízení.
