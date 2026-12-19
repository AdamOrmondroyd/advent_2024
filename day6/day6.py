import sys

with open(sys.argv[1], 'r') as f:
    grid = {
        x + y*1j: v for y, r in enumerate(f.readlines()) for x, v in enumerate(r.strip())
    }

def day6a(grid, b=False):
    p = next(k for k, v in grid.items() if v == '^')
    visited = set()
    d = -1j
    while p in grid:
        if b and (p, d) in visited: return True
        visited |= {(p, d)} if b else {p}
        while grid.get(p+d) == '#':
            d *= 1j
        p = p+d
    return False if b else visited

visited = day6a(grid)
print(f"day 6a: {len(visited)}")
print(sum(day6a(grid | {v: '#'}, b=True) for v in visited if grid[v] != '^'))
