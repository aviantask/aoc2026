import sys

input = sys.argv[1]

waypoints = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

def distance(start, end):
    if start < end:
        return end - start
    elif start > end:
        return len(waypoints) - start + end
    else:
        return len(waypoints)


def solve1(program):
    total = distance(0, waypoints[program[0]])
    for i in range(1, len(program)):
        total += distance( waypoints[program[i-1]], waypoints[program[i]] )
    return total


with open(input, 'r') as f:
    proograms = [line.strip() for line in f]
    for p in proograms:
        print('part 1:', solve1(p))
