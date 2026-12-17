import sys

from .convert import convert, UnitError


def _label(unit):
    if unit.lower() in ("c", "f"):
        return "°" + unit.upper()
    return unit


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        print("usage: units VALUE FROM TO", file=sys.stderr)
        return 2
    try:
        value = float(args[0])
        result = convert(value, args[1], args[2])
    except (ValueError, UnitError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(f"{args[0]} {_label(args[1])} = {result:.6g} {_label(args[2])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
