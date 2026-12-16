<!-- app_route: /warehouse/documents/material-analysis --> 
<!-- app_label: Analiza materialov --> 
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Domene/Logistika/Dokumenti/AnalizaMaterialov/ --> 
<!-- canonical_source_title: Analiza materialov -->

# Analiza materialov

Dokumenti **Analiza materialov** prikazujejo materiale, ki so bili prevzeti in za katere je potrebno izvesti analizo ali testiranje na podlagi pravil, nastavljenih v **[Upravljanje analize materialov](../Upravljanje/AnalizaMaterialov.md)**. Ta zaslon uporabite za pregled zahtevanih preverjanj, označevanje uspešnosti analiz ter objavo rezultatov.

> [!NOTE]
> Dokumenti analize materiala se lahko ob prejemu materialov ustvarijo samodejno. Samodejno ustvarjanje je odvisno od analize, nastavljene za material v [**Upravljanju analiz materiala**](../Upravljanje/AnalizaMaterialov.md), in sistemskih nastavitev za ustrezno vrsto materiala (izdelki, polizdelki, surovine ali repro materiali). Glejte [**Samodejno ustvarjanje analiz materiala**](../../Sistem/Nastavitve/KonfiguracijaSkladisca.md#samodejno-ustvarjanje-analiz-materiala).

> [!TIP]
> Za celovit prikaz si oglejte video vodič **[Analiza materialov](https://www.youtube.com/watch?v=aJhceUVcusw)**.

Za dostop do **Analize materialov** pojdite na **Logistika / Dokumenti / Analiza materialov** v [navigaciji](../../../Skupno/UI/Navigacija.md).

## Seznam analiz materialov

Seznam prikazuje vse dokumente **Analize materialov**, ustvarjene ob prevzemu materialov, za katere je zahtevana analiza. Uporabite iskalnik ali filtre za iskanje po stanju.

![Seznam analiz materialov](../Images/MaterialAnalysisListSL.png)

## Pregled analize materialov

1. Kliknite dokument v pogledu **Osnutki**, da ga odprete.
   
    ![Urejanje analize materialov](../Images/MaterialAnalysisEditSL.png)

2. Kliknite polje **Material**, da izberete material za testiranje (če je navedenih več materialov).
   
    ![Izbira materiala](../Images/MaterialAnalysisEditMaterialSL.png)

3. Označite potrditveno polje **Potrdi**, da označite uspešno opravljen test za izbrani material, nato kliknite **Shrani**.  
   Stanje **Status** se spremeni v **Uspešno**, material pa je v seznamu označen z zeleno barvo.
   
    ![Uspešna analiza](../Images/MaterialAnalysisEditMaterialCheckSL.png)

    - Če test **ni uspešen**, pustite preverjanje neoznačeno in kliknite **Shrani**. Stanje se spremeni v **Neuspešno**, material pa je v seznamu označen z rdečo barvo. Če je dokument objavljen, bo na seznamu potrjenih prikazan kot neuspešen.

     ![Neuspešna analiza](../Images/MaterialAnalysisEditFailedSL.png "Neuspešna analiza materiala")

4. Ko so vsa zahtevana preverjanja zaključena, kliknite **Objavi**, da dokončate dokument analize materialov. Dokument se premakne v pogled **Potrjeni**.

    ![Seznam potrjenih analiz materialov](../../../../sl/Domene/Logistika/Images/MaterialAnalysisListCommitedSL.png "Seznam potrjeni")

## Analiza s kontrolno listo

Če analiza uporablja kontrolno listo, kliknite ime materiala, da jo odprete, in odgovorite na vsako vprašanje. Kliknite **Konec**, da zaključite kontrolno listo. Odgovore lahko spremenite, dokler dokumenta ne objavite.

![Kontrolna lista analize materiala](../Images/MaterialAnalysisChecklistSL.png "Kontrolna lista analize materiala")

Nato se prikaže **Status analize** z rezultatom. Za pregled kontrolne liste kliknite povezavo **Status analize**.

> [!NOTE]
> Klik na povezavo statusa samo prikaže kontrolno listo. Za odgovarjanje kliknite ime materiala.

## Priponke

Razdelek **Priponke** uporabite za nalaganje in upravljanje datotek, povezanih z dokumentom, kot so fotografije, PDF datoteke, certifikati ali podporni dokumenti.

Za podrobna navodila glejte [**Priponke**](../../../Skupno/Koncepti/Priponke.md).

## Polja

| Polje | Opis |
|-------|------|
| [**Šifra**](../../../Skupno/UI/SifreDokumentov.md) | Sistemsko generiran enolični identifikator dokumenta analize materialov. |
| **Datum dokumenta** | Datum, ko je bil dokument analize ustvarjen. |
| [**Material**](../../Sredstva/Materiali/README.md) | Material v analizi (kot je določen s prevzemom in konfiguracijo analize). |
| **Izvor** | Serijska številka prevzetega materiala. |
| **Status analize** | Stanje analize: **Ni nastavljeno**, **Uspešno**, ali **Neuspešno**. |

## Izbrisati analize materialov

Dokumentov analize materialov **ni mogoče izbrisati**.
