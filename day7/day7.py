import sys
from operator import sub

# all numbers are positive, so use -1 as sentinel

def uncat(a, b):
    m = 10**len(str(b))
    return a // m if a % m == b and a > b else -1

def div(a, b):
    return -1 if a % b else a // b

def solvable(left, right, operators):
    first, *rest = right
    s = [left]
    for r in reversed(rest):
        s = [fi for f in operators for si in s if (fi := f(si, r)) >= first]
    return first in s

with open(sys.argv[1], 'r') as f:
    equations = [(l, r) for l, *r in (map(int, line.replace(':', '').split()) for line in f)]

day7a = sum(l for l, r in equations if solvable(l, r, (sub, div)))
day7b = sum(l for l, r in equations if solvable(l, r, (sub, div, uncat)))
print(f"day 7a: {day7a}")
print(f"day 7b: {day7b}")
