from utils import test_string, puzzle_string

TEST = test_string()
PUZZLE = puzzle_string()

def part_a(input_str: str) -> int:
    lines = input_str.splitlines()
    return 0

def part_b(input_str: str) -> int:
    lines = input_str.splitlines()
    return 0

def main():
    print(f'Part A test: {part_a(TEST)}')
    print(f'Part A: {part_a(PUZZLE)}')
    print(f'Part B test: {part_b(TEST)}')
    print(f'Part B: {part_b(PUZZLE)}')
    
if __name__ == "__main__":
    main()