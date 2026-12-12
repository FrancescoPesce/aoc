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
# The text states that entrances/exits of mundane maps are only at the midpoint of edges.
# I verified with a separate script that recursive map rooms of level 1 only ever connect at the midpoint of edges.
# Therefore, the same must apply to every recursion level.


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
distances = [{}]
for name, dists in mundane_distances.items():
    distances[0][name] = {}
    for dir, dist in dists.items():
        distances[0][name][dir] = dist + 1


# A* on a recursive map.
# Nodes are points on the edges that connect rooms.
# Points are staggered along x or along y, so a room = 2 units.
def astar_recursive(recursion_level, grid_name, start, end):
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
            tile_cost = distances[recursion_level - 1][tile_type][direction]
            g = g_function[pos] + tile_cost
            h = (abs(end[0] - position[0]) + abs(end[1] - position[1])) * N // 2
            f = g + h
            if position not in f_function or f < f_function[position]:
                heapq.heappush(open, (f, position))
                f_function[position] = f
                g_function[position] = g

    return math.inf


# Precompute distances for lower recursion levels.
max_recursion = 9
entrances = {
    "left": (N, 0),
    "right": (N, 2 * N),
    "top": (0, N),
    "bottom": (2 * N, N),
}
for recursion_level in range(1, max_recursion):
    level_distances = {}
    for room in rooms:
        room_distances = {}
        for start in ["left", "right", "top", "bottom"]:
            ends = ["left", "right", "top", "bottom"]
            ends.remove(start)
            for end in ends:
                distance = astar_recursive(
                    recursion_level, room, entrances[start], entrances[end]
                )
                room_distances[(start, end)] = distance
        level_distances[room] = room_distances
    distances.append(level_distances)

# Compute distances for the top recursion level.
starts = [(2 * i + 1, 0) for i in range(N)]
ends = [(2 * i + 1, 2 * N) for i in range(N)]
min_distance = math.inf
for start in starts:
    for end in ends:
        distance = astar_recursive(max_recursion, "T", start, end) - 1
        min_distance = min(min_distance, distance)
print("Part 1: " + str(min_distance))
