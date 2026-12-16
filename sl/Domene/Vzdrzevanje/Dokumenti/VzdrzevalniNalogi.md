<!-- app_route: /maintenance-orders/list -->
<!-- app_label: Vzdrževalni nalogi -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/sl/Domene/Vzdrzevanje/Dokumenti/VzdrzevalniNalogi/ -->
<!-- canonical_source_title: Vzdrževalni nalogi -->

# Vzdrževalni nalogi

Vzdrževalni nalogi določajo delo, ki je potrebno za izvajanje **planiranega ali kurativnega vzdrževanja** opreme, na podlagi izbranega **vzdrževalnega procesa** in njegove verzije.

Prehajajo skozi življenjski cikel **V obdelavi → Aktiven → Zaprt** ter vključujejo operacije, vire, vhode in kontrolne sezname kakovosti, kot so definirani v izbranem procesu.

```mermaid
flowchart LR
  subgraph SRC [Viri ustvarjanja]
    MS["Urniki<br>vzdrževanja"]
    RM["Prijavljene<br>napake"]
  end
  MS -.-> P[V obdelavi]
  RM -.-> P
  P --> ACT
  subgraph ACT [Aktiven]
    EX[Izvedba]
  end
  EX -->|"Vse operacije<br>zaključene"| C[Zaprt]
  ACT -.->|"Zaključi vzdrževalni nalog"| C
  classDef source stroke-dasharray:5 4
  class MS,RM source
```

