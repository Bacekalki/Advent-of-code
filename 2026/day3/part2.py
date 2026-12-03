from itertools import combinations
def get_input():
    trees = []
    with open("input.txt", 'r') as file:
        lines = file.readlines()
        for index1, line in enumerate(lines):
            for index2, ch in enumerate(line):
                if ch == '#':
                    trees.append((index1, index2))
        return trees

def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
    

def sorted_square(a, b, c, d):
    ordered = sorted([a, b, c, d], key=lambda x: (x[0], x[1]))
    if manhattan_distance(ordered[0], ordered[3]) != manhattan_distance(ordered[1], ordered[2]) or len(set(ordered)) != 4:
        return -1
    return tuple(ordered)
    

def solve(trees):
    trees_as_set = set(trees)
    squares = set()
    for index, (x1, y1) in enumerate(trees):
        for j in range(index + 1, len(trees)):
            x2, y2 = trees[j]
            
            vertical_diff = abs(x1 - x2)
            horizontal_diff = abs(y1 - y2)
            
            if (x1 + horizontal_diff, y1 + vertical_diff) in trees_as_set and (x2 + horizontal_diff, y2 + vertical_diff) in trees_as_set:
                squares.add(sorted_square((x1, y1), (x2, y2), (x1 + horizontal_diff, y1 + vertical_diff), ((x2 + horizontal_diff, y2 + vertical_diff))))
    
    if -1 in squares:
        return len(squares) - 1
    else:
        return len(squares)

if __name__ == "__main__":
    print(solve(get_input()))