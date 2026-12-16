<!-- app_route: /sitemap/maintenance -->
<!-- app_label: Domena Održavanje -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/hr/Domene/Odrzavanje/ -->
<!-- canonical_source_title: Domena Održavanje -->

# Održavanje

Domena **Održavanje** pruža zasebni radni prostor za planiranje, izvršavanje i analizu održavanja opreme. Objedinjuje način na koji se definiraju procesi održavanja, kako se izrađuju i izvršavaju nalozi te kako se mjeri učinkovitost radi kontinuiranog poboljšanja.

Ovu domenu koristite za:

- planiranje preventivnog održavanja i zakazivanje ponavljajućih radova
- izvršavanje kurativnog održavanja za prijavljene kvarove
- praćenje operacija, resursa, ulaza i kontrolnih popisa tijekom održavanja
- pregled pokazatelja radi procjene pouzdanosti i brzine reagiranja

Za pristup domeni otvorite **Održavanje** u [navigaciji](../../Zajednicko/UI/Navigacija.md).

![Karta domene Održavanje](Images/MaintenanceDomainSitemapHR.png "Karta domene Održavanje")

> [!NOTE]
> Dostupne domene ovise o konfiguraciji tvrtke i poslovnom modelu.

## Što sadrži domena Održavanje?

![Pregled domene Održavanje](Images/MaintenanceDomainOverviewHR.png "Pregled domene Održavanje")

Domena je organizirana u funkcionalna područja za svakodnevni rad i analizu:

