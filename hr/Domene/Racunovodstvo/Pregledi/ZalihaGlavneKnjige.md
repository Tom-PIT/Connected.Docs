<!-- app_route: /accounting/ledger/views/stock -->
<!-- app_label: Zaliha -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/hr/Domene/Racunovodstvo/Pregledi/ZalihaGlavneKnjige/ -->
<!-- canonical_source_title: Zaliha -->

# Zaliha

Pregled **Zaliha** prikazuje **financijski prikaz vrijednosti zaliha** u određenom trenutku, na temelju **proknjiženih temeljnica povezanih sa zalihom**. Prikazuje **novčanu vrijednost zaliha**, a ne fizičke količine.

Ovo je **analitički pregled samo za čitanje** namijenjen računovodstvu i izvještavanju.

Ovom pregledu pristupate odabirom **Računovodstvo / Glavna knjiga / Pregledi / Zaliha** u [navigaciji](../../../Zajednicko/UI/Navigacija.md).

![Zaliha u glavnoj knjizi](../Images/StockViewLedgerHR.png "Zaliha u glavnoj knjizi")

> [!NOTE]  
> Ovaj pregled prikazuje **vrednovanje zaliha temeljeno na glavnoj knjizi** i odvojen je od pregleda zaliha u domeni Logistika.

## Kako se ovaj pregled koristi

Pregled Zaliha obično se koristi za:

- Pregled **financijske vrijednosti zaliha** na određeni datum
- Provjeru knjiženja vezanih uz zalihe u glavnoj knjizi
- Podršku izvještavanju na kraju razdoblja i usklađivanju
- Usporedbu vrijednosti zaliha na različite datume

Iznosi se izračunavaju iz **proknjiženih kretanja zaliha** i pripadajućih temeljnica.

## Datumsko vrednovanje

Kalendar na vrhu zaslona omogućuje odabir određenog datuma.

- Odabrani datum određuje **datum vrednovanja**
- Promjenom datuma ponovno se izračunava vrijednost zaliha **na taj dan**
- Uzimaju se u obzir samo knjiženja **do uključivo odabranog datuma**

Tako možete pregledati povijesne vrijednosti zaliha i usporediti razdoblja.

## Filtri

Filtri s lijeve strane omogućuju sužavanje prikaza:

- **Odabir datuma (kalendar)** – postavlja datum vrednovanja zaliha.
- **Pogled** – filtrira prema vrsti materijala:
    - Proizvodi
    - Poluproizvodi
    - Sirovine
    - Pomoćni materijal
- **Filter oznaka** – filtrira materijale prema dodijeljenim oznakama.

## Sažeti prikazi

Na vrhu pregleda sažeti prikazi prikazuju:

- **Ukupni iznos** – ukupna vrijednost zaliha na odabrani datum.
- **Ukupni iznos po vrsti materijala** – zbirna vrijednost po vrsti materijala.

## Sadržaj popisa

Popis prikazuje:

- **Materijal** – šifra i naziv materijala.
- **Iznos** – vrijednost materijala u glavnoj knjizi na odabrani datum.

Klikom na **naziv materijala** otvara se odgovarajući zapis [**Pogled na zalihe prema materijalu**](../../Logistika/Pogledi/Zaliha.md#pogled-na-zalihe-prema-materijalu) (u domeni Logistika).

> [!NOTE]  
> Budući da je ovaj pregled temeljen na glavnoj knjizi, vrijednosti se mogu razlikovati od zaliha u logistici ako knjiženja nedostaju, kasne ili nisu potvrđena.

## Izbornik

Izbornik na stranici nudi dodatne radnje.

Dostupne radnje:

- **Izvoz stanja zaliha po prosječnom iznosu**

Pojedinosti o radnjama izbornika potražite u [**Radnje izbornika**](../../../Zajednicko/Koncepti/RadnjeIzbornika.md).
