
import pytest
from itertools import product
from flight_booking import book_flight


# Reprezentativne vrijednosti klasa ekvivalencije
ages = [15, 25, -5, 125]
ticket_classes = ["Economy", "Business", "First"]
baggage_weights = [10.0, 30.0, -5.0, 45.0]
memberships = [True, False, "yes"]


# Ocekivane cijene prema funkcionalnoj specifikaciji
expected_prices = {
    (15, "Economy", True): 70.0,
    (15, "Economy", False): 80.0,
    (25, "Economy", True): 90.0,
    (25, "Economy", False): 100.0,
    (15, "Business", True): 175.0,
    (15, "Business", False): 200.0,
    (25, "Business", True): 225.0,
    (25, "Business", False): 250.0,
}


# Dozvoljene reprezentativne tezine po klasi karte
valid_baggage = {
    "Economy": [10.0],
    "Business": [10.0, 30.0],
}


# Odredjivanje ocekivanog rezultata
def get_expected(age, ticket_class, baggage_weight, is_member):

    if type(is_member) is not bool:
        return None

    if baggage_weight not in valid_baggage.get(ticket_class, []):
        return None

    return expected_prices.get((age, ticket_class, is_member))


# Generisanje svih 144 kombinacija
test_cases = []

for age, ticket_class, baggage_weight, is_member in product(
    ages, ticket_classes, baggage_weights, memberships
):
    expected = get_expected(
        age, ticket_class, baggage_weight, is_member
    )

    test_cases.append(
        (age, ticket_class, baggage_weight, is_member, expected)
    )


# Parametrizovano izvrsavanje testova
@pytest.mark.parametrize(
    "age, ticket_class, baggage_weight, is_member, expected",
    test_cases,
    ids=[f"SR{i:03d}" for i in range(1, len(test_cases) + 1)],
)
def test_strong_robust(
    age, ticket_class, baggage_weight, is_member, expected
):
    if expected is None:
        with pytest.raises(ValueError):
            book_flight(
                age, ticket_class, baggage_weight, is_member
            )
    else:
        result = book_flight(
            age, ticket_class, baggage_weight, is_member
        )
        assert result == expected
