from collections import Counter
from functools import reduce

def get_input() -> list[int]:
    with open('input.txt', 'r') as file:
        lines : list[str] = file.readlines()
        return [int(line) for line in lines]

def solve(input : list[int]) -> int:
    c = Counter(input)
    least_common = sorted(c.items(), key = lambda x: x[1])[:3]
    return reduce(lambda acc, x: acc * x[0], least_common, 1)

if __name__ == "__main__":
    print(solve(get_input()))