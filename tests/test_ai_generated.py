import pytest
from flight_booking import book_flight


# ==========================================================
# 1. VALIDNE REZERVACIJE I GRANICNE VRIJEDNOSTI
# ==========================================================

@pytest.mark.parametrize(
    "age, ticket_class, baggage_weight, is_member, expected",
    [
        # Sve kombinacije klase, starosti i clanstva
        pytest.param(25, "Economy", 15.0, False, 100.00, id="TC01"),
        pytest.param(15, "Economy", 10.0, False, 80.00, id="TC02"),
        pytest.param(25, "Economy", 15.0, True, 90.00, id="TC03"),
        pytest.param(15, "Economy", 10.0, True, 70.00, id="TC04"),

        pytest.param(25, "Business", 30.0, False, 250.00, id="TC05"),
        pytest.param(15, "Business", 35.0, False, 200.00, id="TC06"),
        pytest.param(25, "Business", 30.0, True, 225.00, id="TC07"),
        pytest.param(15, "Business", 35.0, True, 175.00, id="TC08"),

        # Granicne vrijednosti starosti
        pytest.param(0, "Economy", 10.0, False, 80.00, id="TC09"),
        pytest.param(1, "Economy", 10.0, False, 80.00, id="TC10"),
        pytest.param(16, "Economy", 10.0, False, 80.00, id="TC11"),
        pytest.param(17, "Economy", 10.0, False, 80.00, id="TC12"),
        pytest.param(18, "Economy", 10.0, False, 100.00, id="TC13"),
        pytest.param(19, "Economy", 10.0, False, 100.00, id="TC14"),
        pytest.param(119, "Economy", 10.0, False, 100.00, id="TC15"),
        pytest.param(120, "Economy", 10.0, False, 100.00, id="TC16"),

        # Granicne vrijednosti prtljaga
        pytest.param(25, "Economy", 0.0, False, 100.00, id="TC17"),
        pytest.param(25, "Economy", 0.01, False, 100.00, id="TC18"),
        pytest.param(25, "Economy", 19.99, False, 100.00, id="TC19"),
        pytest.param(25, "Economy", 20.0, False, 100.00, id="TC20"),
        pytest.param(25, "Business", 39.99, False, 250.00, id="TC21"),
        pytest.param(25, "Business", 40.0, False, 250.00, id="TC22"),

        # Skrivena domena - negativna nula
        pytest.param(25, "Economy", -0.0, False, 100.00, id="TC23"),
    ]
)
def test_valid_booking(
    age, ticket_class, baggage_weight, is_member, expected
):
    result = book_flight(
        age, ticket_class, baggage_weight, is_member
    )

    assert result == expected


# ==========================================================
# 2. NEVALIDNA STAROST
# ==========================================================

@pytest.mark.parametrize(
    "age",
    [
        pytest.param(-1, id="TC24"),
        pytest.param(-5, id="TC25"),
        pytest.param(121, id="TC26"),
        pytest.param(150, id="TC27"),
        pytest.param(15.5, id="TC28"),
        pytest.param(25.0, id="TC29"),
        pytest.param("25", id="TC30"),
        pytest.param("abc", id="TC31"),
        pytest.param(True, id="TC32"),
        pytest.param(False, id="TC33"),
        pytest.param(None, id="TC34"),
        pytest.param([25], id="TC35"),
    ]
)
def test_invalid_age(age):
    with pytest.raises(ValueError):
        book_flight(age, "Economy", 10.0, False)


# ==========================================================
# 3. NEVALIDNA KLASA KARTE
# ==========================================================

@pytest.mark.parametrize(
    "ticket_class",
    [
        pytest.param("First", id="TC36"),
        pytest.param("economy", id="TC37"),
        pytest.param("BUSINESS", id="TC38"),
        pytest.param("", id="TC39"),
        pytest.param(" Economy", id="TC40"),
        pytest.param("Business ", id="TC41"),
        pytest.param(100, id="TC42"),
        pytest.param(True, id="TC43"),
        pytest.param(None, id="TC44"),
        pytest.param(["Economy"], id="TC45"),
    ]
)
def test_invalid_ticket_class(ticket_class):
    with pytest.raises(ValueError):
        book_flight(25, ticket_class, 10.0, False)


# ==========================================================
# 4. NEVALIDNA TEZINA PRTLJAGA
# ==========================================================

@pytest.mark.parametrize(
    "ticket_class, baggage_weight",
    [
        pytest.param("Economy", -0.01, id="TC46"),
        pytest.param("Business", -5.0, id="TC47"),
        pytest.param("Economy", 20.01, id="TC48"),
        pytest.param("Business", 40.01, id="TC49"),
        pytest.param("Economy", float("nan"), id="TC50"),
        pytest.param("Economy", float("inf"), id="TC51"),
        pytest.param("Business", float("-inf"), id="TC52"),
        pytest.param("Economy", "15.0", id="TC53"),
        pytest.param("Economy", True, id="TC54"),
        pytest.param("Economy", None, id="TC55"),
        pytest.param("Economy", [15.0], id="TC56"),
    ]
)
def test_invalid_baggage_weight(ticket_class, baggage_weight):
    with pytest.raises(ValueError):
        book_flight(25, ticket_class, baggage_weight, False)


# ==========================================================
# 5. NEVALIDNO CLANSTVO
# ==========================================================

@pytest.mark.parametrize(
    "is_member",
    [
        pytest.param(0, id="TC57"),
        pytest.param(1, id="TC58"),
        pytest.param(2, id="TC59"),
        pytest.param(0.0, id="TC60"),
        pytest.param(1.0, id="TC61"),
        pytest.param("True", id="TC62"),
        pytest.param("False", id="TC63"),
        pytest.param("", id="TC64"),
        pytest.param(None, id="TC65"),
        pytest.param([], id="TC66"),
    ]
)
def test_invalid_membership(is_member):
    with pytest.raises(ValueError):
        book_flight(25, "Economy", 10.0, is_member)


# ==========================================================
# 6. NEVALIDNE KOMBINACIJE PARAMETARA
# ==========================================================

@pytest.mark.parametrize(
    "age, ticket_class, baggage_weight, is_member",
    [
        pytest.param(25, "Economy", 30, False, id="TC67"),
        pytest.param(15, "Economy", 30.0, True, id="TC68"),
        pytest.param(-5, "Economy", 50.0, False, id="TC69"),
        pytest.param(121, "First", -1.0, "True", id="TC70"),
    ]
)
def test_invalid_combinations(
    age, ticket_class, baggage_weight, is_member
):
    with pytest.raises(ValueError):
        book_flight(
            age, ticket_class, baggage_weight, is_member
        )