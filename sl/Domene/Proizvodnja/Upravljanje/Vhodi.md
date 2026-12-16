<!-- app_route: /management/processes -->
<!-- app_label: Processes -->
<!-- app_navigation_hint: Odpri proces, izberi verzijo, klikni Operacije, nato pri ustrezni operaciji odpri Vhodi. -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Domene/Proizvodnja/Upravljanje/Vhodi/ -->
<!-- canonical_source_title: Vhodi -->

# Vhodi

Vhodi določajo **materiale, potrebne** za izvedbo operacije znotraj verzije procesa. Vsak vhod določa, kateri material je potreben, v kateri enoti in količini ter kako se količina izračuna.  
Vhodi se upravljajo znotraj **operacije**.

Za dostop do te strani odprite verzijo procesa prek **Proizvodnja / Upravljanje / [Procesi](Procesi.md)**, kliknite **[Operacije](Operacije.md)** in nato pri izbrani operaciji izberite **Vhodi**.

![Gumb Vhodi](../Images/InputsButtonSLV2.png "Gumb Vhodi")

> [!TIP]
> Za celovit prikaz si oglejte video vodič **[Inputs & Outputs](https://www.youtube.com/watch?v=647sT70tNZc)**.

## Seznam

Seznam prikazuje vse vhode, povezane z izbrano operacijo, vključno z materialom, tipom entitete, količino in vrstnim redom. Za filtriranje po nazivu materiala uporabite polje **Iskanje**.

![Seznam vhodov](../Images/InputsListSL.png "Seznam vhodov")

### Meni

Meni v zgornjem desnem kotu zaslona omogoča hiter dostop do naslednjih dejanj:

- **Izbriši vse vhode** – Izbriše vse vhode, povezane z operacijo.

## Polja

| Polje | Opis |
|------|------|
| **Entiteta** | Določa vrsto vhoda. Trenutno je podprt **[Material](../../Sredstva/Materiali/README.md)**. |
| **Tip materiala** | Kategorija materiala: <br>• **[Izdelki](../../Sredstva/Materiali/Izdelki.md)**<br>• **[Surovine](../../Sredstva/Materiali/Surovine.md)**<br>• **[Repro materiali](../../Sredstva/Materiali/ReproMateriali.md)**<br>• **[Polizdelki](../../Sredstva/Materiali/Polizdelki.md)** |
| **Material** | Konkreten material, ki se porabi v operaciji. Nabor je odvisen od izbranega **tipa materiala**. |
| **Tip kalkulacije** | Določa način izračuna količine: <br>• **Dinamično** – količina se izračuna glede na količine v proizvodnem nalogu. <br>• **Statično** – količina je fiksna in neodvisna od naloga. |
| **Količina** | Zahtevana količina vhoda. **[Merska enota](../../../Skupno/Upravljanje/MerskeEnote.md)** je določena z izbranim materialom. |
| **Vrstni red** | Zaporedje vhoda znotraj operacije. Uporablja se za urejanje prikaza. |
| **Oznake** | Neobvezne oznake za dodatno razvrščanje, filtriranje ali analitiko. |

## Dodati novi vhod

1. Kliknite akcijski gumb v spodnjem desnem kotu in izberite eno od možnosti:

    - **Kopiraj iz obstoječega vhoda** – Izberite obstoječi vhod iz druge operacije in ga uporabite za to operacijo.
    - **Nov** – Ustvarite nov vhod od začetka.

    ![Akcijski gumb Vhodi](../Images/InputsActionButtonSL.png "Akcijski gumb Vhodi")

2. Izpolnite zahtevana polja.

    ![Dodajanje vhoda](../Images/InputsNewSL.png "Dodajanje vhoda")

3. Kliknite **Dodaj**, da shranite novi vhod.

## Urediti vhod

Za urejanje obstoječega vhoda:

1. Kliknite vnos na seznamu.
2. Po potrebi prilagodite polja.
3. Kliknite **Shrani**.

## Izbrisati vhod

Kliknite vnos na seznamu, da odprete stran za urejanje, nato kliknite **Izbriši**. Po potrditvi se vhod odstrani iz operacije.