- [**Dokumenti**](#dokumenti) – izrada i upravljanje aktivnostima održavanja i njihovim životnim ciklusom
- [**Upravljanje**](#upravljanje) – konfiguracija zajedničkih struktura i šifrarnika koje koristi održavanje
- [**Analiza**](#analiza) – praćenje učinkovitosti i pouzdanosti ugrađenom analitikom

## Dokumenti

Odjeljak **Dokumenti** sadrži aktivnosti održavanja i njihov životni ciklus:

- **[Nalozi za održavanje](Dokumenti/NaloziZaOdrzavanje.md)** – planiranje i izvršavanje planiranog ili kurativnog održavanja na temelju odabranog procesa održavanja i verzije. Podržava operacije, resurse, ulaze i kontrole kvalitete.
- **[Izvođenje održavanja](Dokumenti/IzvodenjeOdrzavanja.md)** – izvođenje aktivnih operacija održavanja, evidentiranje obavljenog rada i potrošnje materijala, dovršavanje kontrola kvalitete, evidentiranje rada i pregled uputa.
- **[Raspored održavanja](Dokumenti/RasporedOdrzavanja.md)** – konfiguriranje ponavljajućih obrazaca izvršavanja (prema vremenu ili brojaču) koji automatski generiraju naloge za održavanje.
- **[Prijavljeni kvarovi](Dokumenti/PrijavljeniKvarovi.md)** – evidentiranje kvarova opreme s terena; iz prijavljenih kvarova nastaju nalozi za kurativno održavanje.
- **[Kalendar održavanja](Dokumenti/KalendarOdrzavanja.md)** – kalendarski prikaz planiranog i aktivnog održavanja s filtrima po organizacijskoj jedinici, resursu i statusu naloga.
- **[Radno vrijeme resursa i brojači](Dokumenti/RadnoVrijemeIBrojaci.md)** – konfiguriranje radnih vremena i brojača korištenja (npr. komadi, metri, grami, sati) koji se koriste u rasporedima i održavanju temeljenom na brojaču.

> [!TIP]
> Pogledajte [**Kako izraditi nalog za održavanje**](Dokumenti/NaloziZaOdrzavanjeIzrada.md) za korak-po-korak vodič za izradu ovih dokumenata.

## Upravljanje

Konfigurirajte zajedničke strukture koje koristi održavanje. Domena Održavanje koristi zajedničke šifrarnike koji se dijele s [**Proizvodnjom**](../Proizvodnja/README.md).

![Upravljanje domenom Održavanje](Images/MaintenanceDomainManagementHR.png "Upravljanje domenom Održavanje")

- **[Procesi](../Proizvodnja/Upravljanje/Procesi.md)** – definiranje koraka procesa i verzija koje se koriste za izvršavanje operacija održavanja.
- **[Organizacijske jedinice](../Proizvodnja/Upravljanje/OrganizacijskeJedinice.md)** – definiranje operativnih jedinica (npr. odjeli održavanja, servisne ekipe).
- **[Resursi](../Resursi/Upravljanje/Resursi.md)** – upravljanje ljudskim i neljudskim resursima (tehničari, alati, oprema).
- **[Kontrolni popisi](../Kvaliteta/Upravljanje/KontrolniPopisi.md)** – izrada i kategoriziranje kontrolnih popisa koji se koriste tijekom operacija održavanja.
- **[Radna mjesta](../Proizvodnja/Upravljanje/SistematizacijaRadnihMjesta.md)** – uloge koje zaposlenici mogu obavljati u tijekovima održavanja i proizvodnje.
- **[Mjerne jedinice](../../Zajednicko/Upravljanje/MjerneJedinice.md)** – mjerne jedinice koje se koriste u održavanju.
- **[Pravilnici za operacije](../Proizvodnja/Upravljanje/PravilniciZaOperacije.md)** – višekratno upotrebljivi predlošci operacija koje je moguće umetnuti u procese održavanja.
- **[Konfiguracija održavanja](Upravljanje/KonfiguracijaOdrzavanja.md)** – postavke numeriranja dokumenata naloga za održavanje: model numeriranja (zasebno za svaku godinu ili jedan globalni niz) i oblik šifre dokumenta.

Koristite ove šifrarnike za vođenje tijeka rada održavanja i izvršavanja kroz naloge i rasporede.

> [!TIP]
> Sve stavke upravljanja pogledajte u **[Indeksu upravljanja](../../IndeksUpravljanja.md)**.

## Analiza

Pratite učinkovitost i pouzdanost pomoću ugrađene analize.

![Analiza domene Održavanje](Images/MaintenanceDomainAnalyticsHR.png "Analiza domene Održavanje")

- **[Ključni pokazatelji održavanja](Analiza/KljucniPokazateljiOdrzavanja.md)** – kartice pokazatelja i detaljni popisi za MTBF, vrijeme detekcije, vrijeme popravka, rad i raspodjelu opterećenja.

## Tipičan tijek rada

### 1. Planiranje

Rasporedi automatski generiraju planirane naloge za održavanje. Prijavljeni kvarovi pokreću kurativno održavanje.

### 2. Izrada naloga

Nalog za održavanje izrađuje se na temelju procesa održavanja i verzije.

### 3. Izvršavanje

Izvođači izvode operacije prema odabranom procesu. Evidentiraju se rad, ulazi, neljudski resursi i kontrolni popisi.

### 4. Završetak

Nalozi prelaze kroz stanja **U redu čekanja → Aktivan → Zatvoren**.

### 5. Analiza

Pokazatelji održavanja, kao što su MTBF i vrijeme popravka, prikazuju pouzdanost i odzivnost.

> [!NOTE]
> Detaljna poglavlja za svaku stranicu (nalozi, raspored, kvarovi, kalendar, pokazatelji) dostupna su i daju korak-po-korak upute. Ova stranica služi kao pregled domene.

## Održavanje i ostale domene

| Područje | Interakcija |
|------|-------------|
| **[Korisnička podrška](../KorisnickaPodrska/README.md)** | Prijave podrške mogu biti povezane s nalozima za održavanje ili problemima. |
| **[Kvaliteta](../Kvaliteta/README.md)** | Kontrolni popisi koji se koriste tijekom održavanja. |
| **[Logistika](../Logistika/README.md)** | Koristi skladišne zalihe rezervnih dijelova. |
| **[Proizvodnja](../Proizvodnja/README.md)** | Dijeli procese, organizacijske jedinice, resurse i kontrolne popise. |
| **[Resursi](../Resursi/README.md)** | Aktivnosti održavanja troše vrijeme i dostupnost resursa. |
| **[Sustav](../Sustav/README.md)** | Pruža kontrolu pristupa i zajedničku konfiguraciju. |
