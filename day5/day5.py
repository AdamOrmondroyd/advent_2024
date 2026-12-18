import sys

with open(sys.argv[1], 'r') as f:
    rules, pages = (
        outer(inner(l.split(s)) for l in b.split()) for b, s, outer, inner
        in zip(f.read().split("\n\n"), "|,", (set, list), (tuple, list))
    )

# a page's position is decided by how many other pages in the update it must come before
sorts = [sorted(p, key=lambda x: - sum((x, y) in rules for y in p)) for p in pages]
day5a = sum(int(p[len(p)//2]) for p, s in zip(pages, sorts) if p == s)
day5b = sum(int(s[len(s)//2]) for p, s in zip(pages, sorts) if p != s)
print(f"day 5a: {day5a}")
print(f"day 5b: {day5b}")
