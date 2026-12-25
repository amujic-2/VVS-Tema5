
import math


def book_flight(age, ticket_class, baggage_weight, is_member):

    # 1. Validacija starosti putnika
    if type(age) is not int or age < 0 or age > 120:
        raise ValueError("Nevalidna starost putnika.")

    # 2. Validacija klase karte
    if ticket_class not in ("Economy", "Business"):
        raise ValueError("Nevalidna klasa karte.")

    # 3. Validacija tezine prtljaga
    if type(baggage_weight) not in (int, float):
        raise ValueError("Nevalidan tip tezine prtljaga.")

    if not math.isfinite(baggage_weight):
        raise ValueError("Nevalidna tezina prtljaga.")

    if baggage_weight < 0:
        raise ValueError("Tezina prtljaga ne moze biti negativna.")

    # 4. Validacija clanstva
    if type(is_member) is not bool:
        raise ValueError("Nevalidna vrijednost clanstva.")

    # 5. Osnovna cijena i ogranicenje prtljaga
    if ticket_class == "Economy":
        base_price = 100
        max_baggage = 20
    else:
        base_price = 250
        max_baggage = 40

    # 6. Provjera dozvoljene tezine prtljaga
    if baggage_weight > max_baggage:
        raise ValueError("Prekoracena dozvoljena tezina prtljaga.")

    # 7. Izracunavanje popusta
    discount = 0

    if age < 18:
        discount += 0.20

    if is_member:
        discount += 0.10

    # 8. Izracunavanje konacne cijene
    final_price = base_price * (1 - discount)

    return round(final_price, 2)
