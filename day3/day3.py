import re
import sys

day3a = 0
pattern = r"mul\(\d+,\d+\)"

with open(sys.argv[1], 'r') as f:
    for line in f:
        matches = re.findall(pattern, line)
        for match in matches:
            x, y = (int(m) for m in match[4:-1].split(','))
            day3a += x * y

print(f"day 3a: {day3a}")

day3b = 0
pattern = r"mul\(\d+,\d+\)|do\(\)|don\'t\(\)"

with open(sys.argv[1], 'r') as f:
    matches = []
    for line in f:
        matches += re.findall(pattern, line)

do = True
for match in matches:
    if "don't" in match:
        do = False
        continue
    elif "do" in match:
        do = True
        continue
    if do:
        x, y = (int(m) for m in match[4:-1].split(','))
        day3b += x * y

print(f"day 3b: {day3b}")
