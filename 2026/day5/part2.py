from queue import Queue
def get_input():
    with open("input.txt", 'r') as file:
        return file.readline().strip().split(" ")
    
def get_neighbours(current, buttons):
    neighbours = []
    for button in buttons:
        match button:
            case "[oct]":
                neighbours.append(int(oct(current)[2:]))

            case "[bksp]":
               neighbours.append(current // 10)

            case s if s.startswith("[*"):
                a = int(s[2:-1])
                neighbours.append(a * current)

            case s if s.startswith("[/"):
                a = int(s[2:-1])
                neighbours.append(current // a)

            case s if "->" in s:
                a, b = map(int, s[1:-1].split("->"))
                neighbours.append(int(str(current).replace(str(a), str(b))))

            case s if s.startswith("[") and s.endswith("]"):
                a = int(s[1:-1])
                neighbours.append(int(str(current) + str(a)))
    return neighbours
            


def bfs(buttons):
    q = Queue()
    visited = set()
    q.put(0)
    
    while not q.empty():
        current = q.get()
        
        if current in visited:
            continue
        
        visited.add(current)
        
        for neighbour in get_neighbours(current, buttons):
            if neighbour not in visited and neighbour <= 9999:
                q.put(neighbour)
    
    return sum(visited)


print(bfs(get_input()))