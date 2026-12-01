import aoc_lube
from collections import Counter
import heapq, math

RAW = aoc_lube.fetch(year=2026, day=1)

def parse_raw():
    return Counter(map(int, RAW.strip().splitlines())).items()

DATA = parse_raw()

def part_one():
    return math.prod(pair[0] for pair in heapq.nlargest(3, DATA, key=lambda x: x[1]))

def part_two():
    return math.prod(pair[0] for pair in heapq.nsmallest(3, DATA, key=lambda x: x[1]))

aoc_lube.submit(year=2026, day=1, part=1, solution=part_one)
aoc_lube.submit(year=2026, day=1, part=2, solution=part_two)
