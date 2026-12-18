import sys

w = ""
with open(sys.argv[1], 'r') as f:
    for l in f:
        length = len(l.strip())
        w += l.strip()

day4a = 0
used = set()
for i, letter in enumerate(w):
    if letter != 'X':
        continue
    for offset in [1, -1, length, -length, 1+length, -1+length, -length+1, -length-1]:
        if abs(i % length - (i+3*offset) % length) > 3:
            continue
        if 0 <= i + 3*offset < len(w):  # this if is only a single case of accidentally wrapping around
            if w[i+offset] == 'M' and w[i+2*offset] == 'A' and w[i+3*offset] == 'S':
                used |= {i, i+offset, i+2*offset, i+3*offset}
                day4a += 1
print(f"day 4a: {day4a}")

day4b = 0
ms = set("MS")
# for each A, check x and +, each opposite pair is {M, S}
# only really two cases, and A needs to be away from edge
l = length
for i, letter in enumerate(w):
    if letter != 'A':
        continue
    if not 0 < i%length < length-1 or i < length or i > len(w) - length:
        continue
    if ms == {w[i-l-1], w[i+l+1]} and ms == {w[i-l+1], w[i+l-1]}:
        day4b += 1
    # if ms == {w[i-l], w[i+l]} and ms == {w[i-1], w[i+1]}:
    #     day4b += 1
print(f"day 4b: {day4b}")
