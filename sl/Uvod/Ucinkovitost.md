<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Uvod/Ucinkovitost/ -->
<!-- canonical_source_title: Izboljšanje učinkovitosti proizvodnje -->

# Izboljšanje učinkovitosti proizvodnje

Ta vodič v preprostih korakih pojasnjuje, kako spremljati proizvodno delo in izboljševati rezultate. Beležili boste izvedbo (porabljene materiale, izhode, izmet, zastoje, vložen trud) ter nato z jasnimi poročili in kazalniki KPI prepoznali ozka grla in določili, kaj je treba najprej izboljšati.

```mermaid
flowchart LR
  A[Definirajte oznake procesov] --> B[Izvedite zapis] --> C[Pregled KPI in povzetkov] --> D[Ukrepi na podlagi ugotovitev]
```

**Cilj:** beleženje dejanske izvedbe (poraba, izmet, zastoji, vložen trud) ter pregled kazalnikov KPI in povzetkov za prepoznavanje ozkih grl.

## Predpogoji

- Procesi in viri: **[Procesi](../Domene/Proizvodnja/Upravljanje/Procesi.md)**, **[Vhodi](../Domene/Proizvodnja/Upravljanje/Vhodi.md)**, **[Izhodi](../Domene/Proizvodnja/Upravljanje/Izhodi.md)**
- Klasifikacijske oznake: **[Oznake klasifikacije slabega kosa](../Domene/Proizvodnja/Upravljanje/OznakeKlasifikacijeSlabegaKosa.md)**, **[Oznake zastojev](../Domene/Proizvodnja/Upravljanje/OznakeZastojev.md)**
- Osebe in vloge: **[Nazivi delovnih mest](../Skupno/Upravljanje/NaziviDelovnihMest.md)**, **[Človeški viri](../Domene/Proizvodnja/Upravljanje/CloveskiViri.md)**
- (Neobvezno) Skladiščne lokacije za materiale: **[Skladiščne lokacije](../Domene/Proizvodnja/Upravljanje/SkladiscneLokacije.md)**

## Koraki

<!-- app_route: /management/processes -->
<!-- app_label: Procesi -->

### 1. Določite procese in standarde
- Odprite **[Procesi](../Domene/Proizvodnja/Upravljanje/Procesi.md)** in določite operacije, vhode, izhode ter pričakovane čase cikla.
- Preverite, da so **[Vhodi](../Domene/Proizvodnja/Upravljanje/Vhodi.md)** in **[Izhodi](../Domene/Proizvodnja/Upravljanje/Izhodi.md)** definirani za vse materiale in izdelke.

![Seznam vhodov](../Domene/Proizvodnja/Images/InputsListSL.png "Seznam vhodov")

> [!NOTE]
> Jasno definirani procesi omogočajo natančne izračune porabe in učinkovitosti med izvedbo.

<!-- app_route: /production.management -->
<!-- app_label: Upravljanje proizvodnje -->

### 2. Pripravite oznake in vire
- Dodajte **[Oznake klasifikacije slabega kosa](../Domene/Proizvodnja/Upravljanje/OznakeKlasifikacijeSlabegaKosa.md)** za izmet, popravila in težave s kakovostjo.
- Dodajte **[Oznake zastojev](../Domene/Proizvodnja/Upravljanje/OznakeZastojev.md)** za zaustavitve opreme in zamude.
- Preverite **[Človeške vire](../Domene/Proizvodnja/Upravljanje/CloveskiViri.md)** in **[Stvarne vire](../Domene/Proizvodnja/Upravljanje/StvarniViri.md)** po potrebi.

![Seznam oznak klasifikacije slabega kosa](../Domene/Proizvodnja/Images/LossClassificationTagsSL.png "Seznam oznak klasifikacije slabega kosa")

> [!TIP]
> Seznam oznak naj bo kratek in smiseln, da lahko operaterji hitro izberejo ustrezen razlog.

<!-- app_route: /production-orders/execution -->
<!-- app_label: Izvedba -->

### 3. Beleženje izvedbe
- Uporabite **[Izvedbo](../Domene/Proizvodnja/Dokumenti/Izvedba.md)** za beleženje:
    - porabljenih materialov
    - proizvedenih izhodov
    - izmeta (slabih kosov/popravkov) z razlogi
    - zastojev z razlogi
    - vloženega truda (delovni čas)

![Beleženje izvedbe](../Domene/Proizvodnja/Images/ExecutionProductionScreenSL.png "Beleženje izvedbe")

> [!TIP]
> Uporabite **Povezane dokumente** v proizvodnih nalogih za sledenje porabi po nalogu, nato primerjajte zabeleženo porabo z **[Zalogo](../Domene/Logistika/Pregledi/Zaloga.md)** in dokumenti premikov (**[Medskladiščni promet](../Domene/Logistika/Dokumenti/MedSkladiscniPromet.md)**, **[Premakni serijsko številko](../Domene/Logistika/Dokumenti/PremakniSerijskoStevilko.md)**), da potrdite razlike in ugotovite vzroke.

<!-- app_route: /sitemap/production.analytics -->
<!-- app_label: Analiza proizvodnje -->

