import sys
from collections import Counter
from math import prod

input = sys.argv[1]

def solve1(nums):
    freqs = Counter(nums)
    result = prod( [t[0] for t in freqs.most_common(3)] )
    print('part 1:', result)


with open(input, 'r') as f:
    nums = [int(line.strip()) for line in f]
    solve1(nums)
