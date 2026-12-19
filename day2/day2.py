import sys
from itertools import combinations, pairwise


def safe(x):
    if x[1] < x[0]: x = x[::-1]
    return all(x2 - x1 in {1, 2, 3} for x1, x2 in pairwise(x))

def dampened(x):
    return any(safe(c) for c in combinations(x, len(x)-1))

with open(sys.argv[1], 'r') as f:
    xs = [[int(l) for l in line.split()] for line in f]

ss = [safe(x) for x in xs]
day2a = sum(ss)
day2b = day2a + sum(dampened(x) for x, s in zip(xs, ss) if not s)

print(f"day 2a: {day2a}")
print(f"day 2b: {day2b}")
