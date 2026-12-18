import sys

with open(sys.argv[1], 'r') as f:
    rules, instructions = f.read().split("\n\n")

day5a = sum(
    int(instruction[len(instruction)//2])
    for instruction in [ins.split(',') for ins in instructions.split()]
    if all(
        not (r1 in instruction and r2 in instruction) 
        or instruction.index(r1) < instruction.index(r2)
        for r1, r2 in (rule.split('|') for rule in rules.split())
    )
)
print(f"day 5a: {day5a}")