> [!WARNING]
> **Predpogoji**
>
> Pred ustvarjanjem vzdrževalnega naloga se prepričajte, da so nastavljeni:
> - Vsaj en [**vzdrževalni proces**](../../Proizvodnja/Upravljanje/Procesi.md) z aktivno verzijo
> - Definicije opreme
> - Dodeljene [**organizacijske enote**](../../Proizvodnja/Upravljanje//OrganizacijskeEnote.md)
> - Po potrebi dodatne nastavitve, kot so [**viri**](../../Viri/Upravljanje/Viri.md),
>   [**kontrolni listi**](../..//Kvaliteta/Upravljanje/KontrolneListe.md) in
>   [**merske enote**](../../../Skupno/Upravljanje/MerskeEnote.md), odvisno od poteka vzdrževanja

Za dostop do vzdrževalnih nalogov pojdite na **Vzdrževanje / Vzdrževalni nalogi** v
[navigaciji](../../../Skupno/UI/Navigacija.md).

## Seznam vzdrževalnih nalogov

Stran **Vzdrževalni nalogi** prikazuje vse vzdrževalne naloge, združene po statusu.  
Za zoženje seznama uporabite filtre na levi strani.

![Maintenance Orders List](../Images/MaintenanceOrdersListSL.png "Seznam vzdrževalnih nalogov")

### Pregled statusov

Na vrhu strani so prikazane kartice s povzetkom števila nalogov:

- **Moji** – Nalogi, dodeljeni trenutnemu uporabniku
- **Nedodeljeni** – Nalogi brez dodeljenega vira
- **Vsi** – Skupno število vzdrževalnih nalogov

Klik na kartico ustrezno posodobi seznam.

### Vizualni indikatorji v seznamu

Vzdrževalni nalogi lahko vsebujejo vizualne indikatorje za hiter pregled stanja:

- **Rdeča pika** – Kurativni vzdrževalni nalog
- **Oznaka zamude** – Označuje, da je nalog v zamudi
- **Puščice prioritete:**
    - **Rdeča puščica** navzgor – Visoka prioriteta
    - **Brez puščice** – Normalna prioriteta
    - **Modra puščica** navzdol – Nizka prioriteta

![Maintenance Orders List Item](../Images/MaintenanceOrdersListItemSL.png "Indikatorji v seznamu vzdrževalnih nalogov")

### Razpoložljivi filtri

- **Planiran začetek** – Filtriranje nalogov po razponu planiranega začetka
- **Pogled** – Filtriranje po statusu življenjskega cikla:
    - **V obdelavi** — Ustvarjen in pripravljen za aktivacijo
    - **Aktiven** — Trenutno v izvajanju
    - **Zaprt** — Zaključen vzdrževalni nalog
- **Tip naloga**
    - **Preventiva** — Planirano preventivno vzdrževanje
    - **Kurativa** — Korektivno vzdrževanje
- **Prioriteta**
- **Organizacijska enota**
- **Kategorije virov**

Iskalno polje omogoča filtriranje po kodi vzdrževalnega naloga ali nazivu opreme.

## Ustvarjanje vzdrževalnega naloga

Za ustvarjanje vzdrževalnega naloga uporabite [vodeni čarovnik](VzdrzevalniNalogiUstvarjanje.md).

## V obdelavi vzdrževalni nalogi

Novo ustvarjen vzdrževalni nalog se začne v stanju **V obdelavi**.

V tem stanju je nalog mogoče:

- pregledati
- urejati (oprema, prioriteta, planirani datumi, proces in verzija)
- izbrisati
- pripraviti za izvedbo

Iz tega stanja lahko:

- pregledate operacije
- pregledate zahtevane vire
- dodate priloge ali opombe

Ko je nalog pripravljen za izvedbo, kliknite **Aktiviraj**.

![Pending Maintenance Order](../Images/MaintenanceOrdersNewDraftSL.png "Vzdrževalni nalog v obdelavi")

### Brisanje vzdrževalnih nalogov

Izbrisati je mogoče samo vzdrževalne naloge v stanju **V obdelavi**.
Ko je nalog aktiviran, izbris ni več mogoč.

## Aktivni vzdrževalni nalogi

Po aktivaciji vzdrževalni nalog preide v stanje **Aktiven**.

![Active Maintenance Order](../Images/MaintenanceOrdersNewActiveSL.png "Aktiven vzdrževalni nalog")

Nalog prikazuje:

- opremo in prioriteto
- planiran začetek in konec
- proces in verzijo
- vse operacije, določene z izbranim procesom

### Izvedba operacij

Operacije se izvajajo v skladu z definicijo procesa.

Na voljo sta dva načina izvedbe:

- **Hitro zaključevanje** – Kliknite **Zaključi** neposredno na vzdrževalnem nalogu.
- **Podrobna izvedba** – Operacijo izvedite na zaslonu [**Izvedba**](IzvedbaVzdrzevanja.md).

![Maintenance Order Operations](../Images/MaintenanceOrdersOperationSL.png "Seznam operacij vzdrževalnega naloga")

Zaslon **Izvedba** omogoča izvajanje in beleženje vzdrževalnega dela, vključno z:

- začetkom, premorom in zaključkom operacije
- beleženjem zapisnika o opravljenem vzdrževanju
- beleženjem porabe vhodnih materialov, kadar so vhodi zahtevani
- izpolnjevanjem kontrolnih listov kakovosti
- beleženjem dela
- ogledom navodil

Za podrobne informacije o izvedbi vzdrževalnih operacij glejte [**Izvedba**](IzvedbaVzdrzevanja.md).

Zaključene operacije so označene z **zelenim indikatorjem**, kar omogoča jasen vizualni pregled.

Če je treba zaključeno operacijo ponovno odpreti, pri ustrezni operaciji kliknite **Ponovno aktiviraj**.

![Ponovno aktiviranje operacije](../Images/MaintenanceOrdersOperationsReopenSL.png "Ponovno aktiviranje operacije")

Po potrditvi se operacija ponovno aktivira in jo je mogoče ponovno izvesti na zaslonu **Izvedba**.

> [!TIP]
> Celoten vzdrževalni nalog lahko zaključite z enim dejanjem, tako da v [meniju](#meni) izberete **Zaključi vzdrževalni nalog**.

> [!NOTE]
> Če je omogočena samodejna poraba, se poraba **vhodnih materialov** ob zaključku operacije evidentira samodejno. V nasprotnem primeru lahko vhodne materiale evidentirate ročno med [**izvedbo**](IzvedbaVzdrzevanja.md#vhodi).

## Zaprti vzdrževalni nalogi

Ko so vse operacije zaključene, vzdrževalni nalog preide v stanje **Zaprt**.
Zaprti vzdrževalni nalogi:

- so samo za branje
- vsebujejo celotno zgodovino izvedbe
- služijo kot evidenca vzdrževanja za opremo

V seznamu so vidni pod pogledom **Zaprt**.

## Meni

Meni omogoča dodatna dejanja, ki so na voljo na tej strani za **aktivne** vzdrževalne naloge.

Na voljo so naslednja dejanja:

- **Zaključi vzdrževalni nalog**

Če izberete **Zaključi vzdrževalni nalog**, se po potrditvi zaključijo vse operacije vzdrževalnega naloga, nalog pa preide v stanje **Zaprt**.

Za podrobnosti o dejanjih menija glejte [**Dejanja menija**](../../../Skupno/Koncepti/MeniDejanja.md).