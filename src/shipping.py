import pint

_ureg = pint.UnitRegistry()


def calculate_shipping_cost(
    weight: float, unit: str = "kg", base_rate_per_kg: float = 10.0
) -> float:
    """Calculate shipping cost after normalizing weight to kilograms."""
    if weight <= 0:
        raise ValueError("Weight must be positive")
    if base_rate_per_kg < 0:
        raise ValueError("Base rate cannot be negative")

    quantity = weight * _ureg(unit)
    weight_in_kg = quantity.to("kilogram").magnitude
    return round(weight_in_kg * base_rate_per_kg, 2)