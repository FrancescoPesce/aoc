"""Parse the input."""

with open("Day6.txt", "r") as f:
    data = f.read().splitlines()

# Create a edges dict connecting a node to each of its neighbors.
edges = {}
for line in data:
    left, right = line.split("-")
    rights = right.split(",")
    left = int(left)
    rights = [int(right) for right in rights]
    for right in rights:
        if left not in edges:
            edges[left] = set()
        edges[left].add(right)
        if right not in edges:
            edges[right] = set()
        edges[right].add(left)

for node in edges:
    edges[node] = list(edges[node])

# Check square properties.
N = int(len(edges) ** 0.5)
assert N**2 == len(edges)


""" Part 1. """
# Find corner and side pieces.
corner_nodes = []
side_nodes = []
middle_nodes = []
for node in edges:
    if len(edges[node]) == 2:
        corner_nodes.append(node)
    elif len(edges[node]) == 3:
        side_nodes.append(node)
    else:
        assert len(edges[node]) == 4
        middle_nodes.append(node)
assert len(corner_nodes) == 4
assert len(side_nodes) == (N - 2) * 4
assert len(middle_nodes) == (N - 2) ** 2

# Assemble the border.
border = []
available_pieces = corner_nodes + side_nodes
curr_piece = corner_nodes[0]
while len(available_pieces) != 0:
    border.append(curr_piece)
    available_pieces.remove(curr_piece)
    for next_piece in edges[curr_piece]:
        if next_piece in available_pieces:
            break
    else:
        assert len(available_pieces) == 0
    curr_piece = next_piece

# Put the border onto a grid.
grid = [[None for _ in range(N)] for _ in range(N)]
for i in range(N):
    grid[0][i] = border[i]
for i in range(N - 1):
    grid[i + 1][N - 1] = border[N + i]
for i in range(N - 1):
    grid[N - 1][N - i - 2] = border[2 * N - 1 + i]
for i in range(N - 2):
    grid[N - i - 2][0] = border[3 * N - 2 + i]

# Assemble the rest of the grid. The top and left neighbors uniquely identify a new piece.
available_pieces = middle_nodes
for i in range(1, N - 1):
    for j in range(1, N - 1):
        left = grid[i][j - 1]
        top = grid[i - 1][j]
        for neigh in edges[left]:
            if neigh in edges[top] and neigh in available_pieces:
                break
        else:
            assert False
        grid[i][j] = neigh
        available_pieces.remove(neigh)
assert None not in grid

# Print the middle piece.
assert N % 2 == 1
print("Part 1: " + str(grid[N // 2][N // 2]))


""" Part 2. """
# The three coordinates define x/y translation and rotation/flip of the grid.
target_coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

# Find current 1, 2, 3, 2026 coords.
curr_coords = {}
for i in range(N):
    for j in range(N):
        if grid[i][j] in [1, 2, 3, 2026]:
            curr_coords[grid[i][j]] = (i, j)


# First, apply rotations and flip.
# These are defined by the vectors connecting the points.
def compute_vector(coords, A, B):
    return (
        coords[B][0] - coords[A][0],
        coords[B][1] - coords[A][1],
    )


def compute_vectors(coords):
    vector_12 = compute_vector(coords, 1, 2)
    vector_13 = compute_vector(coords, 1, 3)
    vector_23 = compute_vector(coords, 2, 3)
    return [vector_12, vector_13, vector_23]


def rotate_vector(vector):  # Rotate clockwise by 90°
    return vector[1], -vector[0]


def rotate_vectors(vectors):
    new_vectors = []
    for v in vectors:
        new_vectors.append(rotate_vector(v))
    return new_vectors


def flip_vector(vector):  # Flip horizontally
    return vector[0], -vector[1]


def flip_vectors(vectors):
    new_vectors = []
    for v in vectors:
        new_vectors.append(flip_vector(v))
    return new_vectors


target_vectors = compute_vectors(target_coords)
curr_vectors = compute_vectors(curr_coords)
done = False
for flip in range(2):
    for rotation in range(4):
        if curr_vectors == target_vectors:
            done = True
            break
        curr_vectors = rotate_vectors(curr_vectors)

    if done:
        break
    curr_vectors = flip_vectors(curr_vectors)
else:
    assert False

# Apply the same transformations to the vector to target node 2026.
vector_1_2026 = compute_vector(curr_coords, 1, 2026)
for _ in range(flip):
    for _ in range(rotation):
        vector_1_2026 = rotate_vector(vector_1_2026)
    vector_1_2026 = flip_vector(vector_1_2026)

# Now apply the vector from the coordinate of node 1.
target_coords[2026] = (
    target_coords[1][0] + vector_1_2026[0],
    target_coords[1][1] + vector_1_2026[1],
)

print("Part 2: " + str(target_coords[2026][0]) + "," + str(target_coords[2026][1]))
