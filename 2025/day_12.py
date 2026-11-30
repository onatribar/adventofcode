import aoc_lube
import re

RAW = aoc_lube.fetch(year=2025, day=12)

def parse_raw():
    return RAW.split("\n\n")[-1].splitlines()

DATA = parse_raw()

def part_one():
    # apparently this is sufficient?
    res = 0
    for line in DATA:
        x, y, *counts = list(map(int, re.findall(r"\d+", line)))
        if (x // 3) * (y // 3) >= sum(counts):
            res += 1
    return res

def part_two():
    ... # no part2 :(

aoc_lube.submit(year=2025, day=12, part=1, solution=part_one)
# aoc_lube.submit(year=2025, day=12, part=2, solution=part_two)
