def get_input() -> str:
    with open("input.txt", 'r') as file:
        return "".join(line.strip() for line in file)


def matches(barcode: str, pattern: str) -> bool:
    seq_length = len(pattern)
    instructions = list(pattern)
    for index, char in enumerate(barcode):
        if char != '?':
            if instructions[index % seq_length] == '?':
                instructions[index % seq_length] = char
            elif instructions[index % seq_length] != char:
                return False
                
    return True


def solve_one(barcode: str):
    for i in range(1, len(barcode) + 1):
        if matches(barcode, barcode[:i]):
            return i

    return len(barcode)


print(solve_one(get_input()))