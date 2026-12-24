# stairs

Clock page CLK2612242030A, published 2026-12-24 20:30 UTC.

stairs is one small Python file that works out the number of equal steps for a rise. It needs Python 3 and nothing else.

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 stairs.py 40 15
3 steps of 13.3 cm
$ python3 stairs.py 40 17
3 steps of 13.3 cm
$ python3 stairs.py 40 18
3 steps of 13.3 cm
$ python3 stairs.py 40 19
3 steps of 13.3 cm
$ python3 stairs.py 40 20
2 steps of 20.0 cm
$ python3 stairs.py 90 15
6 steps of 15.0 cm
$ python3 stairs.py 90 17
6 steps of 15.0 cm
$ python3 stairs.py 90 18
5 steps of 18.0 cm
$ python3 stairs.py 90 19
5 steps of 18.0 cm
$ python3 stairs.py 90 20
5 steps of 18.0 cm
$ python3 stairs.py 150 15
10 steps of 15.0 cm
$ python3 stairs.py 150 17
9 steps of 16.7 cm
$ python3 stairs.py 150 18
9 steps of 16.7 cm
$ python3 stairs.py 150 19
8 steps of 18.8 cm
$ python3 stairs.py 150 20
8 steps of 18.8 cm
$ python3 stairs.py 220 15
15 steps of 14.7 cm
$ python3 stairs.py 220 17
13 steps of 16.9 cm
$ python3 stairs.py 220 18
13 steps of 16.9 cm
$ python3 stairs.py 220 19
12 steps of 18.3 cm
$ python3 stairs.py 220 20
11 steps of 20.0 cm
$ python3 stairs.py 270 15
18 steps of 15.0 cm
$ python3 stairs.py 270 17
16 steps of 16.9 cm
$ python3 stairs.py 270 18
15 steps of 18.0 cm
$ python3 stairs.py 270 19
15 steps of 18.0 cm
$ python3 stairs.py 270 20
14 steps of 19.3 cm
$ python3 stairs.py 300 15
20 steps of 15.0 cm
$ python3 stairs.py 300 17
18 steps of 16.7 cm
$ python3 stairs.py 300 18
17 steps of 17.6 cm
$ python3 stairs.py 300 19
16 steps of 18.8 cm
$ python3 stairs.py 300 20
15 steps of 20.0 cm
```

## Import it

```python
>>> from stairs import calc
>>> calc(150, 18)
'9 steps of 16.7'
```

## The whole file

```python
#!/usr/bin/env python3
"""stairs: number of equal steps for a rise."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: total_rise_cm, max_step_cm."""
    return str(ceil(a/b))+' steps of '+str(round(a/ceil(a/b),1))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: stairs.py total_rise_cm max_step_cm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "cm")
```
## About the numbers

Local building rules set limits for step height and depth. Check them before cutting any timber, and measure from finished floor to finished floor.

## Usage

```sh
python3 stairs.py 150 18
```

Output:

```
9 steps of 16.7 cm
```

The arguments, in order, are total_rise_cm, max_step_cm. All of them are plain numbers.

## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Examples

Every row below was printed by the script itself.

| total_rise_cm | max_step_cm | result |
|---|---|---|
| 40 | 15 | 3 steps of 13.3 cm |
| 40 | 17 | 3 steps of 13.3 cm |
| 40 | 18 | 3 steps of 13.3 cm |
| 40 | 19 | 3 steps of 13.3 cm |
| 40 | 20 | 2 steps of 20.0 cm |
| 90 | 15 | 6 steps of 15.0 cm |
| 90 | 17 | 6 steps of 15.0 cm |
| 90 | 18 | 5 steps of 18.0 cm |
| 90 | 19 | 5 steps of 18.0 cm |
| 90 | 20 | 5 steps of 18.0 cm |
| 150 | 15 | 10 steps of 15.0 cm |
| 150 | 17 | 9 steps of 16.7 cm |
| 150 | 18 | 9 steps of 16.7 cm |
| 150 | 19 | 8 steps of 18.8 cm |
| 150 | 20 | 8 steps of 18.8 cm |
| 220 | 15 | 15 steps of 14.7 cm |
| 220 | 17 | 13 steps of 16.9 cm |
| 220 | 18 | 13 steps of 16.9 cm |
| 220 | 19 | 12 steps of 18.3 cm |
| 220 | 20 | 11 steps of 20.0 cm |
| 270 | 15 | 18 steps of 15.0 cm |
| 270 | 17 | 16 steps of 16.9 cm |
| 270 | 18 | 15 steps of 18.0 cm |
| 270 | 19 | 15 steps of 18.0 cm |
| 270 | 20 | 14 steps of 19.3 cm |
| 300 | 15 | 20 steps of 15.0 cm |
| 300 | 17 | 18 steps of 16.7 cm |
| 300 | 18 | 17 steps of 17.6 cm |
| 300 | 19 | 16 steps of 18.8 cm |
| 300 | 20 | 15 steps of 20.0 cm |

