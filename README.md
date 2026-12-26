# Jojo souboj

Mobilní arkáda s jojem na pódiu pod reflektorem. Roztočené jojo držíš přímo prstem, narážíš s ním do nepřátel a provázkem, který se táhne za ním, je chytáš do smyček.

## Ovládání

- **Táhni prstem:** jojo jede přesně za prstem.
- **Obkruž nepřátele:** provázek se stáhne a chytí je.
- **Pusť prst:** jojo se vrátí po provázku a znovu se roztočí.
- **Tlačítko dole:** speciál joja, nabíjí se jiskrami.
- Na počítači: šipky, mezerník (návrat), V (speciál).

## Triky

Kolem světa, Střela, Spáč, Osmička, Cikcak a Spirála. Jsou to tvary, které kreslíš jojem, a přibývají s koly.

## Co ve hře je

- 12 joj ve 3D, každé má vlastní statistiky, povahu, speciál, jiskření a 3 stupně
- 6 vzácností, každá má jiný efekt
- 5 nepřátel: Střep, Lucerna, Klec, Ozubec a Čepel. Co je červené, toho se nedotýkej.
- Stále těžší kola na jedné ploše, na začátku krátký úvod
- Obchod a Zkušebna. Ve Zkušebně jde jojo roztočit rychlým tahem shora dolů , ťukáním přibrzdit a podržením prstu zastavit. Čím rychleji se točí, tím víc se vzorek slévá.

Joja se odemykají dosaženým kolem a kupují za coiny. Postup se ukládá jen v daném prohlížeči.

## Spuštění

Stačí otevřít `index.html`. Nic se neinstaluje.

## Kde se co mění

Všechno je v `index.html`, v části „DATA": `Y` joja, `AB` a `PAS` speciály a povahy, `FOE` nepřátelé, `TRICK` triky, `FXY` jiskření, `GUIDE` kroky úvodu. Obchod i hra čtou stejné hodnoty z funkce `stat`.

## Zkoušky

`zkousky/tri-hry.html` jsou tři starší zkušební verze hraní: Turnaj, Cesta nahoru a Zloději světla.
