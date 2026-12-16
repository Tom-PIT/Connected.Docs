<!-- app_route: /sitemap/maintenance -->
<!-- app_label: Domena Vzdrževanje -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Domene/Vzdrzevanje/ -->
<!-- canonical_source_title: Domena Vzdrževanje -->

# Vzdrževanje

Domena **Vzdrževanje** zagotavlja namenski delovni prostor za planiranje,
izvajanje in analizo vzdrževanja opreme. Združuje način definiranja
vzdrževalnih procesov, ustvarjanje in izvajanje nalogov ter merjenje
uspešnosti za stalno izboljševanje.

To domeno uporabljate za:

- planiranje preventivnega vzdrževanja in urnikov ponavljajočih se del
- izvajanje kurativnega vzdrževanja na podlagi prijavljenih napak
- spremljanje operacij, virov, vhodov in kontrolnih seznamov med vzdrževanjem
- pregled kazalnikov za oceno zanesljivosti in odzivnosti

Za dostop do domene **Vzdrževanje** pojdite na **Vzdrževanje** v [navigaciji](../../Skupno/UI/Navigacija.md).

![Zemljevid domene vzdrževanja](Images/MaintenanceDomainSitemapSL.png "Zemljevid domene vzdrževanja")

> [!NOTE]
> Razpoložljive domene so odvisne od konfiguracije in poslovnega modela
> posameznega podjetja.

## Kaj vključuje domena Vzdrževanje?

![Pregled domene vzdrževanja](Images/MaintenanceDomainOverviewV2SL.png "Pregled domene vzdrževanja")

Domena je strukturirana v funkcionalna področja za dnevno delo in analizo:

- [**Dokumenti**](#dokumenti) – ustvarjanje in upravljanje vzdrževalnih aktivnosti ter njihovega življenjskega cikla
- [**Upravljanje**](#upravljanje) – konfiguracija skupnih struktur in šifrantov, ki se uporabljajo pri vzdrževanju
- [**Analitika**](#analitika) – spremljanje uspešnosti in zanesljivosti z vgrajeno analitiko

## Dokumenti

Razdelek **Dokumenti** vsebuje vzdrževalne aktivnosti in njihov življenjski cikel:

- **[Vzdrževalni nalogi](Dokumenti/VzdrzevalniNalogi.md)** – definiranje in izvajanje planiranega ali kurativnega vzdrževanja na podlagi izbranega vzdrževalnega procesa in verzije. Podpira operacije, vire, vhode in preverjanja kakovosti.
- **[Izvedba](Dokumenti/IzvedbaVzdrzevanja.md)** – izvajanje aktivnih vzdrževalnih operacij, beleženje opravljenega dela in porabe materiala, izpolnjevanje kontrolnih listov kakovosti, beleženje dela ter ogled navodil.
- **[Urniki vzdrževanja](Dokumenti/UrnikiVzdrzevanja.md)** – konfiguracija ponavljajočih se vzorcev izvajanja (časovno ali na podlagi števcev), ki samodejno ustvarjajo vzdrževalne naloge.
- **[Prijavljene napake](Dokumenti/PrijavljeneNapake.md)** – zajem težav z opremo na terenu; iz prijavljenih napak se ustvarijo kurativni vzdrževalni nalogi.
- **[Koledar vzdrževanja](Dokumenti/KoledarVzdrzevanja.md)** – koledarski pogled planiranega in aktivnega vzdrževanja z možnostjo filtriranja po organizacijski enoti, virih in statusu naloga.
- **[Stanja števcev](Dokumenti/StanjaStevcev.md)** – konfiguracija delovnih časovnih oken in števcev uporabe (npr. kosi, metri, grami, ure), ki se uporabljajo v urnikih in vzdrževanju na podlagi števcev.

> [!TIP]
> Oglejte si [**Kako ustvariti vzdrževalni nalog**](Dokumenti/VzdrzevalniNalogiUstvarjanje.md) za vodnik po korakih za ustvarjanje teh dokumentov.

## Upravljanje

Konfiguracija skupnih struktur, ki se uporabljajo pri vzdrževanju.
Domena Vzdrževanje uporablja skupne šifrante, ki so deljeni s
[**Proizvodnjo**](../Proizvodnja/README.md).

![Upravljanje domene vzdrževanja](Images/MaintenanceDomainManagementSL.png "Upravljanje domene vzdrževanja")

- **[Procesi](../Proizvodnja/Upravljanje/Procesi.md)** – definicija korakov procesov in verzij, ki se uporabljajo za izvajanje vzdrževalnih operacij.
- **[Organizacijske enote](../Proizvodnja/Upravljanje/OrganizacijskeEnote.md)** – definicija operativnih enot (npr. vzdrževalni oddelki, servisne ekipe).
- **[Viri](../Viri/Upravljanje/Viri.md)** – upravljanje človeških in nečloveških virov (tehniki, orodja, oprema).
- **[Kontrolni seznami](../Kvaliteta/Upravljanje/KontrolneListe.md)** – ustvarjanje in kategorizacija kontrolnih seznamov, ki se uporabljajo med vzdrževalnimi operacijami.
- **[Konfiguracija](Upravljanje/KonfiguracijaVzdrzevanja.md)** – nastavitve vzdrževanja, na primer številčenje dokumentov.
- **[Sistematizacija delovnih mest](../Proizvodnja/Upravljanje/SistematizacijaDelovnihMest.md)** – vloge, ki jih lahko zaposleni opravljajo v vzdrževalnih in proizvodnih delovnih tokovih.
- **[Merske enote](../../Skupno/Upravljanje/MerskeEnote.md)** – merske enote, ki se uporabljajo pri vzdrževanju.
- **[Predloge za operacije](../Proizvodnja/Upravljanje/PredlogeZaOperacije.md)** – ponovno uporabni predlogi operacij, ki jih lahko vstavite v vzdrževalne procese.

Ti šifranti omogočajo vodenje vzdrževalnih tokov dela in izvajanja prek nalogov in urnikov.

> [!TIP]
> Oglejte si celoten seznam upravljanja: **[Kazalo upravljanja](../../KazaloUpravljanja.md)**.

## Analitika

Spremljanje uspešnosti in zanesljivosti s pomočjo vgrajene analitike.

![Analitika domene vzdrževanja](Images/MaintenanceDomainAnalyticsSL.png "Analitika domene vzdrževanja")

- **[Kazalniki vzdrževanja](Analiza/KazalnikiVzdrzevanja.md)** – kartice KPI in podrobni seznami za MTBF, čas zaznave napake, čas odprave napake, napor in razčlenitev obremenitev.

## Tipičen potek dela

### 1. Načrtovanje

Urniki samodejno ustvarjajo načrtovane vzdrževalne naloge. Prijavljene napake začnejo kurativno vzdrževanje.

### 2. Ustvarjanje naloga

Vzdrževalni nalog se ustvari na podlagi vzdrževalnega procesa in verzije.

### 3. Izvedba

Izvajalci izvajajo operacije v skladu z izbranim procesom. Beležijo se napor, vhodi, nečloveški viri in kontrolni seznami.

### 4. Zaključek

Nalogi prehajajo skozi stanja **V obdelavi → Aktiven → Zaprt**.

### 5. Analiza

Kazalniki vzdrževanja, kot sta MTBF in čas popravila, prikazujejo zanesljivost in odzivnost.

> [!NOTE]
> Podrobna poglavja za vsako stran (nalogi, urniki, napake, koledar, kazalniki)
> so na voljo in vsebujejo navodila po korakih. Ta stran služi kot pregled domene.

## Vzdrževanje in druge domene

| Območje | Interakcija |
|------|-------------|
| **[Logistika](../Logistika/README.md)** | Rezervni deli in materiali tečejo skozi logistiko. |
| **[Proizvodnja](../Proizvodnja/README.md)** | Delita procese, organizacijske enote, vire in kontrolne sezname. |
| **[Kvaliteta](../Kvaliteta/README.md)** | Kontrolni seznami, ki se uporabljajo med vzdrževalnimi operacijami. |
| **[Sistem](../Sistem/README.md)** | Zagotavlja nadzor dostopa in skupno konfiguracijo. |
| **[Stranke](../Stranke/README.md)** | Prijave so lahko povezane z vzdrževalnimi nalogi. |
| **[Viri](../Viri/README.md)** | Vzdrževalne aktivnosti porabljajo čas in razpoložljivost virov. |
