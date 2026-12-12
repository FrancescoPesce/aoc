import heapq
import math
from queue import Queue

"""Parse the input."""

with open("Day12.txt", "r") as f:
    data = f.read()[:-1]

room_data = data.split("\n\n\n")
rooms = []
mundane_maps = {}
recursive_maps = {}
for room in room_data:
    split_room = room.split("\n\n")
    name = split_room[0][6]
    rooms.append(name)
    recursive_maps[name] = split_room[1].split("\n")
    mundane_maps[name] = split_room[2].split("\n")

N = len(mundane_maps[rooms[0]])
assert N == len(mundane_maps[rooms[0]][0])
assert N % 2 == 1

""" Part 1. """


# BFS on a mundane map.
def bfs_mundane(grid, start, end):
    q = Queue()
    q.put((start, 0))
    visited = {start}
    while not q.empty():
        pos, distance = q.get()
        if pos == end:
            return distance

        for neigh in [
            (pos[0] - 1, pos[1]),
            (pos[0] + 1, pos[1]),
            (pos[0], pos[1] - 1),
            (pos[0], pos[1] + 1),
        ]:
            if (
                neigh[0] >= 0
                and neigh[0] < N
                and neigh[1] >= 0
                and neigh[1] < N
                and grid[neigh[0]][neigh[1]] == "."
                and neigh not in visited
            ):
                q.put((neigh, distance + 1))
                visited.add(neigh)

    return math.inf


