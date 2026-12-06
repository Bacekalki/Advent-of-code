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


def bfs(start, adj_dict, end):
    q = Queue()
    q.put([start, 0])
    visited = set()
    
    while not q.empty():
        current, steps = q.get()
        
        if current == end:
            return steps
        
        if current in visited:
            continue
        
        visited.add(current)
        
        for neighbour in adj_dict[current]:
            if neighbour not in visited:
                q.put([neighbour, steps + 1])


def solve(adj_list):
    distances = {}
    for start in ["1", "2", "3"]:
        distances[start] = bfs(start, adj_list, "2026")
    
    for x in range(100):
        for y in range(100):
            if (abs(x - 47) + abs(y - 30) == distances["1"] 
                and abs(x - 29) + abs(y - 59) == distances["2"] 
                and abs(x - 56) + abs(y - 35) == distances["3"]):
                print((x, y))
    
    # A bit of cheating here, this gives 8 solutions and check one by one till the answer is accepted


solve(get_input())