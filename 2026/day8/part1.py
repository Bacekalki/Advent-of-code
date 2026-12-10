def get_input():
    with open("input.txt", 'r') as file:
        seed, start, length = file.readlines()
        seed = seed.strip().split(" ")[-1]
        start = int(start.strip().split(" ")[-1])
        length = int(length.strip().split(" ")[-1])
        return seed, start, length


def solve(seed, start, length):
    password = seed
    step = 1
    while len(password) < start + length:
        print(password)
        s = password[step - 1:step + step - 1]
        password = password + s[::-1]
        step += 1
    
    return password[start - 1:start + length - 1]

print(solve(*get_input()))
        