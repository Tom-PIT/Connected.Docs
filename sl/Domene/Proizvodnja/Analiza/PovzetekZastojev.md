<!-- app_route: /analytics/downtime-summary -->
<!-- app_label: Povzetek zastojev -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Domene/Proizvodnja/Analiza/PovzetekZastojev/ -->
<!-- canonical_source_title: Povzetek zastojev -->

# Povzetek zastojev

Stran **Povzetek zastojev** nudi pregled zabeleženih proizvodnih zastojev v izbranem časovnem obdobju. Omogoča prepoznavanje najpogostejših razlogov za zastoje, oceno njihovega vpliva ter spremljanje uspešnosti po organizacijskih enotah in opremi.

Do strani dostopate preko **Proizvodnja / Analiza / Povzetek zastojev** v [navigaciji](../../../Skupno/UI/Navigacija.md).

![Povzetek zastojev](../Images/DowntimeSummaryViewSL.png "Povzetek zastojev")

> [!TIP]
> Za celoten prikaz si oglejte video vodič **[Povzetek zastojev](https://www.youtube.com/watch?v=IdEsZkN2Wv0)**.

## Filtri
Za omejitev prikazanih podatkov uporabite filtre na levi strani.

### Tip
Določa način združevanja podatkov o zastojih:

- **Število** — število zabeleženih zastojev
- **Trajanje** — skupno trajanje zastojev

![Filter tipa](../Images/DowntimeSummaryTypeSL.png "Filter tipa")

### Od / Do
Izberite časovno obdobje, za katerega želite prikaz zastojev.

### Vrsta zastoja

Filter **Vrsta zastoja** omogoča filtriranje zastojev glede na to, ali so planirani ali neplanirani.

- **Vsi** – prikaže vse zastoje ne glede na njihov tip.
- **Planirani** – prikaže samo planirane zastoje.
- **Neplanirani** – prikaže samo neplanirane zastoje.

Podatek o tem, ali je zastoj planiran ali neplaniran, je določen v [**Oznake zastojev**](../Upravljanje/OznakeZastojev.md), kjer je za vsako oznako mogoče določiti, ali je planirana ali neplanirana.

### Organizacijske enote
Filtriranje rezultatov po eni ali več [organizacijskih enotah](../Upravljanje/OrganizacijskeEnote.md).

### Stvarni viri
Filtriranje zastojev glede na izbrano opremo ali delovna mesta.

## Postavitev strani in rezultati
Povzetek zastojev prikazuje dva ključna kazalnika:

| Kazalnik | Pomen |
|--------|-------|
| **Skupaj** | Skupno trajanje zastojev (vsota vseh izbranih dogodkov) |
| **Povprečno** | Povprečno trajanje posameznega zastoja |

Pod kazalniki je prikazan graf z razvrstitvijo zastojev (npr. električna okvara, mehanska okvara), ki vključuje:

- **Vrednosti** — dejansko trajanje zastojev po razlogih
- **Kumulativni odstotek** — delež posameznega razloga v skupnem času zastojev

Na dnu strani je podroben seznam, ki prikazuje:

- **naziv klasifikacije zastoja**
- pripadajoče **trajanje ali število**

## Primer

![Primer povzetka zastojev](../Images/DowntimeSummaryExampleSL.png "Primer povzetka zastojev")

V zgornjem primeru:

- izbran je način **Trajanje**
- skupni čas zastojev v izbranem obdobju znaša **52 min 13 s**
- povprečno trajanje posameznega zastoja je **17 min 24 s**
- zastoji so razdeljeni na tri tipe:
    - **Čiščenje (Cleaning)** — **25 min 52 s**
    - **Električna okvara (Electrical Failure)** — **13 min 37 s**
    - **Okvara stroja (Machine Failure)** — **12 min 42 s**
- graf in seznam prikazujeta enako razčlenitev po tipih zastojev (vključno s kumulativnim odstotkom)