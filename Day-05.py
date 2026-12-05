from utils import test_string, puzzle_string
from collections.abc import Callable

TEST = test_string()
PUZZLE = puzzle_string()

class Button:
    def __init__(self, effect: Callable[[int], int]):
        self.effect = effect

    def apply(self, value) -> int:
        print(f'{value} -> {self.effect(value)}')
        return self.effect(value)

def octal(value: int) -> int:
    return int(oct(value)[2:])

def make_button(button_str: str) -> Button:
    n = len(button_str)
    body = button_str[1:n - 1]

    if body[0] == '*':
        return Button(lambda v: v * int(body[1:]))

    if body[0] == '/':
        return Button(lambda v: v // int(body[1:]))

    if body == 'oct':
        return Button(lambda v: octal(v))

    if body == 'bksp':
        return Button(lambda v: v // 10)

    s = body.split('->')
    if len(s) == 2:
        a, b = s
        return Button(lambda v: int(str(v).replace(a, b)))

    return Button(lambda v: v * 10 + int(body))

def app(value: int, buttons: list[Button]) -> set[int]:
    return set(button.effect(value) for button in buttons)

def app_4(value: int, buttons: list[Button]) -> set[int]:
    result = set(button.effect(value) for button in buttons)
    return set(v for v in result if v < 10000)


def part_a(input_str: str) -> int:
    buttons = [make_button(button_str) for button_str in input_str.split()]
    result = set([0])
    for _ in range(3):
        result = set(value for num in result for value in app(num, buttons))

    return sum(result)

def part_b(input_str: str) -> int:
    buttons = [make_button(button_str) for button_str in input_str.split()]
    result = set([0])
    while len((new := set(value for num in result for value in app_4(num, buttons)))) > len(result):
        result = new

    return sum(result)

def main():
    print(f'Part A test: {part_a(TEST)}')
    print(f'Part A: {part_a(PUZZLE)}')
    print(f'Part B test: {part_b(TEST)}')
    print(f'Part B: {part_b(PUZZLE)}')
    
if __name__ == "__main__":
    main()