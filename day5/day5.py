import sys
from functools import cmp_to_key

with open(sys.argv[1], 'r') as f:
    rules, pages = (
        outer(inner(l.split(s)) for l in b.split()) for b, s, outer, inner
        in zip(f.read().split("\n\n"), "|,", (set, list), (tuple, list))
    )

key = cmp_to_key(lambda a, b: 1 if (b, a) in rules else -1)

sorts = [sorted(p, key=key) for p in pages]
day5a = sum(int(p[len(p)//2]) for p, s in zip(pages, sorts) if p == s)
day5b = sum(int(s[len(s)//2]) for p, s in zip(pages, sorts) if p != s)
print(f"day 5a: {day5a}")
print(f"day 5b: {day5b}")
