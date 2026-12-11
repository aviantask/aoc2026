import sys
from collections import Counter
from itertools import pairwise

input_path = sys.argv[1]

waypoints = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

def distance(start, end):
    if start < end:
        return end - start
    elif start > end:
        return len(waypoints) - start + end
    else:
        return len(waypoints)


def solve1(program):
    return sum(
            distance(waypoints[start], waypoints[end]) for start, end in pairwise('r'+program)
    )


def solve2(program):
    counts = Counter(program)
    optimal = ''.join(colour * counts[colour] for colour in 'rvbgyo' )
    return solve1(optimal)


with open(input_path, 'r') as f:
    programs = [line.strip() for line in f]
    for p in programs:
        #print('part 1:', solve1(p))
        print('part 2:', solve2(p))
