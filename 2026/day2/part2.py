from collections import Counter
def get_input() -> str:
    with open("input.txt", 'r') as file:
        return file.readline()
    
def rearrange(program: str) -> str:
    c = Counter(program)
    ans = []
    for ch in ['r', 'v', 'b', 'g', 'y', 'o']:
        ans += [ch] * c[ch]
    return "".join(ans)
    

def solve(program: str) -> int:
    current = 'r'
    values = {'r':1, 'o':2, 'y':3, 'g':4, 'b': 5, 'v': 6}
    ans = 0
    to_add = 0
    for ch in program:     
        if values[current] < values[ch]:
            to_add = values[ch] - values[current]
        else:
            to_add = values[ch] + 6 - values[current]
            
        ans += to_add
        current = ch
    return ans

if __name__ == "__main__":
    print(solve(rearrange(get_input())))