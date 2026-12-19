import sys
from itertools import combinations, pairwise


def safe(x):
    return all(x1 - x2 in {1, 2, 3} for x1, x2 in pairwise(x)) or all(x2 - x1 in {1, 2, 3} for x1, x2 in pairwise(x))

with open(sys.argv[1], 'r') as f:
    xs = [[int(l) for l in line.strip().split(' ')] for line in f]

s = [safe(x) for x in xs]
day2a = sum(s)
def dampened(x):
    return any(safe(c) for c in combinations(x, len(x)-1))

day2b = day2a + sum(dampened(x) for x, si in zip(xs, s) if not si)

print(f"day 2a: {day2a}")
print(f"day 2b: {day2b}")
