<!-- app_route: /warehouse/documents/inters --> 
<!-- app_label: Med-skladiščni promet --> 
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Domene/Logistika/Dokumenti/MedSkladiscniPromet/ --> 
<!-- canonical_source_title: Med-skladiščni promet -->

# Med-skladiščni promet

Dokument **Med-skladiščni promet** se uporablja za prenos materialov iz enega skladišča v drugo. Uporaben je, kadar je potrebno zalogo premakniti med lokacijami — na primer prenos artiklov iz **glavnega skladišča** v **centralno skladišče** ali prenos **komponent** v oddaljeno skladišče.

Postopek prenosa omogoča skeniranje ali iskanje materialov, izbiro ciljnega [skladišča](../Upravljanje/Skladisca.md) in [lokacije](../Upravljanje/Lokacije.md) ter prilagajanje količin, ki se prenašajo. Ob objavi dokumenta se stanje zaloge samodejno posodobi v obeh skladiščih, kar zagotavlja pravilne količine na vsaki lokaciji.

> [!TIP]
> Za celovit prikaz si oglejte video vodič **[Med-skladiščni promet](https://www.youtube.com/watch?v=xtyKDh7_qgI)**.

Za dostop do dokumentov **Med-skladiščnega prometa** pojdite na **Logistika / Dokumenti / Med-skladiščni promet** v [navigaciji](../../../Skupno/UI/Navigacija.md).

## Seznam dokumentov med-skladiščnega prometa

Stran **Med-skladiščni promet** prikazuje vse dokumente prenosa. Dokument lahko poiščete z iskalnikom ali uporabite filtre v levem stranskem meniju:

- **Datumi dokumentov**
- **Pogled**  
    - *Osnutki* — dokumenti, ki še niso objavljeni  
    - *Potrjeni* — potrjeni in zaključeni prenosi
- **Avtor**
- **Izvorno skladišče**
- **Končno skladišče**

Barvni indikator ob dokumentu prikazuje njegovo stanje:

- **Zelena** — objavljeno  
- **Siva** — osnutek

S klikom na dokument odprete njegov podroben pregled.

![Med-skladiščni promet](../Images/InterWarehouseSL.png)

## Polja

<details open markdown="1">
<summary><strong>Dokument</strong></summary>

| Polje | Opis |
|------|------|
| [**Šifra**](../../../Skupno/UI/SifreDokumentov.md) | Sistemsko generiran enolični identifikator dokumenta med-skladiščnega prometa. |
| **Datum dokumenta** | Datum, ko je prenos zabeležen. |
| [**Izvorno skladišče**](../Upravljanje/Skladisca.md) | Skladišče, iz katerega bodo materiali odstranjeni. |
| [**Končno skladišče**](../Upravljanje/Skladisca.md) | Skladišče, v katerem bodo materiali prevzeti. |
| **Postavke** | Dodatne postavke, povezane z dokumentom. |

</details>

<details markdown="1">
<summary><strong>Postavke</strong></summary>

| Polje | Opis |
|------|------|
| [**Material**](../../Sredstva/Materiali/README.md) | Material, ki se prenaša ([izdelek](../../Sredstva/Materiali/Izdelki.md), [polizdelek](../../Sredstva/Materiali/Polizdelki.md), [surovina](../../Sredstva/Materiali/Surovine.md) ali [repro material](../../Sredstva/Materiali/ReproMateriali.md)). |
| **Serijska številka** | Serijska številka enote, ki se prenaša. |
| **Datum do** | Datum poteka (za materiale z rokom uporabe). |
| [**Izvorna lokacija**](../Upravljanje/Lokacije.md) | Skladiščna lokacija v izvor­nem skladišču. |
| [**Končna lokacija**](../Upravljanje/Lokacije.md) | Skladiščna lokacija, kamor bo material shranjen. |
| **Količina** | Količina, ki se prenaša. |

</details>

## Dejanja

### Ustvariti dokument med-skladiščnega prometa

Kliknite [akcijski gumb](../../../Skupno/UI/AkcijskiGumb.md), da ustvarite nov dokument med-skladiščnega prometa.

1. Kliknite **Novo**, nato izberite **Izvorno skladišče** in **Ciljno skladišče**.

    ![Nov med-skladiščni promet](../Images/InterWarehouseNewSL.png)

2. V razdelku **Postavke** skenirajte ali vnesite **serijsko številko**, **EAN** ali **ime materiala**.  
    - Če obstaja samo eno ujemanje → podatki se samodejno izpolnijo.  
    - Če obstaja več ujemanj → prikaže se seznam za izbiro:

    ![Rezultati iskanja](../Images/InterWarehouseSearchResultsSL.png)

3. Izberite pravilno postavko, sistem pa samodejno izpolni vsa polja.
4. Po potrebi prilagodite **Končno lokacijo** ali **Količino**.

    ![Podrobnosti prenosa](../Images/InterWarehouseDetailsSL.png)

5. Kliknite **Shrani**, da shranite postavko. Po potrebi dodajte nove postavke (ponovite korak 2).
6. Kliknite **Shrani** v zgornjem levem kotu, da shranite dokument.
7. Ko je fizični prenos v ciljnem skladišču zaključen, odprite osnutek in kliknite **Objavi**, da potrdite premik zaloge.

Novo ustvarjen dokument se prikaže med **Osnutki**. Po objavi se premakne med **Objavljene** in zaloga se takoj posodobi.

#### Postavke

Vsak dokument vsebuje razdelek **Postavke**, kamor lahko vnesete dodatne komentarje ali informacije o transakciji. Postavke se shranijo skupaj z dokumentom in so vidne tako v osnutku kot v objavljeni različici.

### Premakniti del zahtevka za material

Med-skladiščni promet lahko ustvarite iz [**zahtevka za material**](../../Proizvodnja/Dokumenti/ZahteveZaMaterial.md). Njegove vrstice so navedene pod skupino **Postavke zahtevka še niso prenesene**. V enem dokumentu lahko premaknete samo nekatere materiale. Preostanek ostane na zahtevku za poznejši prenos.

1. Odprite dokument med-skladiščnega prometa.
2. Kliknite material, ki ga želite premakniti.
3. Izberite lokacijo, s katere želite material premakniti.
4. Shranite.

Premaknjeni material se prikaže na dnu dokumenta pod skupino **Brez nadrejenega dokumenta**. Materiali, ki niso premaknjeni, ostanejo na vrhu pod skupino **Postavke zahtevka še niso prenesene**.

### Ustvariti med-skladiščni promet iz proizvodnega naloga

Med-skladiščni promet lahko ustvarite iz [**proizvodnega naloga**](../../Proizvodnja/Dokumenti/ProizvodniNalogi.md#povezani-dokumenti), da materiale, potrebne za proizvodnjo, prenesete na proizvodno območje.

1. Odprite proizvodni nalog in pojdite na razdelek **Povezani dokumenti**.
2. Izberite **+ Prazen med-skladiščni promet**.
3. Izberite vse ali nekatere materiale ter vnesite lokacijo in količino za vsakega.
4. Kliknite **Objavi**.
5. Po potrebi ponovite korake od 2 do 4 za druge materiale.

<!-- TODO: Potrdite slovenske oznake gumbov »+ Prazen med-skladiščni promet« in »Objavi« na zaslonu. -->

Vhodi proizvodnega naloga so v dokumentu prikazani pod skupino **Še ni prenešeno**.

Na primer: proizvodni nalog za eno mizo potrebuje 1 mizno ploščo, 4 noge in 10 vijakov:

1. Ustvarite prvi dokument med-skladiščnega prometa in premaknite 10 vijakov in 2 nogi.
2. Ustvarite drugi dokument med-skladiščnega prometa iz istega proizvodnega naloga. Pod skupino **Še ni prenešeno** so prikazani preostali materiali: 1 mizna plošča in 2 nogi.

Premaknjeni materiali se prikažejo na dnu dokumenta pod skupino **Brez nadrejenega dokumenta**. Materiali, ki še niso premaknjeni, ostanejo na vrhu pod skupino **Še ni prenešeno**.

![Med-skladiščni promet, ustvarjen iz proizvodnega naloga](../Images/MedSkladiscniPrometProizvodniNalogSL.png "Med-skladiščni promet, ustvarjen iz proizvodnega naloga")

### Izbrisati dokument med-skladiščnega prometa

Osnutke je mogoče izbrisati na zaslonu za urejanje, vendar le, če **ne vsebujejo nobenih postavk**.

Če osnutek še vsebuje postavke:

1. Kliknite serijsko številko materiala, da odprete zaslon **Uredi postavko**.  
2. Kliknite **Izbriši** v oknu urejanja.  
3. Postopek ponovite za vse preostale postavke.

Ko dokument ne vsebuje več nobene postavke, lahko kliknete **Izbriši**, da odstranite osnutek.

> [!NOTE]
> Objavljenih dokumentov **ni mogoče izbrisati**.

## Meni

Meni omogoča dodatna dejanja, ki so na voljo na tej strani.

Na voljo sta naslednji dejanji:

- **Tiskanje**
- **Izvoz v PDF**

Za podrobnosti o dejanjih menija glejte [**Dejanja menija**](../../../Skupno/Koncepti/MeniDejanja.md).
