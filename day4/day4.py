import sys

w = ""
with open(sys.argv[1], 'r') as f:
    for l in f:
        length = len(l.strip())
        w += l.strip()

day4a = 0
for i, _ in enumerate(w):
    for offset in [1, -1, length, -length, 1+length, -1+length, -length+1, -length-1]:
        day4a += (abs(i % length - (i+3*offset) % length) <= 3
                  and 0 <= i + 3*offset < len(w)
                  and all(w[i+j*offset] == k for j, k in enumerate("XMAS")))
print(f"day 4a: {day4a}")

day4b = 0
ms = set("MS")
# for each A, check x and +, each opposite pair is {M, S}
# only really two cases, and A needs to be away from edge
l = length
for i, letter in enumerate(w):
    if (letter != 'A' or not 0 < i%length < length-1
        or i < length or i > len(w) - length):
        continue
    day4b += ms == {w[i-l-1], w[i+l+1]} and ms == {w[i-l+1], w[i+l-1]}
    # if ms == {w[i-l], w[i+l]} and ms == {w[i-1], w[i+1]}:
    #     day4b += 1
print(f"day 4b: {day4b}")
