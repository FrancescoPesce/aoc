from queue import Queue
import heapq
import math

"""Parse the input."""

with open("Day10.txt", "r") as f:
    data = f.read()

data = data.split("\n\n")
maps = [group.splitlines() for group in data]


""" Part 1. """
# Each map contains multiple vertical lines of crystals separating robots.
# Each section can then be solved separately.
# Indentify and split map sections.
map_sections = []
for m in maps:
    map_sections.append([])
    for j in range(len(m[0])):
        ok = True
        for i in range(len(m)):
            if m[i][j] != "#":
                ok = False
                break
        if j == 0:
            assert ok
            prev_j = j
        elif ok:
            section = []
            for line in m:
                section.append(line[prev_j : j + 1])
            map_sections[-1].append(section)
            prev_j = j
        else:
            assert j != len(m[0]) - 1

# Each map section should contain exactly one robot and one shelter.
# The robot should be at (1,1), the shelter at (-1,-1)
# First and last rows should be only cristals.
for m in map_sections:
    for section in m:
        found_robot = False
        found_shelter = False
        for i in range(len(section)):
            for j in range(len(section[0])):
                if section[i][j] == "@":
                    assert not found_robot
                    assert (i, j) == (1, 1)
                    found_robot = True
                elif section[i][j] == "S":
                    assert not found_shelter
                    assert (i, j) == (len(section) - 2, len(section[0]) - 2)
                    found_shelter = True
        for j in range(len(section[0])):
            assert section[0][j] == "#"
            assert section[len(section) - 1][j] == "#"


# Find shortest path between robot and shelter via BFS.
def bfs(grid, start=(1, 1), bfs_lookup=None):
    if bfs_lookup is not None and start in bfs_lookup:
        return bfs_lookup[start]

    q = Queue()
    q.put((start, 0))
    visited = {start}
    while not q.empty():
        pos, distance = q.get()
        if grid[pos[0]][pos[1]] == "S":
            if bfs_lookup is not None:
                bfs_lookup[start] = distance
            return distance

        for neigh in [
            (pos[0] - 1, pos[1]),
            (pos[0] + 1, pos[1]),
            (pos[0], pos[1] - 1),
            (pos[0], pos[1] + 1),
        ]:
            if grid[neigh[0]][neigh[1]] != "#" and neigh not in visited:
                q.put((neigh, distance + 1))
                visited.add(neigh)
    assert False


# Same via A*.
def astar(grid):
    start = (1, 1)
    end = (len(grid) - 2, len(grid[0]) - 2)

    f_function = {start: 0}
    g_function = {start: 0}
    open = [(0, start)]
    closed = set()
    heapq.heappush(open, (0, start))

    while len(open) > 0:
        f, pos = heapq.heappop(open)
        closed.add(pos)

        for neigh in [
            (pos[0] - 1, pos[1]),
            (pos[0] + 1, pos[1]),
            (pos[0], pos[1] - 1),
            (pos[0], pos[1] + 1),
        ]:
            if neigh in closed or grid[neigh[0]][neigh[1]] == "#":
                continue
            distance = g_function[pos]
            if neigh == end:
                return distance + 1
            g = distance + 1
            h = abs(end[0] - neigh[0]) + abs(end[1] - neigh[1])
            f = g + h
            if neigh not in f_function or f < f_function[neigh]:
                heapq.heappush(open, (f, neigh))
                f_function[neigh] = f
                g_function[neigh] = g
    assert False


# Apply BFS in each section and merge resuts.
total = 1
for m in map_sections:
    partial = 0
    for section in m:
        length = astar(section)
        partial += length
    total *= partial

print("Part 1: " + str(total))


""" Part 2. """


# Perform BFS with actions broadcasted on all sections.
def bfs_bcast(grid_group):
    num_grids = len(grid_group)
    start = (1, 1)

    q = Queue()
    q.put([start] * num_grids + [0])
    visited = {tuple([start] * num_grids)}
    while not q.empty():
        state = q.get()
        positions = state[:num_grids]
        distance = state[-1]

        done = True
        for i, grid in enumerate(grid_group):
            if grid[positions[i][0]][positions[i][1]] != "S":
                done = False
                break
        if done:
            return distance

        for offsets in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            next_state = []
            for i, pos in enumerate(positions):
                new_pos = (pos[0] + offsets[0], pos[1] + offsets[1])
                if grid_group[i][new_pos[0]][new_pos[1]] != "#":
                    next_state.append(new_pos)
                else:
                    next_state.append(pos)
            next_state_tuple = tuple(next_state)

            if next_state_tuple not in visited:
                q.put(next_state + [distance + 1])
                visited.add(next_state_tuple)
    assert False


# Same via A*
def astar_bcast(grid_group):
    num_grids = len(grid_group)
    start = (1, 1)
    # ends = [(len(sec) - 2, len(sec[0]) - 2) for sec in grid_group]
    bfs_lookups = [{} for _ in range(num_grids)]

    f_function = {}
    g_function = {}
    start_pos = [start] * num_grids
    start_state = [0] + start_pos
    open = [start_state]
    f_function[tuple([start] * num_grids)] = 0
    g_function[tuple([start] * num_grids)] = 0
    closed = set()
    heapq.heappush(open, start_state)

    while len(open) > 0:
        state = heapq.heappop(open)
        positions = state[1:]
        closed.add(tuple(positions))

        for offsets in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            next_state = []
            for i, pos in enumerate(positions):
                new_pos = (pos[0] + offsets[0], pos[1] + offsets[1])
                if grid_group[i][new_pos[0]][new_pos[1]] != "#":
                    next_state.append(new_pos)
                else:
                    next_state.append(pos)

            next_state_tuple = tuple(next_state)
            if next_state_tuple in closed:
                continue

            done = True
            for i, new_pos in enumerate(next_state):
                if grid_group[i][new_pos[0]][new_pos[1]] != "S":
                    done = False
                    break

            distance = g_function[tuple(positions)]
            if done:
                return distance + 1

            g = distance + 1
            h = 0
            for i, new_pos in enumerate(next_state):
                curr_h = bfs(
                    grid_group[i], new_pos, bfs_lookups[i]
                )  # Use minimum distance within the section (exact partial h)
                h = max(h, curr_h)  # Take the maximum of the distances within sections
            f = g + h
            if next_state_tuple not in f_function or f < f_function[next_state_tuple]:
                heapq.heappush(open, [f] + next_state)
                f_function[next_state_tuple] = f
                g_function[next_state_tuple] = g

    assert False


# Apply broadcast BFS in each group and merge resuts.
total = 1
for m in map_sections:
    total *= astar_bcast(m)

print("Part 2: " + str(total))
