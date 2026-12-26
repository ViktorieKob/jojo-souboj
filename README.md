# Jojo souboj

Mobilní arkáda s jojem na pódiu pod reflektorem. Houpeš roztočeným jojem do nepřátel, děláš triky, sbíráš jiskry a odemykáš další joja.

## Ovládání

- **Klepnutí:** roztočí jojo, nebo ho vrátí a roztočí znovu.
- **Tažení prstem:** hýbe rukou, jojo se houpe pod ní.
- **Kruh:** trik Kolem světa.
- **Švihnutí a puštění:** trik Střela.
- **Tlačítko dole:** speciál joja, nabíjí se jiskrami.
- Na počítači: šipky, mezerník (roztočit), C (kruh), X (Střela), V (speciál).

## Co ve hře je

- 12 joj ve 3D, každé má vlastní statistiky, povahu, speciál a 3 stupně
- 6 vzácností, každá má jiný efekt
- 6 nepřátel: Střep, Lucerna, Ozubec, Klec, Čepel, Magnet
- Levely, každý pátý má bosse
- Obchod a Zkušebna, kde jde jojo otáčet

Na začátku má hráč jen jojo První. Ostatní se odemykají levelem a kupují za coiny. Postup se ukládá jen v daném prohlížeči.

## Spuštění

Stačí otevřít `index.html`. Nic se neinstaluje. Písmo Outfit se načítá z Google Fonts, bez internetu se použije Arial.

## Kde se co mění

Všechno je v `index.html`, v části „DATA":

- `Y`: joja (síla, výdrž, provázek, velikost, Střela, jiskry, level, cena)
- `AB`, `PAS`: popisy speciálů a povah. Co dělají, je ve funkcích `cast`, `hit` a `step`.
- `FOE`: nepřátelé, `TIP`: nápověda k levelům, `BOSS`: jména bossů
- Tvary joj jsou v `SH`, vzory ve funkci `tex`, efekty vzácnosti ve funkci `aura`.

Obchod i hra čtou stejné hodnoty z funkce `stat`, takže čísla v obchodě vždy odpovídají hře.
