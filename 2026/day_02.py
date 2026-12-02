import aoc_lube
from collections import Counter

DATA = aoc_lube.fetch(year=2026, day=2).strip()
WAYPOINT = "roygbv"
N = len(WAYPOINT)

def calculate_distance(idx_cur, idx_next):
    return (idx_next - idx_cur) % N or N 

def part_one():
    res, idx_cur = 0, 0
    for ch in DATA:
        idx_next = WAYPOINT.index(ch)
        res += calculate_distance(idx_cur, idx_next) 
        idx_cur = idx_next
    return res

def part_two():
    freqs = Counter(DATA)
    res, idx_cur = freqs["r"] * N, 0
    for ch in WAYPOINT[-1:0:-1]:
        if ch in freqs.keys():
            idx_next = WAYPOINT.index(ch)
            res += calculate_distance(idx_cur, idx_next) + (freqs[ch] - 1) * N
            idx_cur = idx_next
    return res

aoc_lube.submit(year=2026, day=2, part=1, solution=part_one)
aoc_lube.submit(year=2026, day=2, part=2, solution=part_two)
