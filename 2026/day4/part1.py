from itertools import batched
from itertools import combinations

def get_input() -> list[str]:
    with open("input.txt", 'r') as file:
        return list(map(lambda line: line.strip(), file.readlines()))

def match_str(str1, str2) -> bool:
    for c1, c2 in zip(str1, str2):
        if c1 != c2 and c1 != '?' and c2 != '?':
            return False
    
    return True
    

def match(substrings : list[tuple[str]]) -> bool:
    pairs = list(combinations(substrings, 2))
    for a, b in pairs:
        if not match_str(a, b):
            return False
    return True

def solve_one(barcode: str):
    for i in range(1, len(barcode)):
        substrings = list(batched(barcode, i))
        if match(substrings):
            return i
    
    return len(barcode)

def solve(input: list[str]):
    return sum(solve_one(line) for line in input)


if __name__ == "__main__":
    print(solve(get_input()))
        
        
    
    