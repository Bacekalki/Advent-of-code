
from collections import deque
from heapq import heappush, heappop
import sys

sys.setrecursionlimit(100_000)

SHAPES = ["F", "-", "|", "L", "7", "J"]

SHAPE_CONNECTIONS = {
    "F": (0, 2),  # right, down
    "-": (0, 1),  # right, left
    "|": (2, 3),  # down, up
    "L": (3, 0),  # up, right
    "7": (2, 1),  # down, left
    "J": (3, 1),  # up, left
}

RIGHT, LEFT, DOWN, UP = range(4)

DIRECTIONS = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]

OPPOSITE = [LEFT, RIGHT, UP, DOWN]

PRICES = {
    "F": 5,
    "-": 3,
    "|": 2,
    "L": 11,
    "7": 7,
    "J": 13,
}

SHAPE_INDEX = {s: i for i, s in enumerate(SHAPES)}

ALL_MASK = (1 << 6) - 1

CONNECTION_MASKS = [0] * 4

for shape, directions in SHAPE_CONNECTIONS.items():
    bit = 1 << SHAPE_INDEX[shape]

    for direction in directions:
        CONNECTION_MASKS[direction] |= bit

NON_CONNECTION_MASKS = [
    ALL_MASK ^ mask for mask in CONNECTION_MASKS
]

def get_input():
    with open("input.txt") as file:
        return [list(line.strip()) for line in file]



def initialize(board):

    height = len(board)
    width = len(board[0])
    n = height * width

    domains = [0] * n
    neighbours = [[] for _ in range(n)]
    active = []

    for i in range(height):
        for j in range(width):

            idx = i * width + j

            if board[i][j] == "#":
                continue

            active.append(idx)

            for direction, (di, dj) in enumerate(DIRECTIONS):

                ni = i + di
                nj = j + dj

                if 0 <= ni < height and 0 <= nj < width:
                    neighbour = ni * width + nj

                    if board[ni][nj] != "#":
                        neighbours[idx].append(
                            (neighbour, direction)
                        )

    for idx in active:

        i, j = divmod(idx, width)

        if board[i][j] == ".":
            possible = ALL_MASK
        else:
            possible = 1 << SHAPE_INDEX[board[i][j]]

        valid = 0

        for shape in SHAPES:

            bit = 1 << SHAPE_INDEX[shape]

            if not (possible & bit):
                continue

            valid_shape = True

            for direction, (di, dj) in enumerate(DIRECTIONS):

                if direction not in SHAPE_CONNECTIONS[shape]:
                    continue

                ni = i + di
                nj = j + dj

                if not (
                    0 <= ni < height
                    and 0 <= nj < width
                ):
                    valid_shape = False
                    break

                if board[ni][nj] == "#":
                    valid_shape = False
                    break

            if valid_shape:
                valid |= bit

        domains[idx] = valid

    return domains, neighbours, active, height, width

def propagate(domains, neighbours, queue, trail, versions, heap):

    in_queue = bytearray(len(domains))

    for idx in queue:
        in_queue[idx] = 1

    while queue:

        cell = queue.popleft()
        in_queue[cell] = 0

        current = domains[cell]

        for neighbour, direction in neighbours[cell]:

            neighbour_domain = domains[neighbour]

            connected = current & CONNECTION_MASKS[direction]
            disconnected = current & NON_CONNECTION_MASKS[direction]

            if connected and disconnected:
                continue

            if connected:
                allowed = CONNECTION_MASKS[OPPOSITE[direction]]
            else:
                allowed = NON_CONNECTION_MASKS[OPPOSITE[direction]]

            new_domain = neighbour_domain & allowed

            if new_domain == neighbour_domain:
                continue

            if not new_domain:
                return False

            trail.append((neighbour, neighbour_domain))

            domains[neighbour] = new_domain

            versions[neighbour] += 1

            size = new_domain.bit_count()

            if size > 1:
                heappush(
                    heap,
                    (size, neighbour, versions[neighbour])
                )

            if not in_queue[neighbour]:
                queue.append(neighbour)
                in_queue[neighbour] = 1

    return True


def get_next_cell(heap, domains, versions):

    while heap:

        size, idx, version = heappop(heap)

        if version != versions[idx]:
            continue

        if domains[idx].bit_count() != size:
            continue

        if size > 1:
            return idx

    return None


def rollback(mark, domains, trail, versions, heap):

    while len(trail) > mark:

        idx, old_domain = trail.pop()

        domains[idx] = old_domain
        versions[idx] += 1

        size = old_domain.bit_count()

        if size > 1:
            heappush(
                heap,
                (size, idx, versions[idx])
            )


def find(parent, x):

    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]

    return x


def union(parent, sizes, a, b):

    ra = find(parent, a)
    rb = find(parent, b)

    if ra == rb:
        return False

    if sizes[ra] < sizes[rb]:
        ra, rb = rb, ra

    parent[rb] = ra
    sizes[ra] += sizes[rb]

    return True