# Get fastest paths on the mundane maps.
entrances = {
    "left": (N // 2, 0),
    "right": (N // 2, N - 1),
    "top": (0, N // 2),
    "bottom": (N - 1, N // 2),
}
mundane_distances = {}
for room, grid in mundane_maps.items():
    room_distances = {}
    for start in ["left", "right", "top", "bottom"]:
        ends = ["left", "right", "top", "bottom"]
        ends.remove(start)
        for end in ends:
            distance = bfs_mundane(grid, entrances[start], entrances[end])
            room_distances[(start, end)] = distance
    mundane_distances[room] = room_distances


# A* on a recursive map with 1 recursion level.
# Nodes are points on the edges that connect rooms.
# Points are staggered along x or along y, so a room = 2 units.
def astar_recursive_base(grid_name, start, end):
    f_function = {start: 0}
    g_function = {start: 0}
    open = []
    closed = set()
    heapq.heappush(open, (0, start))
    grid = recursive_maps[grid_name]

    while len(open) > 0:
        f, pos = heapq.heappop(open)
        if pos == end:
            return f
        closed.add(pos)

        if pos[1] % 2 == 1:  # Staggered on x.
            top_tile = ((pos[0] // 2) - 1, pos[1] // 2)
            bottom_tile = (pos[0] // 2, pos[1] // 2)
            neighs = [
                (("bottom", "right"), (pos[0] - 1, pos[1] + 1), top_tile),
                (("top", "right"), (pos[0] + 1, pos[1] + 1), bottom_tile),
                (("bottom", "top"), (pos[0] - 2, pos[1]), top_tile),
                (("top", "bottom"), (pos[0] + 2, pos[1]), bottom_tile),
                (("bottom", "left"), (pos[0] - 1, pos[1] - 1), top_tile),
                (("top", "left"), (pos[0] + 1, pos[1] - 1), bottom_tile),
            ]
        else:  # Staggered on y.
            left_tile = (pos[0] // 2, (pos[1] // 2) - 1)
            right_tile = (pos[0] // 2, pos[1] // 2)
            neighs = [
                (("left", "right"), (pos[0], pos[1] + 2), right_tile),
                (("left", "top"), (pos[0] - 1, pos[1] + 1), right_tile),
                (("left", "bottom"), (pos[0] + 1, pos[1] + 1), right_tile),
                (("right", "top"), (pos[0] - 1, pos[1] - 1), left_tile),
                (("right", "bottom"), (pos[0] + 1, pos[1] - 1), left_tile),
                (("right", "left"), (pos[0], pos[1] - 2), left_tile),
            ]

        for neigh in neighs:
            direction, position, tile_idx = neigh
            if (
                position in closed
                or tile_idx[0] < 0
                or tile_idx[0] >= N
                or tile_idx[1] < 0
                or tile_idx[1] >= N
            ):
                continue
            tile_type = grid[tile_idx[0]][tile_idx[1]]
            tile_cost = mundane_distances[tile_type][direction] + 1

            g = g_function[pos] + tile_cost
            h = (abs(end[0] - position[0]) + abs(end[1] - position[1])) * N // 2
            f = g + h
            if position not in f_function or f < f_function[position]:
                heapq.heappush(open, (f, position))
                f_function[position] = f
                g_function[position] = g
    return math.inf


"""
# A* on a recursive map with >=1 recursion level.
def astar_recursive_general(recursion_level, grid_name, start, end):
    assert recursion_level >= 1
    if recursion_level == 1:
        return astar_recursive_base(grid_name, start, end)

    f_function = {start: 0}
    g_function = {start: 0}
    open = []
    closed = set()
    heapq.heappush(open, (0, start))
    grid = recursive_maps[grid_name]
    macrotile_size = (N ** (recursion_level - 1)) * 2

    while len(open) > 0:
        f, pos = heapq.heappop(open)
        if pos == end:
            return f
        closed.add(pos)

        if pos[1] % 2 == 1:  # Staggered on x.
            top_tile = ((pos[0] // macrotile_size) - 1, pos[1] // macrotile_size)
            bottom_tile = (pos[0] // macrotile_size, pos[1] // macrotile_size)
            top_start = (2 * N, pos[1] % macrotile_size)
            bottom_start = (0, pos[1] % macrotile_size)
            tiles = [(top_start, top_tile), (bottom_start, bottom_tile)]
        else:  # Staggered on y.
            left_tile = (pos[0] // macrotile_size, (pos[1] // macrotile_size) - 1)
            right_tile = (pos[0] // macrotile_size, pos[1] // macrotile_size)
            left_start = (pos[0] % macrotile_size, 2 * N)
            right_start = (pos[0] % macrotile_size, 0)
            tiles = [(right_start, right_tile), (left_start, left_tile)]

        for tile in tiles:
            tile_start, tile_idx = tile
            if (
                tile_idx[0] < 0
                or tile_idx[0] >= N
                or tile_idx[1] < 0
                or tile_idx[1] >= N
            ):
                continue
            tile_type = grid[tile_idx[0]][tile_idx[1]]
            tile_paths = get_all_paths_general(
                recursion_level - 1, tile_type, tile_start
            )

            for tile_end, tile_cost in tile_paths.items():
                tile_end_pos = (
                    tile_end[0] + tile_idx[0] * macrotile_size,
                    tile_end[1] + tile_idx[1] * macrotile_size,
                )
                g = g_function[pos] + tile_cost
                h = (
                    (abs(end[0] - tile_end_pos[0]) + abs(end[1] - tile_end_pos[1]))
                    * N
                    // 2
                )
                f = g + h
                if tile_end_pos not in f_function or f < f_function[tile_end_pos]:
                    heapq.heappush(open, (f, tile_end_pos))
                    f_function[tile_end_pos] = f
                    g_function[tile_end_pos] = g
    return math.inf
"""


# Get all possible paths between edges with 1 recursion level.
def get_all_paths_base(grid_name):
    starts = (
        [(2 * i + 1, 0) for i in range(N)]
        + [(2 * i + 1, 2 * N) for i in range(N)]
        + [(0, 2 * i + 1) for i in range(N)]
        + [(2 * N, 2 * i + 1) for i in range(N)]
    )
    ends = starts

    distances = {}
    connected = []
    for start in starts:
        distances[start] = {}
        valid_ends = []
        for end in ends:
            if start == end:
                continue
            distance = astar_recursive_base(grid_name, start, end)
            if distance != math.inf:
                distances[start][end] = distance
                valid_ends.append(end)
        if len(valid_ends) > 0:
            found = False
            for conn in connected:
                if start in conn:
                    found = True
                    break
            if not found:
                connected.append([start] + valid_ends)

    cheaper_distances = {}
    for conn in connected:
        for start in conn:
            for end in conn:
                if start == end:
                    continue
                if start not in cheaper_distances:
                    cheaper_distances[start] = {}
                cheaper_distances[start][end] = distances[start][end]
    return cheaper_distances, connected


for name in rooms:
    distances, connected = get_all_paths_base(name)
    print(connected)
