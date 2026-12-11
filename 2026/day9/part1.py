from collections import defaultdict
from itertools import combinations

def get_input():
    with open("input.txt", 'r') as file:
        return [list(line.strip()) for line in file]


def get_neighbour_indexes(i, j, board):
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    words = ["right", "left", "down", "up"]
    return defaultdict(lambda: "#", {word : board[i + dx][j + dy] for word, (dx, dy) in zip(words, directions) if 0 <= i + dx < len(board) and 0 <= j + dy < len(board[0])})

def get_shapes_for_direction(direction):
    match direction:
        case "down":
            return {".", "|", "L", "J"}
        case "left":
            return {".", "-", "L", "F"}
        case "right":
            return {".", "-", "7", "J"}
        case "up":
            return {".", "|", "F", "7"}
    

def is_shape_possible(shape, neighbours):
    shapes_dict = {"F" : ["right", "down"], "-": ["left", "right"], "|": ["up", "down"], "L": ["up", "right"], "7": ["down", "left"], "J": ["up", "left"]}
    d1, d2 = shapes_dict[shape]
    return neighbours[d1] in get_shapes_for_direction(d1) and neighbours[d2] in get_shapes_for_direction(d2)

def is_determined(neighbours):
    pairs = list(combinations(["left", "right", "up", "down"], 2))
    for d1, d2 in pairs:
        if neighbours[d1] in get_shapes_for_direction(d1) - {"."} and neighbours[d2] in get_shapes_for_direction(d2) - {"."}:
            return tuple(sorted((d1, d2)))

def print_board(board):
    for row in board:
        print(" ".join(row))
        
            

def solve(board):
    shapes_dict = {
        ("down", "up"): "|",
        ("left", "right"): "-",
        ("left", "up"): "J",
        ("down", "left"): "7",
        ("down", "right"): "F",
        ("right", "up"): "L"
    }

    changed = True

    while changed:
        changed = False

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == '.':
                    neighbours = get_neighbour_indexes(i, j, board)
                    res = is_determined(neighbours)

                    if isinstance(res, tuple):
                        board[i][j] = shapes_dict[res]
                        changed = True
                        continue

                    possible_shapes = []
                    for shape in ["-", "J", "L", "F", "|", "7"]:
                        if is_shape_possible(shape, neighbours):
                            possible_shapes.append(shape)

                    if len(possible_shapes) == 1:
                        board[i][j] = possible_shapes[0]
                        changed = True

    return

def calculate_price(board):
    prices_dict = defaultdict(int, {"-" : 3, "7": 7, "F": 5, "J": 13, "|": 2, "L": 11})
    sum = 0
    for i in range(len(board)):
        for j in range(len(board[0])):
            sum += (prices_dict[board[i][j]] * (1 + i + j * 1000))
    return sum
            


if __name__ == "__main__":
    board = get_input()
    solve(board)
    print(calculate_price(board))
    