import sys

import numpy as np

day2a = 0
with open(sys.argv[1], 'r') as f:
    for line in f:
        x = np.fromstring(line.strip(), sep=' ', dtype=int)
        d = np.diff(x)
        absd = np.abs(d)
        if not((np.any(d<0) and np.any(d>0)) or np.any(absd < 1) or np.any(absd > 3)):
            day2a += 1
print(f"day 2a: {day2a}")
