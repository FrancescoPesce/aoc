from multiprocessing import Pool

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
# Create a sparse map of grid trees.
trees = []
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j]:
            trees.append((i, j))
tree_set = set(trees)


# Check a possible top-left corner of a square.
def check_square(idx1):
    t1 = trees[idx1]
    i1, j1 = t1

    # Check each possible top-right corner.
    # This time, corners can be not only to the right, but also to the bottom-right.
    squares = 0
    for idx2 in range(idx1 + 1, len(trees)):
        t2 = trees[idx2]
        i2, j2 = t2

        if j2 <= j1:
            continue

        i_side_component, j_side_component = i2 - i1, j2 - j1
        i3, j3 = i2 + j_side_component, j2 - i_side_component
        i4, j4 = i1 + j_side_component, j1 - i_side_component

        if (i3, j3) in tree_set and (i4, j4) in tree_set:
            squares += 1
    return squares


with Pool(22) as p:
    results = p.map(check_square, range(len(trees)))
squares = sum(results)

print("Part 2: " + str(squares))
