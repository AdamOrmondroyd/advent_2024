import sys

with open(sys.argv[1], 'r') as f:
    grid = {
        x + y*1j: v for y, r in enumerate(f.readlines()) for x, v in enumerate(r.strip())
    }
start = next(k for k, v in grid.items() if v == '^')

def walker(grid, start, start_direction = -1j, obstacle=None):
    p = start
    d = start_direction
    while p in grid:
        yield p, d
        while grid.get(p+d) == '#' or p+d==obstacle:
            d *= 1j
        p = p+d

def day6a(grid, start):
    return {w[0] for w in walker(grid, start)}

def day6b(grid, start, obstacle):
    visited = set()
    return any(w if w in visited else visited.add(w)
        for w in walker(grid, start, obstacle=obstacle))

visited = day6a(grid, start)
print(f"day 6a: {len(visited)}")
print(sum(day6b(grid, start, v) for v in visited if grid[v] != '^'))
