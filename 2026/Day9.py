from copy import deepcopy

"""Parse the input."""

with open("Day9.txt", "r") as f:
    data = f.read().splitlines()
motherboard = [[char for char in line] for line in data]
N = len(motherboard)
M = len(motherboard[0])

# Change tile representation.
for i in range(N):
    for j in range(M):
        tile = motherboard[i][j]
        if tile == "." or tile == "#":
            new_tile = tile
        elif tile == "|":
            new_tile = "│"
        elif tile == "-":
            new_tile = "─"
        elif tile == "F":
            new_tile = "┌"
        elif tile == "7":
            new_tile = "┐"
        elif tile == "L":
            new_tile = "└"
        else:
            assert tile == "J"
            new_tile = "┘"
        motherboard[i][j] = new_tile


"""Helper functions."""


# Print a slice of the motherboard for debugging.
def print_slice(motherboard, i_min=0, j_min=0, i_size=N, j_size=M):
    for i in range(i_min, i_min + i_size):
        string = ""
        for j in range(j_min, j_min + j_size):
            if motherboard[i][j] == ".":
                string += " "
            else:
                string += motherboard[i][j]
        print(string)
    print()


# Infer tiles from neighbors.
def autopilot(motherboard, unknowns):
    new_unknowns = []
    any_change = True

    while any_change:
        any_change = False

        for unknown in unknowns:
            i, j = unknown

            connect_top = (i > 0) and motherboard[i - 1][j] in ["│", "┌", "┐"]
            connect_bottom = (i < N - 1) and motherboard[i + 1][j] in [
                "│",
                "└",
                "┘",
            ]
            connect_left = (j > 0) and motherboard[i][j - 1] in ["─", "┌", "└"]
            connect_right = (j < M - 1) and motherboard[i][j + 1] in ["─", "┐", "┘"]
            num_connections = (
                connect_top + connect_bottom + connect_left + connect_right
            )
            assert num_connections <= 2

            if num_connections == 2:
                if connect_top and connect_bottom:
                    tile = "│"
                elif connect_top and connect_left:
                    tile = "┘"
                elif connect_top and connect_right:
                    tile = "└"
                elif connect_bottom and connect_left:
                    tile = "┐"
                elif connect_bottom and connect_right:
                    tile = "┌"
                else:
                    assert connect_left and connect_right
                    tile = "─"
                motherboard[i][j] = tile
                any_change = True
                continue

            known_top = (i == 0) or (motherboard[i - 1][j] != ".")
            known_bottom = (i == N - 1) or (motherboard[i + 1][j] != ".")
            known_left = (j == 0) or (motherboard[i][j - 1] != ".")
            known_right = (j == M - 1) or (motherboard[i][j + 1] != ".")
            num_known = known_top + known_bottom + known_left + known_right
            assert num_known < 4

            if num_known == 3:
                assert num_connections == 1
                if connect_top:
                    if known_bottom and known_left:
                        tile = "└"
                    elif known_bottom and known_right:
                        tile = "┘"
                    else:
                        assert known_left and known_right
                        tile = "│"
                elif connect_bottom:
                    if known_top and known_left:
                        tile = "┌"
                    elif known_top and known_right:
                        tile = "┐"
                    else:
                        assert known_left and known_right
                        tile = "│"
                elif connect_left:
                    if known_top and known_bottom:
                        tile = "─"
                    elif known_top and known_right:
                        tile = "┐"
                    else:
                        assert known_bottom and known_right
                        tile = "┘"
                else:
                    assert connect_right
                    if known_top and known_bottom:
                        tile = "─"
                    elif known_top and known_left:
                        tile = "┌"
                    else:
                        assert known_bottom and known_left
                        tile = "└"
                motherboard[i][j] = tile
                any_change = True
                continue

            if num_connections == 0 and num_known == 2:
                if known_top and known_bottom:
                    tile = "─"
                elif known_top and known_left:
                    tile = "┌"
                elif known_top and known_right:
                    tile = "┐"
                elif known_bottom and known_left:
                    tile = "└"
                elif known_bottom and known_right:
                    tile = "┘"
                else:
                    assert known_left and known_right
                    tile = "│"
                motherboard[i][j] = tile
                any_change = True
                continue

            new_unknowns.append((i, j))

        unknowns = new_unknowns
        new_unknowns = []

    return unknowns


# Count print time.
def count_print_time(motherboard):
    time = 0
    for i in range(N):
        for j in range(M):
            tile = motherboard[i][j]
            if tile == "." or tile == "#":
                base = 0
            elif tile == "│":
                base = 2
            elif tile == "─":
                base = 3
            elif tile == "┌":
                base = 5
            elif tile == "┐":
                base = 7
            elif tile == "└":
                base = 11
            else:
                assert tile == "┘"
                base = 13
            time += base * (1 + i + j * 1000)
    return time


