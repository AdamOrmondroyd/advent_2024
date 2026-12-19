import sys
from itertools import pairwise

with open(sys.argv[1], 'r') as f:
    grid = {
        x + y*1j: v for y, r in enumerate(f.readlines()) for x, v in enumerate(r.strip())
    }
start = next(k for k, v in grid.items() if v == '^')

def walker(grid, start=(start, -1j), obstacle=None):
    p, d = start
    while p in grid:
        yield p, d
        while grid.get(p+d) == '#' or p+d == obstacle:
            d *= 1j
        p = p+d

def day6b(grid, start, obstacle):
    visited = set()
    return any(w if w in visited else visited.add(w)
        for w in walker(grid, start, obstacle=obstacle))

visited = [w for w in walker(grid)]
print(f"day 6a: {len({v[0] for v in visited})}")
first = {o[0]: s for o, s in pairwise(reversed(visited))}
print(sum(day6b(grid, s, o) for o, s in first.items() if o != start))
