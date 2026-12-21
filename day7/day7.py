import sys
from operator import add, mul

day7a = 0
day7b = 0

with open(sys.argv[1], 'r') as f:
    for line in f:
        left, right = line.strip().split(':')
        left = int(left)
        right = right.split()
        sa = {int(right[0])}
        sb = sa
        for r in right[1:]:
            r = int(r)
            sa = [fi for f in (add, mul) for si in sa if (fi:=f(si, r))<=left]
            sb = [fi for f in (add, mul, lambda x, y: int(str(x) + str(y))) for si in sb if (fi:=f(si, r))<=left]
        if left in sa:
            day7a += left
        if left in sb:
            day7b += left
print(f"day 7a: {day7a}")
print(f"day 7b: {day7b}")
