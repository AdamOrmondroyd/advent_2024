import sys
from operator import sub


def uncat(a, b):
    a, b = map(str, (a, b))
    if len(a) <= len(b) or a[-len(b):] != b:
        return -1
    return int(a[:-len(b)])

def div(a, b):
    return -1 if a % b else a // b

def solvable(left, right, operators):
    s = [left]
    right0 = right[0]
    for r in right[:0:-1]:
        s = [fi for f in operators for si in s if (fi:=f(si, r))>=right0]
    return right0 in s

with open(sys.argv[1], 'r') as f:
    equations = [(l, r) for l, *r in (map(int, line.replace(':', '').split()) for line in f)]

day7a = sum(l for l, r in equations if solvable(l, r, (sub, div)))
day7b = sum(l for l, r in equations if solvable(l, r, (sub, div, uncat)))
print(f"day 7a: {day7a}")
print(f"day 7b: {day7b}")
