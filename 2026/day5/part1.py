from itertools import product
def get_input() -> list[str]:
    with open("input.txt", 'r') as file:
        return file.readline().strip().split(" ")


def generate_possibilities(buttons : list[str]):
    buttons.append("empty")
    return list(product(buttons, repeat=3))


def calculate_number(instructions):
    start = 0
    for instruction in instructions:
        match instruction:
            case "[oct]":
                start = int(oct(start)[2:])

            case "[bksp]":
                start = start // 10

            case s if s.startswith("[*"):
                a = int(s[2:-1])
                start = a * start

            case s if s.startswith("[/"):
                a = int(s[2:-1])
                start = start // a

            case s if "->" in s:
                a, b = map(int, s[1:-1].split("->"))
                start = int(str(start).replace(str(a), str(b)))

            case s if s.startswith("[") and s.endswith("]"):
                a = int(s[1:-1])
                start = int(str(start) + str(a))
            
            case "empty":
                continue
            
    return start


def solve(input):
    poss = generate_possibilities(input)
    nums = set(calculate_number(p) for p in poss)
    return sum(nums)


print(solve(get_input()))