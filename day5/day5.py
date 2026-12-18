import sys
from functools import cmp_to_key

with open(sys.argv[1], 'r') as f:
    rules, pages = ([l.split(s) for l in b.split()] for b, s in zip(f.read().split("\n\n"), "|,"))

key = cmp_to_key(lambda a, b: 1 if [b, a] in rules else -1)

day5a = sum(int(p[len(p)//2]) for p in pages if p == sorted(p, key=key))
day5b = sum(int(s[len(s)//2]) for p in pages if p != (s := sorted(p, key=key)))
print(f"day 5a: {day5a}")
print(f"day 5b: {day5b}")
