<!-- app_route: /management/warehouse/material-analysis -->
<!-- app_label: Analiza materialov -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Domene/Logistika/Upravljanje/AnalizaMaterialov/ -->
<!-- canonical_source_title: Analiza materialov -->

# Analiza materialov

Opredelite **analize ali preizkuse**, ki se lahko izvajajo na materialih (npr. kemijske, vizualne, dimenzijske kontrole). Ti zapisi se ponovno uporabljajo povsod, kjer je potrebno izbrati analizo materiala.

> [!NOTE]
> Novi zapisi so privzeto omogočeni, zato jih je mogoče uporabiti takoj.

> [!TIP]
> Za celovit prikaz si oglejte video vodič  
> **[Analiza materialov](https://www.youtube.com/watch?v=AgCVA8labrw)**.

Za dostop do **Analize materialov** pojdite na **Logistika / Upravljanje / Analiza materialov** v [navigaciji](../../../Skupno/UI/Navigacija.md).

## Seznamski pogled

Seznam prikazuje vse definirane analize skupaj z njihovim **Tipom**, **Materialom** in stanjem **Omogočeno**. Pri analizah s tipom preverjanja **Kontrolna lista** seznam prikaže tudi uporabljeno kontrolno listo.  
Za filtriranje po tipu ali materialu uporabite iskalno polje.

![Seznam analiz materialov](../Images/MaterialAnalysisManagementListSL.png "Seznam analiz materialov")

Vsak zapis vsebuje indikator stanja na levi strani imena:

- **Modra** barva označuje, da je analiza aktivna
- **Siva** barva označuje, da je analiza neaktivna

## Polja

| Polje | Opis |
|-------|------|
| **Tip** | Tip materiala (izdelek, polizdelek, surovina ali repro material) (obvezno). |
| **[Material](../../Sredstva/Materiali/README.md)** | Konkreten material, za katerega velja analiza (obvezno). |
| **Tip preverjanja** | Način izvedbe analize: **Privzeto preverjanje** ali **Kontrolna lista** (obvezno). |
| **Navodila** | Postopek in kriteriji sprejemljivosti za izvedbo analize. Prikažejo se, ko je tip preverjanja **Privzeto preverjanje** (obvezno za ta tip). |
| **Kontrolna lista** | Kontrolna lista, ki se uporabi za izvedbo analize. Prikaže se namesto polja **Navodila**, ko je tip preverjanja **Kontrolna lista** (obvezno za ta tip). |
| **Omogočeno** | Določa, ali je analiza na voljo za izbor. Privzeto označeno. |

## Dejanja

1. Kliknite [akcijski gumb](../../../Skupno/UI/AkcijskiGumb.md) za dodajanje nove analize.

    ![Nova analiza materiala](../Images/MaterialAnalysisManagementNewSL.png "Nova analiza materiala")

2. Izpolnite obrazec:
    - **Tip** – izberite kategorijo analize.
    - **Material** – izberite ciljni material.
    - **Tip preverjanja** – izberite **Privzeto preverjanje** ali **Kontrolna lista**.
    - **Navodila** – za **Privzeto preverjanje** opišite, kako se analiza izvede in ovrednoti.
    - **Kontrolna lista** – za **Kontrolna lista** izberite kontrolno listo. Polje zamenja **Navodila**.
    - **Omogočeno** – pustite označeno, da bo analiza takoj na voljo.

3. Kliknite **Dodaj** za shranjevanje ali **Prekliči** za vrnitev na seznam.

## Urejanje

Kliknite zapis v seznamu, da ga odprete v načinu urejanja.  
Posodobite polja in kliknite **Shrani** ali **Prekliči**, da zavržete spremembe.

## Brisanje

Kliknite **Izbriši** na zaslonu za urejanje, da odstranite analizo.
