# pocket-units

A tiny command-line unit converter, in Python, with no dependencies.

```
$ units 5 km mi
5 km = 3.10686 mi
$ units 100 F C
100 °F = 37.7778 °C
```

What it should do, to start with:

- length, mass, volume, temperature and time
- friendly errors for unknown or mismatched units, with a suggestion
- tests that run with `python -m unittest`
- install with `pip install .` and run as `units`

License: MIT.

## Usage

```
pip install .
units VALUE FROM TO
```

Units can be given by symbol or name (`km`, `kilometre`, `°F`, `fahrenheit`).
Run the tests with `python -m unittest`. Unknown units get a suggestion:

```
$ units 1 kilomter mi
error: unknown unit: 'kilomter' (did you mean 'kilometer'?)
```

## Supported units

| Category | Symbols |
| --- | --- |
| Length | µm (or um), mm, cm, m, km, in, ft, yd, mi |
| Mass | mg, g, kg, oz, lb |
| Volume | mL, L, pt, qt, gal |
| Time | ms, s, min, h, d, wk |
| Temperature | C (°C), F (°F), K |

Symbols and names are case-insensitive. Most names accept singular and
plural forms, including US and UK spellings such as `meters` and `metres`.
Pints, quarts and gallons use US liquid measures.

## Supported Python versions

Python 3.8 or newer (`requires-python = ">=3.8"`). The test suite was run with
`python -m unittest` on Python 3.8, 3.9 and 3.13 (via `uv run --python X --no-project`)
and passes on all three.
