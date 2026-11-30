import aoc_lube
from collections import defaultdict
from functools import cmp_to_key

RAW = aoc_lube.fetch(year=2024, day=5)

def parse_raw():
    rules_str, updates_str = RAW.strip().split("\n\n")
    rules = defaultdict(set)
    for line in rules_str.splitlines():
        k, v = map(int, line.split("|"))
        rules[k].add(v)
    updates = [list(map(int, line.split(","))) for line in updates_str.splitlines()]
    return rules, updates

RULES, UPDATES = parse_raw()

def is_update_ordered(update):
    return all(v in RULES[k] for k,v in zip(update, update[1:]))

def part_one():
    return sum(update[len(update) // 2] 
        for update in UPDATES 
        if is_update_ordered(update))

def part_two():
    def comparison(x, y):
        if y in RULES[x]: return -1
        if x in RULES[y]: return 1
        return 0
    res = 0
    for update in UPDATES:
        if not is_update_ordered(update):
            fixed = sorted(update, key=cmp_to_key(comparison))
            res += fixed[len(fixed) // 2]
    return res

aoc_lube.submit(year=2024, day=5, part=1, solution=part_one)
aoc_lube.submit(year=2024, day=5, part=2, solution=part_two)
