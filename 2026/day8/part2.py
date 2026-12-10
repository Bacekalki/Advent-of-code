from math import isqrt

def get_input():
    with open("input.txt", 'r') as file:
        seed, start, length = file.readlines()
        seed = seed.strip().split(" ")[-1]
        start = int(start.strip().split(" ")[-1])
        length = int(length.strip().split(" ")[-1])
        return seed, start, length

def get_ith_character(start, i):
    initial_length = len(start)

    while i > initial_length:
        x = i - initial_length
        n = (isqrt(8 * x + 1) - 1) // 2

        if n * (n + 1) // 2 < x:
            n += 1

        j = i - initial_length - n * (n - 1) // 2

        i = 2 * n - j

    return start[i - 1]


if __name__ == "__main__":
    seed, start, length = get_input()
    ans = ""
    for st in range(100000000000000 + start, 100000000000000 + start + length):
        ans += get_ith_character(seed, st)

    print(ans)
