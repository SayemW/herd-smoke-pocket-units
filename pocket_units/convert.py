import difflib
import math

from .tables import FACTORS, ALIASES, TEMPERATURE


class UnitError(ValueError):
    pass


def _unknown_message(unit):
    candidates = set(ALIASES) | set(TEMPERATURE)
    for table in FACTORS.values():
        candidates |= set(table)
    msg = f"unknown unit: {unit!r}"
    close = difflib.get_close_matches(unit, sorted(candidates), n=1, cutoff=0.6)
    if close:
        msg += f" (did you mean {close[0]!r}?)"
    return msg


def _find(unit):
    unit = ALIASES.get(unit.lower(), unit.lower())
    if unit in TEMPERATURE:
        return "temperature", unit
    for category, table in FACTORS.items():
        if unit in table:
            return category, unit
    raise UnitError(_unknown_message(unit))


def convert(value, src, dst):
    if not math.isfinite(value):
        raise UnitError("value must be a finite number")
    cat_s, src = _find(src)
    cat_d, dst = _find(dst)
    if cat_s != cat_d:
        raise UnitError(f"cannot convert {cat_s} ({src}) to {cat_d} ({dst})")
    if cat_s == "temperature":
        if src == dst:
            return value
        source_zero, source_scale = TEMPERATURE[src]
        target_zero, target_scale = TEMPERATURE[dst]
        celsius = (value - source_zero) / source_scale
        return celsius * target_scale + target_zero
    table = FACTORS[cat_s]
    return value * table[src] / table[dst]
