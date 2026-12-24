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
