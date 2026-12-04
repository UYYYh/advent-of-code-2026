from utils import test_string, puzzle_string

TEST = test_string()
PUZZLE = puzzle_string()

def solve_line(line) -> int:
    n = len(line)
    for period in range(1, n):
        slots = [None] * period

        valid = True
        for i, c in enumerate(line):
            if c == '?':
                continue

            idx = i % period
            if slots[idx] == c:
                continue

            if not slots[idx]:
                slots[idx] = c
                continue

            valid = False
            break

        if valid:
            return period
    return n
            
def part_a(input_str) -> int:
    lines = input_str.splitlines()
    return sum(solve_line(line) for line in lines)

def part_b(input_str: str) -> int:
    line = ''.join(input_str.split())
    return solve_line(line)

def main():
    print(f'Part A test: {part_a(TEST)}')
    print(f'Part A: {part_a(PUZZLE)}')
    print(f'Part B test: {part_b(TEST)}')
    print(f'Part B: {part_b(PUZZLE)}')
    
if __name__ == "__main__":
    main()