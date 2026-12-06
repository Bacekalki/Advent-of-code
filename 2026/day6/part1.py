from collections import defaultdict
from queue import Queue
def get_input():
    with open("input.txt", 'r') as file:
        adj_dict = defaultdict(set)
        for line in file.readlines():
            id, neighbours = line.strip().split("-")
            splitted = neighbours.split(",")
            adj_dict[id].update(splitted)
            for light in splitted:
                adj_dict[light].add(id)
        
        return adj_dict
    
def get_outer(adj_dict):
    return set(map(lambda x: x[0], filter(lambda x: len(x[1]) in {2, 3}, adj_dict.items())))

def get_inner(adj_dict):
    return set(map(lambda x: x[0], filter(lambda x: len(x[1]) == 4, adj_dict.items())))


def bfs(start, adj_dict, outer):
    q = Queue()
    q.put([start, 0])
    visited = set()
    
    while not q.empty():
        current, steps = q.get()
        
        if current in outer:
            return steps
        
        if current in visited:
            continue
        
        visited.add(current)
        
        for neighbour in adj_dict[current]:
            if neighbour not in visited:
                q.put([neighbour, steps + 1])
    

def solve(adj_dict):
    inner = get_inner(adj_dict)
    outer = get_outer(adj_dict)
    
    results = []
    
    for light in inner:
        steps = bfs(light, adj_dict, outer)
        results.append((light, steps))
    
    return sorted(results, key=lambda x: x[1])[-1][0]

print(solve(get_input()))
        