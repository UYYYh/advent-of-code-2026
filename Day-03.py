from utils import test_string, puzzle_string

TEST = test_string()
PUZZLE = puzzle_string()

def part_a(input_str) -> int:
    lines = input_str.splitlines()
    rows, cols = len(lines), len(lines[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if lines[r][c] != '#':
                continue
            for n in range(1, rows):
                nr, nc = r + n, c + n 
                if nr >= rows or nc >= cols:
                    break
                if lines[nr][nc] == '#' and lines[nr][c] == '#' and lines[r][nc] == '#':
                    count += 1



    return count

def part_b(input_str) -> int:
    lines = input_str.splitlines()
    rows, cols = len(lines), len(lines[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if lines[r][c] != '#':
                continue

            for dr in range(1, rows - r):
                for dc in range(cols - c):

                    coords = [
                        (r + dr, c + dc), 
                        (r + dr + dc, c + dc - dr),
                        (r + dc, c - dr)
                    ]                   

                    ok = True
                    for nr, nc in coords:
                        if nr >= rows or nr < 0 or nc >= cols or nc < 0 or lines[nr][nc] != '#':
                            ok = False

                    if ok:
                        count += 1
    return count

def main():
    print(f'Part A test: {part_a(TEST)}')
    print(f'Part A: {part_a(PUZZLE)}')
    print(f'Part B test: {part_b(TEST)}')
    print(f'Part B: {part_b(PUZZLE)}')
    
if __name__ == "__main__":
    main()