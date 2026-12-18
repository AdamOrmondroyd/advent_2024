import re
import sys

pattern = r"mul\(\d+,\d+\)"

day3a = 0

with open(sys.argv[1], 'r') as f:
    for line in f:
        matches = re.findall(pattern, line)
        for match in matches:
            x, y = (int(m) for m in match[4:-1].split(','))
            day3a += x * y

print(f"day 3a: {day3a}")
