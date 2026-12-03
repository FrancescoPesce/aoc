"""Parse the input."""

with open("Day3.txt", "r") as f:
    grid = f.read().splitlines()
grid = [[char == "#" for char in line] for line in grid]


""" Part 1. """
# Count squares.
squares = 0
# Check each possible top-left corner of a square.
for i in range(len(grid) - 1):
    for j in range(len(grid[i]) - 1):
        if not grid[i][j]:
            continue

        # Check each possible top-right corner.
        for k in range(j + 1, len(grid[i])):
            if not grid[i][k]:
                continue
            # Check if bottom corners exist.
            side_length = k - j
            if (
                i + side_length < len(grid)
                and grid[i + side_length][j]
                and grid[i + side_length][k]
            ):
                squares += 1


print("Part 1: " + str(squares))


""" Part 2. """
# Count squares.
squares = 0
# Check each possible top-left corner of a square.
for i1 in range(len(grid) - 1):
    for j1 in range(len(grid[i1]) - 1):
        if not grid[i1][j1]:
            continue

        # Check each possible top-right corner.
        # This time, corners can be not only to the right, but also to the bottom-right.
        for i2 in range(i1, len(grid)):
            for j2 in range(j1 + 1, len(grid[i1])):
                if not grid[i2][j2]:
                    continue

                i_side_component, j_side_component = i2 - i1, j2 - j1
                i3, j3 = i2 + j_side_component, j2 - i_side_component
                i4, j4 = i1 + j_side_component, j1 - i_side_component

                if i3 < 0 or i4 < 0 or i3 >= len(grid) or i4 >= len(grid):
                    continue
                if j3 < 0 or j4 < 0 or j3 >= len(grid[i1]) or j4 >= len(grid[i1]):
                    continue
                if grid[i3][j3] and grid[i4][j4]:
                    squares += 1

print("Part 2: " + str(squares))
