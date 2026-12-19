import sys

with open(sys.argv[1], 'r') as f:
    grid = {
        x + y*1j: v for y, r in enumerate(f.readlines()) for x, v in enumerate(r.strip())
    }

def day6a(grid):
    p = next(k for k, v in grid.items() if v == '^')
    visited = set()
    d = -1j
    while p in grid:
        visited |= {p}
        while grid.get(p+d) == '#':
            d *= 1j
        p = p+d
    return visited

print(f"day 6a: {len(day6a(grid))}")