### 4. Pregled kazalnikov KPI in povzetkov
- Odprite analize za oceno učinkovitosti:
    - **[Kazalniki proizvodnje](../Domene/Proizvodnja/Analiza/KazalnikiProizvodnje.md)** — pregled pretoka, učinkovitosti in kakovosti
    - **[Povzetek slabih kosov](../Domene/Proizvodnja/Analiza/PovzetekSlabihKosov.md)** — izmet in popravki po razlogih in obdobjih
    - **[Povzetek zastojev](../Domene/Proizvodnja/Analiza/PovzetekZastojev.md)** — zastoji opreme po razlogih in trajanju
    - **[Povzetek stroja](../Domene/Proizvodnja/Analiza/PovzetekStroja.md)** — učinkovitost po stroju/liniji
    - **[Slabi kosi organizacijskih enot](../Domene/Proizvodnja/Analiza/SlabiKosiOrganizacijskihEnot.md)** — izmet po organizacijskih enotah
    - **[Zastoji organizacijskih enot](../Domene/Proizvodnja/Analiza/ZastojiOrganizacijskihEnot.md)** — zastoji po organizacijskih enotah

![Povzetek slabih kosov](../Domene/Proizvodnja/Images/LossSummaryViewSL.png "Povzetek slabih kosov")

> [!TIP]
> - Filtrirajte po časovnem obdobju in enoti ter primerjajte najpogostejše razloge za določanje prioritet izboljšav.
>
> - Za vpogled v stroške:
>   - V seznamu zaključenih **[Proizvodnih nalogov](../Domene/Proizvodnja/Dokumenti/ProizvodniNalogi.md)** preglejte strošek na enoto s puščicami, ki prikazujejo spremembo glede na prejšnji nalog.
>   - Odprite **[Stroški delovnih postavk](../Domene/Viri/Pregledi/StroskiOpravil.md)** za primerjavo trendov stroškov na enoto po nalogih in pregled razčlenitve stroškov materiala, truda in stroškov z grafi (strošek, porazdelitev, učinkovitost).

### 5. Ukrepajte na podlagi ugotovitev
- Posodobite procesne standarde ali usposabljanje, če se pogosto pojavljajo enaki razlogi za izmet.
- Načrtujte vzdrževanje ali prilagodite planiranje ob ponavljajočih se zastojih.
- Prilagodite tok materiala ali skladiščne lokacije, če so odstopanja porabe velika.

> [!TIP]
>
> - Poenostavite vnos podatkov (prednastavljene oznake, privzete vrednosti) za večjo sprejetost med operaterji.
> - Kazalnike KPI pregledujte redno (npr. tedensko); ukrepajte po eno izboljšavo naenkrat.
> - Oznake četrtletno preglejte, združite podvojene in ohranite razloge uporabne.

## Primer: Izboljšanje učinkovitosti na pakirni liniji

Srednje velika pakirna enota je zaznala visok izmet in pogoste kratke zastoje.

1. Določitev procesov in oznak
    - Nastavili so pričakovani čas na enoto/serijo v operacijah, definiranih na **[Človeških virih](../Domene/Proizvodnja/Upravljanje/CloveskiViri.md)** in **[Stvarnih virih](../Domene/Proizvodnja/Upravljanje/StvarniViri.md)**; zagotovili so, da so vsi **[Vhodi](../Domene/Proizvodnja/Upravljanje/Vhodi.md)**/**[Izhodi](../Domene/Proizvodnja/Upravljanje/Izhodi.md)** nastavljeni.
    - Ustvarili so jedrnate oznake: Izmet = »Napačen tisk etikete«, »Napaka tesnjenja«; Zastoji = »Zagozditev tiskalnika«, »Menjava folije«.
2. Beleženje izvedbe en teden
    - Operaterji so v **[Izvedbi](../Domene/Proizvodnja/Dokumenti/Izvedba.md)** beležili porabljeno folijo in etikete, izhode ter razloge za izmet/zastoje po serijah.
3. Pregled kazalnikov KPI in povzetkov
    - **[Povzetek slabih kosov](../Domene/Proizvodnja/Analiza/PovzetekSlabihKosov.md)** je pokazal 3,2 % izmeta zaradi »Napačnega tiska etikete« v popoldanski izmeni.
    - **[Povzetek zastojev](../Domene/Proizvodnja/Analiza/PovzetekZastojev.md)** je izpostavil pogoste »Zagozditve tiskalnika« v skupnem trajanju 2,4 ure na teden.
    - Preverili so trende stroškov na enoto v **[Stroških delovnih postavk](../Domene/Viri/Pregledi/StroskiOpravil.md)** in v seznamu zaključenih **[Proizvodnih nalogov](../Domene/Proizvodnja/Dokumenti/ProizvodniNalogi.md)** za potrditev vpliva materialnih stroškov.
4. Ukrepanje
    - Usposobili so operaterje za pravilno poravnavo etiket; zamenjali so obrabljene valje tiskalnika.
    - Prilagodili so oskrbo, da so role folije predhodno pripravljene, kar je zmanjšalo čas menjav.
5. Preverjanje rezultatov
    - Naslednji mesec: izmet se je zmanjšal na 1,1 %, zastoji zaradi zagozditve za 60 %. Pretok se je izboljšal za 8 %.

------
