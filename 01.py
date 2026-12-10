import sys
from collections import Counter
from math import prod

input = sys.argv[1]

def solve1(nums):
    freqs = Counter(nums)
    return prod( [t[0] for t in freqs.most_common(3)] )


def solve2(nums):
    freqs = Counter(nums)
    return prod( [ t[0] for t in freqs.most_common()[-3:] ] )


with open(input, 'r') as f:
    nums = [int(line.strip()) for line in f]
    print('part 1:', solve1(nums))
    print('part 2:', solve2(nums))
