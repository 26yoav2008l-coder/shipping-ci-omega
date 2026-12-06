import pytest

from src.shipping import calculate_shipping_cost


def test_shipping_cost_in_kg():
    assert calculate_shipping_cost(2.5, unit="kg", base_rate_per_kg=10.0) == 25.0


def test_shipping_cost_converts_pounds_to_kg():
    assert calculate_shipping_cost(1.0, unit="lb", base_rate_per_kg=10.0) == 4.54


@pytest.mark.parametrize(
    ("weight", "unit", "rate", "expected"),
    [
        (1.0, "kg", 15.0, 15.0),
        (500.0, "g", 20.0, 10.0),
        (2.0, "kg", 0.0, 0.0),
    ],
)
def test_shipping_cost_parametrized(weight, unit, rate, expected):
    assert calculate_shipping_cost(weight, unit=unit, base_rate_per_kg=rate) == expected


@pytest.mark.parametrize(
    ("weight", "unit", "rate"),
    [
        (0.0, "kg", 10.0),
        (-3.0, "kg", 10.0),
        (2.0, "kg", -5.0),
    ],
)
def test_shipping_cost_invalid_inputs_raise_value_error(weight, unit, rate):
    with pytest.raises(ValueError):
        calculate_shipping_cost(weight, unit=unit, base_rate_per_kg=rate)