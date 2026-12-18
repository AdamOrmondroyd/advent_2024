import sys

import numpy as np

x = np.loadtxt(sys.argv[1])
print(f"{x=}")
x.sort(axis=0)
day1a = abs(np.diff(x, axis=-1)).sum()
print(f"day 1a: {day1a}")
