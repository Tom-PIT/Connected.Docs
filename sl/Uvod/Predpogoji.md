<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Uvod/Predpogoji/ -->
<!-- canonical_source_title: Predpogoji -->

# Predpogoji

Izvedite naslednje korake za pripravo sistema na prvo uporabo. Ta vodič vas usmerja na ustrezne strani in se izogiba ponavljanju podrobnosti.

Sistem je lahko ob začetku prazen in ne vsebuje osnovnih podatkov, potrebnih za vsakodnevno poslovanje (države, valute, davčne stopnje, merske enote, partnerji, artikli, skladišča itd.). Te vrednosti je treba vnesti v ustreznih šifrantih, preden lahko uporabljate dokumente in poteke dela.

> [!TIP]
> Sledite temu vodiču korak za korakom za konfiguracijo platforme. Po potrebi uporabite povezave za odpiranje posameznega šifranta ali nastavitve, nato pa se vrnite na stran Predpogoji in nadaljujte z naslednjim korakom.

### Pregled zahtevanih korakov

1. Ustvarite osnovne skupne šifrante: **[Države](../Skupno/Upravljanje/Drzave.md)**, **[Valute](../Skupno/Upravljanje/Valute.md)**, **[Davčne stopnje](../Skupno/Upravljanje/DavcneStopnje.md)**, **[Merske enote](../Skupno/Upravljanje/MerskeEnote.md)**, **[Banke](../Skupno/Upravljanje/Banke.md)**
2. Konfigurirajte sistemske nastavitve: **[Sistemska konfiguracija](../Domene/Sistem/Nastavitve/KonfiguracijaSistema.md)** (identiteta organizacije, privzeta država in valuta)
3. Konfigurirajte plačilne nastavitve: **[Načini plačila](../Domene/Prodaja/Upravljanje/NacinPlacila.md)**, **[Bančni računi organizacije](../Domene/Prodaja/Upravljanje/BancniRacuniOrganizacije.md)**
4. Dodajte poslovne partnerje: **[Poslovni imenik](../Skupno/Upravljanje/PoslovniImenik.md)**
5. Dodajte materiale in sredstva: tipi materialov — **[Izdelki](../Domene/Sredstva/Materiali/Izdelki.md)**, **[Polizdelki](../Domene/Sredstva/Materiali/Polizdelki.md)**, **[Surovine](../Domene/Sredstva/Materiali/Surovine.md)**, **[Repro materiali](../Domene/Sredstva/Materiali/ReproMateriali.md)**; pakiranje — **[Pakiranje](../Domene/Sredstva/Materiali/Pakiranje.md)**; sredstva — **[Sredstva](../Domene/Sredstva/Sredstva/Sredstva.md)**
6. Nastavite skladišča in lokacije (če je potrebno): **[Skladišča](../Domene/Logistika/Upravljanje/Skladisca.md)**, **[Lokacije](../Domene/Logistika/Upravljanje/Lokacije.md)**, **[Organizacijske enote](../Domene/Proizvodnja/Upravljanje/OrganizacijskeEnote.md)**, **[Skladiščne lokacije](../Domene/Proizvodnja/Upravljanje/SkladiscneLokacije.md)**

> [!TIP]
> **Šifrant** je skupni osnovni podatek, ki se uporablja v dokumentih in domenah (npr. države, valute, davčne stopnje, merske enote). Najprej konfigurirajte šifrante, da bodo obrazci, spustni seznami in izračuni delovali pravilno.

## Koraki predpogojev

### 1. Ustvarite osnovne skupne šifrante

Ti skupni šifranti so potrebni za **[Prodajo](../Domene/Prodaja/README.md)**, **[Logistiko](../Domene/Logistika/README.md)**, **[Proizvodnjo](../Domene/Proizvodnja/README.md)** in **[Sistem](../Domene/Sistem/Nastavitve/KonfiguracijaSistema.md)**:

- **[Države](../Skupno/Upravljanje/Drzave.md)** — seznam držav za naslove, lokalizacijo in oblikovanje dokumentov  
  Pojdite na: **Prodaja / Šifranti / Države**

- **[Valute](../Skupno/Upravljanje/Valute.md)** — valute za cenike, dokumente in finančna poročila  
  Pojdite na: **Prodaja / Šifranti / Valute**

- **[Davčne stopnje](../Skupno/Upravljanje/DavcneStopnje.md)** — DDV in druge davčne definicije za prodajne in nabavne dokumente  
  Pojdite na: **Prodaja / Šifranti / Davčne stopnje**

- **[Merske enote](../Skupno/Upravljanje/MerskeEnote.md)** — osnovne merske enote (kg, m, kos itd.) za količine in izračune  
  Pojdite na: **Prodaja / Šifranti / Merske enote**

- **[Banke](../Skupno/Upravljanje/Banke.md)** — seznam bank za registracijo bančnih računov organizacije in partnerjev  
  Pojdite na: **Prodaja / Šifranti / Banke**

> [!WARNING]
> Domene in sistemske nastavitve so odvisne od teh vrednosti za pravilno delovanje.

> [!WARNING]
>
> Skupni šifranti morajo biti ustvarjeni pred njihovo izbiro v sistemski konfiguraciji ali domenskih dokumentih. Za podrobnosti glejte **[Skupno](../Skupno/Skupno.md)**.

<!-- app_route: /management/configuration -->
<!-- app_label: Konfiguracija -->

### 2. Konfigurirajte sistemske nastavitve

Nastavite organizacijo in globalne privzete vrednosti, ki se uporabljajo v vseh modulih:

