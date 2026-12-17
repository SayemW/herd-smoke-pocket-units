"""Conversion factors and case-insensitive unit names."""

FACTORS = {
    "length": {"m": 1.0, "km": 1000.0, "cm": 0.01, "mm": 0.001, "um": 1e-6,
               "mi": 1609.344, "ft": 0.3048, "in": 0.0254, "yd": 0.9144},
    "mass": {"kg": 1.0, "g": 0.001, "mg": 1e-6,
              "lb": 0.45359237, "oz": 0.028349523125},
    "volume": {"l": 1.0, "ml": 0.001, "gal": 3.785411784,
               "qt": 0.946352946, "pt": 0.473176473},
    "time": {"s": 1.0, "min": 60.0, "h": 3600.0, "d": 86400.0,
             "ms": 0.001, "wk": 604800.0},
}

# Regular singular and plural forms, including US and UK spellings.
_NAMES = {
    "m": ("meter", "metre"), "km": ("kilometer", "kilometre"),
    "cm": ("centimeter", "centimetre"), "mm": ("millimeter", "millimetre"),
    "um": ("micrometer", "micrometre"), "mi": ("mile",), "yd": ("yard",),
    "kg": ("kilogram",), "g": ("gram",), "mg": ("milligram",),
    "lb": ("pound",), "oz": ("ounce",),
    "l": ("liter", "litre"), "ml": ("milliliter", "millilitre"),
    "gal": ("gallon",), "qt": ("quart",), "pt": ("pint",),
    "ms": ("millisecond",), "s": ("second",), "min": ("minute",),
    "h": ("hour",), "d": ("day",), "wk": ("week",),
}
ALIASES = {
    name + suffix: symbol
    for symbol, names in _NAMES.items()
    for name in names
    for suffix in ("", "s")
}
ALIASES.update({"foot": "ft", "feet": "ft", "inch": "in", "inches": "in",
                "µm": "um", "μm": "um", "lbs": "lb", "hr": "h", "hrs": "h"})

# Reading on each scale at 0 °C, and scale units per degree Celsius.
TEMPERATURE = {"c": (0.0, 1.0), "f": (32.0, 1.8), "k": (273.15, 1.0)}
ALIASES.update({"celsius": "c", "fahrenheit": "f", "kelvin": "k",
                "°c": "c", "°f": "f"})
