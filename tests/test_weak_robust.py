
import pytest
from flight_booking import book_flight


@pytest.mark.parametrize(
    "age, ticket_class, baggage_weight, is_member, expected",
    [
        (15, "Economy", 10.0, True, 70.0),
        (25, "Business", 30.0, False, 250.0),
        (-5, "Economy", 10.0, False, None),
        (125, "Economy", 10.0, False, None),
        (25, "First", 10.0, False, None),
        (25, "Economy", -5.0, False, None),
        (25, "Economy", 45.0, False, None),
        (25, "Economy", 10.0, "yes", None),
        (25, "Economy", 30.0, False, None),
    ],
    ids=[
        "WR01-valid-child-member",
        "WR02-valid-adult-business",
        "WR03-negative-age",
        "WR04-age-above-limit",
        "WR05-invalid-ticket-class",
        "WR06-negative-baggage",
        "WR07-excessive-baggage",
        "WR08-invalid-membership",
        "WR09-dependent-baggage",
    ],
)
def test_weak_robust(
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
