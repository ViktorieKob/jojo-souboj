# Jojo souboj

Jednoduchá arkáda na mobil. Jojo je uprostřed, ze všech stran se k němu blíží věci, které provázek nesnáší, a ty je sestřeluješ.

## Ovládání

- **Švihnutí nebo klepnutí:** jojo tím směrem vyletí a vrátí se.
- **Nakreslený kruh:** smete všechno v dosahu. Nabíjí se trefami.
- Na počítači fungují šipky (hod) a mezerník (kruh).

## Co ve hře je

- 12 joj, liší se dosahem, rychlostí, velikostí a většinou i schopností
- 4 druhy nepřátel: nůžky, uzel, mol, klubko
- 3 světy, každý s bossem
- Zkušebna, kde se nedá prohrát, s přepínáním pohledu z boku a zepředu

## Spuštění

Stačí otevřít `index.html` v prohlížeči. Nic se neinstaluje. Písmo Outfit se načítá z Google Fonts, bez internetu se použije Arial.

## Kde se co mění

Všechno je v `index.html`, v části „Data hry":

- `YO`: joja (barva, dosah, rychlost, velikost, schopnost)
- `FOES`: nepřátelé (rychlost, počet zásahů, od kterého světa chodí)
- `WORLDS`: světy (barva pozadí, počet zásahů do bosse, jméno bosse)

Znaky na jojech jsou v `PAT`, tvary z boku v `PRO`.
