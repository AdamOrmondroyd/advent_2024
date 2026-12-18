import sys

import numpy as np

x = np.loadtxt(sys.argv[1], dtype=int)
x.sort(axis=0)
day1a = abs(np.diff(x, axis=-1)).sum()
print(f"day 1a: {day1a}")
l, r = x[:, 0], x[:, 1]
day1b = (l * (l == r[:, None]).sum(axis=0)).sum()
print(f"day 1b: {day1b}")