def partial_is_possible(domains, neighbours, active):

    n = len(domains)
    total = len(active)

    possible_parent = list(range(n))
    possible_sizes = [1] * n

    forced_parent = list(range(n))
    forced_sizes = [1] * n

    possible_degree = [0] * n
    forced_degree = [0] * n

    for cell in active:

        domain = domains[cell]

        for neighbour, direction in neighbours[cell]:

            if neighbour < cell:
                continue

            opposite = OPPOSITE[direction]

            neighbour_domain = domains[neighbour]

            can_connect = (
                bool(domain & CONNECTION_MASKS[direction])
                and bool(
                    neighbour_domain & CONNECTION_MASKS[opposite]
                )
            )

            if can_connect:

                possible_degree[cell] += 1
                possible_degree[neighbour] += 1

                union(
                    possible_parent,
                    possible_sizes,
                    cell,
                    neighbour
                )

            must_connect = (
                not (domain & NON_CONNECTION_MASKS[direction])
                and not (
                    neighbour_domain
                    & NON_CONNECTION_MASKS[opposite]
                )
            )

            if must_connect:

                forced_degree[cell] += 1
                forced_degree[neighbour] += 1

                if (
                    forced_degree[cell] > 2
                    or forced_degree[neighbour] > 2
                ):
                    return False

                merged = union(
                    forced_parent,
                    forced_sizes,
                    cell,
                    neighbour
                )

                if not merged:

                    root = find(forced_parent, cell)

                    if forced_sizes[root] != total:
                        return False

    for cell in active:

        if possible_degree[cell] < 2:
            return False

    root = find(possible_parent, active[0])

    for cell in active:

        if find(possible_parent, cell) != root:
            return False

    return True


def is_single_loop(domains, neighbours, active):

    if not active:
        return False

    visited = {active[0]}
    queue = deque([active[0]])

    while queue:

        cell = queue.popleft()

        shape_idx = domains[cell].bit_length() - 1
        shape = SHAPES[shape_idx]

        for neighbour, direction in neighbours[cell]:

            if direction not in SHAPE_CONNECTIONS[shape]:
                continue

            if neighbour in visited:
                continue

            neighbour_shape_idx = (
                domains[neighbour].bit_length() - 1
            )

            neighbour_shape = SHAPES[neighbour_shape_idx]

            if OPPOSITE[direction] not in SHAPE_CONNECTIONS[
                neighbour_shape
            ]:
                return False

            visited.add(neighbour)
            queue.append(neighbour)

    return len(visited) == len(active)

def calculate_price(domains, height, width):

    total = 0

    for idx, domain in enumerate(domains):

        if not domain:
            continue

        shape_idx = domain.bit_length() - 1
        shape = SHAPES[shape_idx]

        i, j = divmod(idx, width)

        total += PRICES[shape] * (1 + i + j * 1000)

    return total

def solve(board):

    domains, neighbours, active, height, width = initialize(board)

    if any(not domains[idx] for idx in active):
        return None

    trail = []
    versions = [0] * len(domains)
    heap = []
    
    for idx in active:

        size = domains[idx].bit_count()

        if size > 1:
            heappush(heap, (size, idx, 0))

    initial_queue = deque(active)

    if not propagate(
        domains,
        neighbours,
        initial_queue,
        trail,
        versions,
        heap
    ):
        return None

    if not partial_is_possible(domains, neighbours, active):
        return None

    nodes = 0
    CHECK_INTERVAL = 4

    def search(depth=0):

        nonlocal nodes

        nodes += 1

        cell = get_next_cell(heap, domains, versions)

        if cell is None:

            if is_single_loop(domains, neighbours, active):
                return True

            return False

        original_domain = domains[cell]

        for shape_idx in range(6):

            bit = 1 << shape_idx

            if not (original_domain & bit):
                continue

            mark = len(trail)
            
            trail.append((cell, domains[cell]))

            domains[cell] = bit
            versions[cell] += 1

            valid = propagate(
                domains,
                neighbours,
                deque([cell]),
                trail,
                versions,
                heap
            )

            if valid and depth % CHECK_INTERVAL == 0:

                valid = partial_is_possible(
                    domains,
                    neighbours,
                    active
                )

            if valid:

                if search(depth + 1):
                    return True

            rollback(
                mark,
                domains,
                trail,
                versions,
                heap
            )

        return False

    if not search():
        return None

    print("Search nodes:", nodes)

    return domains

def print_solution(domains, height, width):

    for i in range(height):

        row = []

        for j in range(width):

            domain = domains[i * width + j]

            if not domain:
                row.append("#")
            else:
                shape_idx = domain.bit_length() - 1
                row.append(SHAPES[shape_idx])

        print("".join(row))


if __name__ == "__main__":

    board = get_input()

    solution = solve(board)

    if solution is None:

        print("No solution found.")

    else:

        print_solution(
            solution,
            len(board),
            len(board[0])
        )

        print(
            "Price:",
            calculate_price(
                solution,
                len(board),
                len(board[0])
            )
        )


#My idea was to find the domains of all cells and then pick the one with minimum domain, fix a value and propagate the changes,
#if there is a contradiction, we backtrack. Optimized the code with AI so it can run in reasonable time.