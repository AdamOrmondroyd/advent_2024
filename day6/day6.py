import sys

with open(sys.argv[1], 'r') as f:
    grid = {
        x + y*1j: v for y, r in enumerate(f.readlines()) for x, v in enumerate(r.strip())
    }
start = next(k for k, v in grid.items() if v == '^')

def day6a(grid, b=None):
    p = start
    visited = set()
    d = -1j
    while p in grid:
        if b is not None and (p, d) in visited: return True
        visited.add((p, d) if b is not None else p)
        while grid.get(p+d) == '#' or p+d==b:
            d *= 1j
        p = p+d
    return False if b is not None else visited

visited = day6a(grid)
print(f"day 6a: {len(visited)}")
print(sum(day6a(grid, b=v) for v in visited if grid[v] != '^'))
