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
