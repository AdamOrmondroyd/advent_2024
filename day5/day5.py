import sys

with open(sys.argv[1], 'r') as f:
    rules, instructions = f.read().split("\n\n")
rules = rules.split()
instructions = instructions.split()

day5a = 0
for instruction in instructions:
    ok = all(
        not (r1 in instruction and r2 in instruction) 
        or instruction.find(r1) < instruction.find(r2)
        for r1, r2 in (rule.split('|') for rule in rules)
    )
    if ok:
        i = instruction.split(',')
        day5a += int(i[len(i)//2])
print(f"day 5a: {day5a}")
