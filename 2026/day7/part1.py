from functools import cache

def get_input():
    with open("input.txt", 'r') as file:
        lines = file.readlines()
        adj_dict = {}
        for line in lines:
            if "from" in line:
                splitted = line.strip().split(" ")
                first = splitted[0]
                last = splitted[-1]
                coords = splitted[2]
                x, y = coords.split(",")
                adj_dict[first] = (last, (int(x), int(y)))
            elif "between" in line:
                splitted = line.strip().split(" ")
                adj_dict[splitted[0]] = (splitted[3], splitted[-1])
            else:
                splitted = line.strip().split(" ")
                coords = splitted[-1]
                x, y = coords.split(",")
                adj_dict[splitted[0]] = (int(x), int(y))
        
        return adj_dict


adj_dict = get_input()

@cache
def solve(point: str):
    match adj_dict[point]:
        case (int(), int()):
            return adj_dict[point]
        case (str(), str()):
            x1, y1 = solve(adj_dict[point][0])
            x2, y2 = solve(adj_dict[point][1])
            return (x1 + x2) // 2, (y1 + y2) // 2
        case (str(), (int(), int())):
            x1, y1 = solve(adj_dict[point][0])
            return x1 + adj_dict[point][1][0], y1 + adj_dict[point][1][1]


print(solve("WNBTKP"))
        
    

