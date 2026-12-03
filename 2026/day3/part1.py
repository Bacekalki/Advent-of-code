def get_input():
    trees = []
    with open("input.txt", 'r') as file:
        lines = file.readlines()
        for index1, line in enumerate(lines):
            for index2, ch in enumerate(line):
                if ch == '#':
                    trees.append((index1, index2))
        return trees

def solve(trees):
    trees_as_set = set(trees)
    squares = 0
    for index, (x1, y1) in enumerate(trees):
        for j in range(index + 1, len(trees)):
            x2, y2 = trees[j]
            if x1 != x2:
                break
            
            side_length = y2 - y1
            if (x1 + side_length, y1) in trees_as_set and (x2 + side_length, y2) in trees_as_set:
                squares += 1
    
    return squares

if __name__ == "__main__":
    print(solve(get_input()))
            
        
            