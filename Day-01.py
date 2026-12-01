from utils import test_string, puzzle_string
from collections import Counter
from heapq import nlargest, nsmallest
from math import prod

TEST = test_string()
PUZZLE = puzzle_string()

def part_a(input_str) -> int:
    lines = input_str.splitlines()
    count = Counter(lines)
    largests = nlargest(3, count, key=lambda num: count[num])
    return prod(map(int, largests))

def part_b(input_str) -> int:
    lines = input_str.splitlines()
    count = Counter(lines)
    largests = nsmallest(3, count, key=lambda num: count[num])
    return prod(map(int, largests))

def main():
    print(f'Part A test: {part_a(TEST)}')
    print(f'Part A: {part_a(PUZZLE)}')
    print(f'Part B test: {part_b(TEST)}')
    print(f'Part B: {part_b(PUZZLE)}')
    
if __name__ == "__main__":
    main()