- **[Sistemska konfiguracija](../Domene/Sistem/Nastavitve/KonfiguracijaSistema.md)** — identiteta organizacije, pravni podatki, noga dokumenta; privzeta država in valuta  
  Pojdite na: **Sistem / Konfiguracija**
    - Konfigurirajte organizacijo (identiteta, pravni podatki, noga)
    - Nastavite skupne tipe (privzeta država, privzeta valuta)

<!-- app_route: /sitemap/sales.management -->
<!-- app_label: Upravitelj prodaje -->

### 3. Konfigurirajte plačilne nastavitve (Prodaja)

Če vaši scenariji vključujejo prodajne dokumente, konfigurirajte plačilne podatke:

- **[Načini plačila](../Domene/Prodaja/Upravljanje/NacinPlacila.md)** — podprti načini plačila strank (bančno nakazilo, kartica, gotovina itd.)  
  Pojdite na: **Prodaja / Šifranti / Načini plačila**

- **[Bančni računi organizacije](../Domene/Prodaja/Upravljanje/BancniRacuniOrganizacije.md)** — bančni računi podjetja, prikazani na računih in uporabljeni za plačila  
  Pojdite na: **Prodaja / Šifranti / Bančni računi organizacije**

> [!WARNING]
> Računi in avansni računi zahtevajo veljavne plačilne nastavitve.

<!-- app_route: /management/contacts/companies -->
<!-- app_label: Poslovni imenik -->

### 4. Dodajte poslovne partnerje (Poslovni imenik)

Dodajte poslovne partnerje (kupce, dobavitelje, sodelavce) za uporabo v nabavi, prodaji in logistiki:

- **[Poslovni imenik](../Skupno/Upravljanje/PoslovniImenik.md)** — centraliziran seznam kupcev, dobaviteljev in partnerjev  
  Pojdite na: **Prodaja / Šifranti / Poslovni imenik**

> [!WARNING]
> Dokumenti za ustvarjanje potrebujejo podatke o partnerjih (kupec, dobavitelj).

<!-- app_route: /sitemap/assets -->
<!-- app_label: Sredstva -->

### 5. Materiali in sredstva

Dodajte materiale in sredstva, ki bodo uporabljeni v dokumentih in skladiščnih operacijah glede na vaš primer uporabe:

- Tipi materialov:
    - **[Izdelki](../Domene/Sredstva/Materiali/Izdelki.md)** — končni izdelki za prodajo ali zalogo
    - **[Polizdelki](../Domene/Sredstva/Materiali/Polizdelki.md)** — vmesni izdelki v proizvodnji
    - **[Surovine](../Domene/Sredstva/Materiali/Surovine.md)** — osnovni materiali za proizvodnjo
    - **[Repro materiali](../Domene/Sredstva/Materiali/ReproMateriali.md)** — potrošni in pomožni materiali (vijaki, lepilo, lak)
  
    Pojdite na: **Sredstva / Materiali**

- Pakiranje:
    - **[Pakiranje](../Domene/Sredstva/Materiali/Pakiranje.md)** — definira način pakiranja materiala (količina, teža, dimenzije, opcijske alternativne merske enote)
- Sredstva:
    - **[Sredstva](../Domene/Sredstva/Sredstva/Sredstva.md)** — katalog sredstev in storitev s cenami in davčnimi podatki  
    Pojdite na: **Sredstva / Sredstva**

> [!WARNING]
> Prodajni in proizvodni dokumenti zahtevajo definirane artikle in vire.

<!-- app_route: /sitemap/logistics.management -->
<!-- app_label: Upravitelj skladišč -->

### 6. Nastavite skladišča in lokacije (če je potrebno)

Za logistične ali proizvodne scenarije, ki vključujejo zalogo:

- **[Skladišča](../Domene/Logistika/Upravljanje/Skladisca.md)** — lokacije za fizično hrambo zaloge  
  Pojdite na: **Logistika / Šifranti / Skladišča**

- **[Lokacije](../Domene/Logistika/Upravljanje/Lokacije.md)** — police ali pozicije znotraj skladišč za natančno umeščanje  
  Pojdite na: **Logistika / Šifranti / Lokacije**

- **[Organizacijske enote](../Domene/Proizvodnja/Upravljanje/OrganizacijskeEnote.md)** — proizvodna območja, linije ali celice za planiranje in izvedbo  
  Pojdite na: **Proizvodnja / Šifranti / Organizacijske enote**

- **[Skladiščne lokacije](../Domene/Proizvodnja/Upravljanje/SkladiscneLokacije.md)** — povezuje organizacijske enote s fizičnimi skladiščnimi lokacijami za vhodne in izhodne tokove  
  Pojdite na: **Proizvodnja / Šifranti / Skladiščne lokacije**

> [!WARNING]
> Skladiščne operacije zahtevajo definirana skladišča in lokacije.

## Zaključek

Zdaj ste dodali minimalne podatke, potrebne za izvajanje standardnega poslovnega procesa. Z vzpostavljenimi osnovnimi šifranti, sistemskimi privzetimi nastavitvami, plačili, partnerji, artikli in skladiščnimi lokacijami:

- obrazci in spustni seznami pravilno delujejo v vseh domenah
- dokumente je mogoče ustvariti brez manjkajočih obveznih vrednosti
- premiki zaloge in izdajanje računov potekajo celostno

### Naslednji koraki

Raziščite celostne scenarije, da vidite, kako se ti predpogoji vključujejo v poteke dela:

- **[Prodajni proces (s avansnim plačilom)](ProdajniProcesSAvansnimRacunom.md)**
- **[Prodajni proces (brez avansnega plačila)](ProdajniProcesBrezAvansnegaRacuna.md)**
