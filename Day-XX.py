from utils import test_string, puzzle_string

def part_a(test: bool = False) -> int:
    input_str = test_string() if test else puzzle_string()
    lines = input_str.splitlines()
    return 0

def part_b(test: bool = False) -> int:
    input_str = test_string() if test else puzzle_string()
    lines = input_str.splitlines()
    return 0

def main():
    print(f'Part A test: {part_a(test=True)}')
    print(f'Part A: {part_a(test=False)}')
    print(f'Part B test: {part_b(test=True)}')
    print(f'Part B: {part_b(test=False)}')
    
if __name__ == "__main__":
    main()