import sys
from functools import cmp_to_key, partial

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

# only need the middle value, not the whole ordering
# is the middle one the one which appears the most times in rules involving those in the instructions?
# the wording specifies that the only relevant comparisons are the rules involving elements which 
# are both in the instructions
day5b = 0
def cmp(rulebook, a, b):
    if (b, a) in rulebook:
        return 1
    return -1

for instruction in [ins.split(',') for ins in instructions.split()]:
    if all(
        not (r1 in instruction and r2 in instruction) 
        or instruction.index(r1) < instruction.index(r2)
        for r1, r2 in (rule.split('|') for rule in rules.split())
    ): continue

    print(instruction)
    rulebook = [(r1, r2) for r1, r2 in (rule.split('|') for rule in rules.split()) if set(instruction) >= {r1, r2}]
    s = sorted(instruction, key=cmp_to_key(partial(cmp, rulebook)))
    day5b += int(s[len(s)//2])
print(f"day 5b: {day5b}")
