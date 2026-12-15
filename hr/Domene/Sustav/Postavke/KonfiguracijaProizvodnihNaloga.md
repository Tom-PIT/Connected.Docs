<!-- app_route: /management/configuration -->
<!-- app_label: Postavke -->
<!-- canonical_source_url: https://tom-pit.github.io/Connected.Docs/hr/Domene/Sustav/Postavke/KonfiguracijaProizvodnihNaloga/ -->
<!-- canonical_source_title: Konfiguracija proizvodnih naloga -->

# Konfiguracija proizvodnih naloga

Postavke konfiguracije proizvodnih naloga određuju zadano ponašanje proizvodnih naloga, uključujući njihovo početno stanje, pravila zaključivanja i ponašanje potrošnje materijala.

![Konfiguracija proizvodnih naloga](../Images/ProductionOrdersSettingsHR.png "Konfiguracija proizvodnih naloga")

Za pristup ovim postavkama idite na **Sustav / Postavke** u [navigaciji](../../../Zajednicko/UI/Navigacija.md), zatim u lijevom izborniku odaberite **Proizvodni nalozi / Postavke**.

![Navigacija do konfiguracije proizvodnih naloga](../Images/ProductionOrdersSettingsNavHR.png "Navigacija do konfiguracije proizvodnih naloga")

## Postavke potrošnje materijala

### Omogući dodavanje ulaza na potrošnji

Kada je omogućeno, ulazni materijali mogu se dodati izravno na unos potrošnje.

Kada je onemogućeno, potrošnja je ograničena na [ulazne materijale](../../Proizvodnja/Upravljanje/Unosi.md) koji su već određeni za proizvodnu operaciju.

## Proizvodni nalog

Odjeljak **Proizvodni nalog** određuje kako se proizvodni nalozi ponašaju pri izradi i zaključivanju.

### Stanje

Određuje zadano stanje koje se dodjeljuje proizvodnom nalogu pri izradi.

Novi proizvodni nalozi imaju zadano stanje **Nacrt**. Odaberite drugo stanje ako želite da novi proizvodni nalozi imaju drugačije početno stanje, na primjer *Aktivan*.

### Parent threshold

Određuje dopušteno postotno odstupanje pri utvrđivanju može li se **nadređeni proizvodni nalog** zaključiti na temelju stvarnih količina proizvedenih u njegovim **podređenim proizvodnim nalozima**.

Na primjer, ako nadređeni proizvodni nalog ima planiranu količinu **100**, a **Parent threshold** je postavljen na **5**, zbroj stvarnih količina **95** iz podređenih proizvodnih naloga dovoljan je za ispunjenje nadređenog naloga.

Vrijednost **0** znači da nije dopušteno nikakvo odstupanje količine.

> [!NOTE]
> Ova se postavka odnosi na proizvodne naloge koji sadrže podređene proizvodne naloge.

### Auto close production order

Kada je omogućeno, proizvodni nalog se automatski zatvara nakon što su zaključene sve njegove operacije.

Kada je onemogućeno, proizvodni nalog treba zatvoriti ručno nakon završetka operacija.
