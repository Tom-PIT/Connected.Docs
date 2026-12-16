<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Uvod/ProdajniProcesBrezAvansnegaRacuna/ -->
<!-- canonical_source_title: Prodajni proces (brez avansnega računa) -->

# Prodajni proces (brez avansnega računa)

Ta vodič prikazuje tipičen prodajni proces brez uporabe [avansnega računa](../Domene/Prodaja/Dokumenti/AvansniRacuni.md). Za podrobnosti uporabite povezave; nastavitev ne podvajajte na tej strani.

```mermaid
flowchart LR
  OF[Ponudba] --> SO[Naročilo strank] --> DN["Dobavnica<br>+ Izdajnica"] --> II[Izdani račun] --> PA[Plačilo]
```

> [!TIP]
> Sledite temu vodiču korak za korakom za konfiguracijo platforme. Po potrebi uporabite povezave za odpiranje posameznega šifranta ali nastavitve, nato pa se vrnite na to stran in nadaljujte z naslednjim korakom.

> [!NOTE]
> - V nekaterih primerih se proces začne neposredno z **Naročilom stranke**. Korak **Ponudba** je neobvezen.
> - Premik zaloge se izvede pri **Izdajnici**.
> - **Izdani račun** beleži prihodke in plačila.

## Koraki

<!-- app_route: /sales/documents/offers -->
<!-- app_label: Ponudbe -->

### 1. Ustvarite in objavite prodajno ponudbo (neobvezno)

Ustvarite komercialno ponudbo za potrditev cen, količin in veljavnosti s stranko.

1. Pojdite na **Prodaja / Dokumenti / Ponudbe**.
2. Uporabite **[akcijski gumb](../Skupno/UI/AkcijskiGumb.md)** za ustvarjanje osnutka [prodajne ponudbe](../Domene/Prodaja/Dokumenti/Ponudbe.md).
3. Izpolnite **Stranka**, **Datum veljavnosti** in dodajte postavke v razdelku **Podrobnosti**.
4. Kliknite **Objavi** za potrditev dokumenta.

<!-- app_route: /sales/documents/sales-orders -->
<!-- app_label: Naročila strank -->

### 2. Ustvarite naročilo stranke

Ustvarite naročilo stranke za rezervacijo zaloge in planiranje izvedbe.

1. Iz potrjene ponudbe izberite **Povezani dokumenti → [+ Naročilo stranke](../Domene/Prodaja/Dokumenti/NarocilaStrankUstvarjanje.md)**.

    ![Ustvarjanje naročila stranke iz ponudbe](Images/OfferSalesOrder2SL.png "Ustvarjanje naročila stranke iz ponudbe")

2. Potrdite količine in podrobnosti dobave ter kliknite **Objavi**.

<!-- app_route: /production-orders -->
<!-- app_label: Proizvodni nalogi -->

### 2a. Obnovite zalogo ali proizvedite (po potrebi)

Če izdelki niso na voljo, glejte **[Obnova zaloge ali proizvodnja](NabavaAliProizvodnja.md)** za možnosti nabave ali proizvodnje pred dobavo.

Za proizvodna podjetja je hiter način ustvarjanja proizvodnega naloga neposredno iz objavljenega naročila stranke:

- **Povezani dokumenti → [**+ Proizvodni nalog**](../Domene/Proizvodnja/Dokumenti/ProizvodniNalogiUstvarjanje.md)**

S tem se ustvari osnutek proizvodnega naloga, ki ga lahko kasneje potrdite v **[domeni Proizvodnja](../Domene/Proizvodnja/README.md)**.

<!-- app_route: /sales/documents/delivery-notes -->
<!-- app_label: Dobavnice -->

### 3. Dobavite blago

Naročilo stranke je pripravljeno; pripravite pošiljko in izvedite izhod zaloge iz skladišča.

1. Iz naročila stranke odprite **Povezani dokumenti → [+ Dobavnica](../Domene/Prodaja/Dokumenti/Dobavnice.md)**.  
   Preverite **Stranka**, **Naslov dobave** in dodajte postavke za odpremo. Količine lahko prilagodite, če se dostavlja le del naročila.

2. V dobavnici odprite **Povezani dokumenti → [+ Polna izdaja](../Domene/Logistika/Dokumenti/Izdajnice.md)**.

    ![Dobavnica Polna Izdajnica](Images/DeliveryNoteFullIssueSL.png "Ustvarjanje polne izdajnice iz dobavnice")

    Izberite **Skladišče** in **Lokacije** ter potrdite količine za komisioniranje.

3. Kliknite **Objavi** za potrditev izdaje.  
   S tem se zaloga izpiše iz skladišča in stanje zaloge se posodobi.

4. (Neobvezno) Preverite spremembo v **[Pogledu zaloge po lokacijah](../Domene/Logistika/Pregledi/PogledZalogePoLokacijah.md)**.

<!-- app_route: /sales/documents/issued-invoices -->
<!-- app_label: Izdani računi -->

### 4. Izdajte končni račun in zabeležite plačila

Izdajte račun za dobavljeno blago in zabeležite prejeta plačila.

1. Iz naročila stranke ali dobavnice odprite **Povezani dokumenti → [+ Izdani račun](../Domene/Prodaja/Dokumenti/IzdaniRacuniUstvarjanje.md)**.
2. Preglejte končne zneske in po potrebi dodajte **načine plačila**.
3. Kliknite **Objavi**.
4. Prejeta plačila (delna ali v celoti) zabeležite z gumbom **Plačilo**.

    ![Izdani račun Gumb Plačilo](Images/IssuedInvoicesPaymentButtonSL.png "Gumb Plačilo na izdanem računu")

> [!TIP]
> - Uporabite **Povezane dokumente** za prehod med posameznimi fazami in preverjanje samodejno izpolnjenih podatkov (stranka, postavke).
> - Odprite **[Poslovne kartice](../Domene/Prodaja/Pregledi/PoslovneKartice.md)** za pregled zgodovine stranke, naročil in stanj.
