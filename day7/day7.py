import sys
from operator import add, mul


def solvable(left, right, operators):
    s = [right[0]]
    for r in right[1:]:
        s = [fi for f in operators for si in s if (fi:=f(si, r))<=left]
    return left in s

with open(sys.argv[1], 'r') as f:
    equations = [(l, r) for l, *r in (map(int, line.replace(':', '').split()) for line in f)]

day7a = sum(l for l, r in equations if solvable(l, r, (add, mul)))
day7b = sum(l for l, r in equations if solvable(l, r, (add, mul, lambda x, y: int(str(x) + str(y)))))
print(f"day 7a: {day7a}")
print(f"day 7b: {day7b}")
