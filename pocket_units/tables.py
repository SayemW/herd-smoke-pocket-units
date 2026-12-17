"""Conversion tables: category -> {canonical unit: factor to the base unit}.

Other tasks extend these tables (units, aliases, temperature).
"""

FACTORS = {
    "length": {"m": 1.0, "km": 1000.0, "cm": 0.01, "mm": 0.001,
               "mi": 1609.344, "ft": 0.3048, "in": 0.0254, "yd": 0.9144},
    "mass": {"kg": 1.0, "g": 0.001, "lb": 0.45359237, "oz": 0.028349523125},
    "volume": {"l": 1.0, "ml": 0.001, "gal": 3.785411784},
    "time": {"s": 1.0, "min": 60.0, "h": 3600.0, "d": 86400.0},
}

ALIASES = {"kilometre": "km", "kilometer": "km", "mile": "mi", "miles": "mi",
           "meter": "m", "metre": "m", "feet": "ft", "foot": "ft",
           "pound": "lb", "pounds": "lb", "kilogram": "kg", "gram": "g",
           "liter": "l", "litre": "l", "hour": "h", "second": "s"}

# Reading on each scale at 0 °C, and scale units per degree Celsius.
TEMPERATURE = {"c": (0.0, 1.0), "f": (32.0, 1.8), "k": (273.15, 1.0)}
ALIASES.update({"celsius": "c", "fahrenheit": "f", "kelvin": "k",
                "°c": "c", "°f": "f"})