# Compute the length of the loop passing for tile (i,j), 0 if no loop.
def check_loop_length(motherboard, i, j, incoming_direction):
    initial_i = i
    initial_j = j
    loop_length = 0
    first = True

    while first or i != initial_i or j != initial_j:
        first = False
        if i < 0 or i >= N or j < 0 or j >= M:
            return 0

        tile = motherboard[i][j]

        if tile == "." or tile == "#":
            return 0
        elif tile == "│":
            if incoming_direction == "top":
                i += 1
            else:
                assert incoming_direction == "bottom"
                i -= 1
        elif tile == "─":
            if incoming_direction == "left":
                j += 1
            else:
                assert incoming_direction == "right"
                j -= 1
        elif tile == "┌":
            if incoming_direction == "bottom":
                j += 1
                incoming_direction = "left"
            else:
                assert incoming_direction == "right"
                i += 1
                incoming_direction = "top"
        elif tile == "┐":
            if incoming_direction == "bottom":
                j -= 1
                incoming_direction = "right"
            else:
                assert incoming_direction == "left"
                i += 1
                incoming_direction = "top"
        elif tile == "└":
            if incoming_direction == "top":
                j += 1
                incoming_direction = "left"
            else:
                assert incoming_direction == "right"
                i -= 1
                incoming_direction = "bottom"
        else:
            assert tile == "┘"
            if incoming_direction == "top":
                j -= 1
                incoming_direction = "right"
            else:
                assert incoming_direction == "left"
                i -= 1
                incoming_direction = "bottom"
        loop_length += 1

    return loop_length


""" Part 1. """
# Infer tiles when possible.
# Infer corners.
if motherboard[0][0] == ".":
    motherboard[0][0] = "┌"
if motherboard[0][M - 1] == ".":
    motherboard[0][M - 1] = "┐"
if motherboard[N - 1][0] == ".":
    motherboard[N - 1][0] = "└"
if motherboard[N - 1][M - 1] == ".":
    motherboard[N - 1][M - 1] = "┘"

# Get a list unknown tiles.
unknowns = []
for i in range(N):
    for j in range(M):
        if motherboard[i][j] == ".":
            unknowns.append((i, j))

# Infer from neighbors.
unknowns = autopilot(motherboard, unknowns)

# Count print time.
print("Part 1: " + str(count_print_time(motherboard)))


""" Part 2. """
# Find loop lenght of the final loop.
target_loop_length = 0
for i in range(N):
    for j in range(M):
        if motherboard[i][j] != "#":
            target_loop_length += 1

# Try fixing each unknown tile.
any_change = True
while any_change:
    any_change = False
    for unknown in unknowns:
        i, j = unknown

        connect_top = (i > 0) and motherboard[i - 1][j] in ["│", "┌", "┐"]
        connect_bottom = (i < N - 1) and motherboard[i + 1][j] in [
            "│",
            "└",
            "┘",
        ]
        connect_left = (j > 0) and motherboard[i][j - 1] in ["─", "┌", "└"]
        connect_right = (j < M - 1) and motherboard[i][j + 1] in ["─", "┐", "┘"]
        num_connections = connect_top + connect_bottom + connect_left + connect_right
        assert num_connections < 2

        known_top = (i == 0) or (motherboard[i - 1][j] != ".")
        known_bottom = (i == N - 1) or (motherboard[i + 1][j] != ".")
        known_left = (j == 0) or (motherboard[i][j - 1] != ".")
        known_right = (j == M - 1) or (motherboard[i][j + 1] != ".")
        num_known = known_top + known_bottom + known_left + known_right
        assert num_known < 3

        if num_known == 2 and num_connections == 1:
            if connect_top:
                if known_bottom:
                    candidates = ["└", "┘"]
                elif known_left:
                    candidates = ["│", "└"]
                else:
                    assert known_right
                    candidates = ["│", "┘"]
            elif connect_bottom:
                if known_top:
                    candidates = ["┌", "┐"]
                elif known_left:
                    candidates = ["│", "┌"]
                else:
                    assert known_right
                    candidates = ["│", "┐"]
            elif connect_left:
                if known_top:
                    candidates = ["─", "┐"]
                elif known_bottom:
                    candidates = ["─", "┘"]
                else:
                    assert known_right
                    candidates = ["┘", "┐"]
            else:
                assert connect_right
                if known_top:
                    candidates = ["─", "┌"]
                elif known_bottom:
                    candidates = ["─", "└"]
                else:
                    assert known_left
                    candidates = ["┌", "└"]

            working_candidates = []
            for candidate in candidates:
                motherboard_copy = deepcopy(motherboard)
                motherboard_copy[i][j] = candidate
                unknowns_copy = deepcopy(unknowns)
                unknowns_copy.remove((i, j))
                try:
                    unknowns_copy = autopilot(motherboard_copy, unknowns_copy)
                except:
                    continue

                if candidate == "│":
                    neighs = [(i - 1, j), (i + 1, j)]
                    incoming_directions = ["bottom", "top"]
                elif candidate == "─":
                    neighs = [(i, j - 1), (i, j + 1)]
                    incoming_directions = ["right", "left"]
                elif candidate == "└":
                    neighs = [(i, j + 1), (i - 1, j)]
                    incoming_directions = ["left", "bottom"]
                elif candidate == "┘":
                    neighs = [(i, j - 1), (i - 1, j)]
                    incoming_directions = ["right", "bottom"]
                elif candidate == "┌":
                    neighs = [(i, j + 1), (i + 1, j)]
                    incoming_directions = ["left", "top"]
                else:
                    assert candidate == "┐"
                    neighs = [(i, j - 1), (i + 1, j)]
                    incoming_directions = ["right", "top"]

                ok = True
                for neigh, dir in zip(neighs, incoming_directions):
                    loop_length = check_loop_length(
                        motherboard_copy, neigh[0], neigh[1], dir
                    )
                    if loop_length != 0 and loop_length != target_loop_length:
                        ok = False
                        break

                if ok:
                    working_candidates.append((motherboard_copy, unknowns_copy))

            if len(working_candidates) == 1:
                motherboard_copy, unknowns_copy = working_candidates[0]
                motherboard = motherboard_copy
                unknowns = unknowns_copy
                any_change = True
                break

# Count print time.
print("Part 2: " + str(count_print_time(motherboard)))
