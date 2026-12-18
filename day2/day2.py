import sys

import numpy as np


def safe(x, axis=-1):
    d = np.diff(x, axis=axis)
    absd = np.abs(d)
    return ~((np.any(d<0, axis=axis) & np.any(d>0, axis=axis)) | np.any(absd < 1, axis=axis) | np.any(absd > 3, axis=axis))

day2a = 0
day2b = 0
with open(sys.argv[1], 'r') as f:
    for line in f:
        x = np.fromstring(line.strip(), sep=' ', dtype=int)
        if safe(x):
            day2a += 1
            day2b += 1
        else:
            idx = ~np.identity(len(x), dtype=bool)
            x = np.broadcast_to(x, idx.shape)[idx].reshape((-1, idx.shape[-1]-1))
            if np.any(safe(x)):
                day2b += 1

print(f"day 2a: {day2a}")
print(f"day 2b: {day2b}")
