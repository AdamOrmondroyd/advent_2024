import sys

with open(sys.argv[1], 'r') as f:
    lines = f.read().split()
l = len(lines[0])
w = "".join(lines)

day4a = sum(
    abs(i % l - (i+3*offset) % l) <= 3 and 0 <= i + 3*offset < len(w)
    and all(w[i+j*offset] == k for j, k in enumerate("XMAS"))
    for i in range(len(w))
    for offset in (dr*l + dc for dr in (-1, 0, 1) for dc in (-1, 0, 1))
)
print(f"day 4a: {day4a}")

day4b = 0
ms = set("MS")
# only really ~two~ one! case~s~, and A needs to be away from edge
day4b = sum(
    letter == 'A' and 0 < i%l < l-1 and l <= i <= len(w) - l
    and ms == {w[i-l-1], w[i+l+1]} and ms == {w[i-l+1], w[i+l-1]}
    for i, letter in enumerate(w)
)
print(f"day 4b: {day4b}")
