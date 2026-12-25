
# Simulirani softverski defekti

## Uvod

Tokom istraživanja namjerno je uvedeno pet različitih defekata u sistem Flight Booking System.

Svaki defekt testiran je nezavisno.

Prije uvođenja novog defekta vraćena je originalna verzija sistema.

Komanda za vraćanje originalnog koda:

    Copy-Item flight_booking_original.py flight_booking.py -Force

## D01 - Pogrešan popust za djecu

Originalni kod:

    if age < 18:
        discount += 0.20

Izmijenjeni kod:

    if age < 18:
        discount += 0.15

Tip defekta: Greška u poslovnoj logici.

Otkrili: Weak Robust, Strong Robust i AI.

## D02 - Pogrešna granica starosti

Originalni kod:

    if age < 18:
        discount += 0.20

Izmijenjeni kod:

    if age <= 18:
        discount += 0.20

Tip defekta: Greška granične vrijednosti.

Otkrio: AI.

## D03 - Prihvatanje NaN vrijednosti

Originalni kod:

    if not math.isfinite(baggage_weight):
        raise ValueError("Nevalidna tezina prtljaga.")

Izmijenjeni kod:

    # if not math.isfinite(baggage_weight):
    #     raise ValueError("Nevalidna tezina prtljaga.")

Tip defekta: Greška validacije skrivene domene.

Otkrio: AI.

## D04 - Pogrešan Business popust

Originalni kod:

    if is_member:
        discount += 0.10

Izmijenjeni kod:

    if is_member:
        if age >= 18 and ticket_class == "Business":
            discount += 0.05
        else:
            discount += 0.10

Tip defekta: Interakcija validnih parametara.

Otkrili: Strong Robust i AI.

## D05 - Interakcija više nevalidnih parametara

Na početak funkcije book_flight, prije svih postojećih validacija, dodan je sljedeći kod:

    if (
        type(age) is int
        and age > 120
        and ticket_class == "Business"
        and type(baggage_weight) in (int, float)
        and baggage_weight < 0
    ):
        return 250.0

Tip defekta: Interakcija više nevalidnih ulaza.

Otkrio: Strong Robust.

## Reprodukcija eksperimenata

1. Vratiti originalni kod.
2. Uvesti jedan od opisanih defekata.
3. Sačuvati izmjene.
4. Pokrenuti Weak Robust testove.
5. Pokrenuti Strong Robust testove.
6. Pokrenuti AI-generisane testove.
7. Zabilježiti rezultate.
8. Vratiti originalni kod.

Detaljni rezultati dostupni su u datoteci experiment_results.md.

Svi defekti uvedeni su isključivo u edukativne i eksperimentalne svrhe.



## Dodatno otkriveni rubni slučaj

Tokom naknadne analize sistema identifikovan je rubni slučaj koji nije obuhvaćen postojećim testnim skupovima.

Ulaz:

    book_flight(25, "Economy", 10**400, False)

Očekivani rezultat: ValueError.

Dobijeni rezultat: OverflowError.

Uzrok: funkcija math.isfinite() pokušava pretvoriti veoma veliki cijeli broj u float.

Ovaj defekt nije namjerno uveden i ne pripada eksperimentima D01–D05.

Predstavlja dodatno ograničenje sistema i mogućnost budućeg unapređenja validacije.

Rezultati originalnih 223 testna slučaja i pet simuliranih defekata ostaju nepromijenjeni.
