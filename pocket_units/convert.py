from .tables import FACTORS, ALIASES, TEMPERATURE


class UnitError(ValueError):
    pass


def _find(unit):
    unit = ALIASES.get(unit.lower(), unit.lower())
    if unit in TEMPERATURE:
        return "temperature", unit
    for category, table in FACTORS.items():
        if unit in table:
            return category, unit
    raise UnitError(f"unknown unit: {unit!r}")


def convert(value, src, dst):
    cat_s, src = _find(src)
    cat_d, dst = _find(dst)
    if cat_s != cat_d:
        raise UnitError(f"cannot convert {cat_s} to {cat_d}")
    if cat_s == "temperature":
        if src == dst:
            return value
        source_zero, source_scale = TEMPERATURE[src]
        target_zero, target_scale = TEMPERATURE[dst]
        celsius = (value - source_zero) / source_scale
        return celsius * target_scale + target_zero
    table = FACTORS[cat_s]
    return value * table[src] / table[dst]
