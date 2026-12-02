from utils import test_string, puzzle_string
from collections import Counter

TEST = test_string()
PUZZLE = puzzle_string()

def part_a(input_str) -> int:
    distance = 0
    current = 0
    to_pos = { c: i for i, c in enumerate('roygbv') }

    for colour in input_str:
        nxt = to_pos[colour]
        if nxt > current:
            distance += nxt - current
        else:
            distance += 6 - current + nxt
        current = nxt
    return distance

def part_b(input_str) -> int:
    distance = 0
    current = 0
    to_colour = 'roygbv'
    colours = Counter(input_str)

    n = len(input_str)
    for _ in range(n):
        for i in range(6):
            idx = current - i
            nxt = to_colour[idx]
            if colours[nxt] > 0:
                colours[nxt] -= 1
                distance += 6 - i
                current = idx
                break
    return distance

def main():
    print(f'Part A test: {part_a(TEST)}')
    print(f'Part A: {part_a(PUZZLE)}')
    print(f'Part B test: {part_b(TEST)}')
    print(f'Part B: {part_b(PUZZLE)}')
    
if __name__ == "__main__":
    main()