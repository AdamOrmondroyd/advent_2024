import sys

day7a = 0
day7b = 0

with open(sys.argv[1], 'r') as f:
    for line in f:
        left, right = line.strip().split(':')
        left = int(left)
        right = right.split()
        sa = {int(right[0])}
        sb = sa
        for r in right[1:]:
            r = int(r)
            sa = [si * r for si in sa] + [si + r for si in sa]
            sb = [si * r for si in sb] + [si + r for si in sb] + [int(str(si) + str(r)) for si in sb]
        if left in sa:
            day7a += left
        if left in sb:
            day7b += left
print(f"day 7a: {day7a}")
print(f"day 7b: {day7b}")
