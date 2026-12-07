import numpy as np
import scipy.linalg

"""Parse the input."""

with open("Day7.txt", "r") as f:
    data = f.read().splitlines()

dependencies = {}
for line in data:
    words = line.split(" ")
    name = words[0]
    if name not in dependencies:
        dependencies[name] = []
    assert words[1] == "is"
    if words[2] == "at":
        pos = words[3].split(",")
        dependencies[name].append(("at", int(pos[0]), int(pos[1])))
    elif words[2] == "between":
        dependencies[name].append(("between", words[3], words[5]))
    else:
        pos = words[2].split(",")
        assert words[3] == "from"
        dependencies[name].append(("from", words[4], int(pos[0]), int(pos[1])))


""" Part 1. """
positions = {}


# Create a recursive function to find the position of a given label.
def find_position(location):
    if location in positions:
        return positions[location]

    deps = dependencies[location]
    assert len(deps) == 1
    dep = deps[0]
    if dep[0] == "at":
        pos = (dep[1], dep[2])
    elif dep[0] == "from":
        base = find_position(dep[1])
        pos = (base[0] + dep[2], base[1] + dep[3])
    else:
        assert dep[0] == "between"
        base_1 = find_position(dep[1])
        base_2 = find_position(dep[2])
        assert (base_1[0] + base_2[0]) % 2 == 0 and (base_1[1] + base_2[1]) % 2 == 0
        pos = ((base_1[0] + base_2[0]) // 2, (base_1[1] + base_2[1]) // 2)

    positions[location] = pos
    return pos


shovel = find_position("SHOVEL")
print("Part 1: " + str(shovel[0]) + "," + str(shovel[1]))


""" Part 2. """
# Problem is underdetermined!
nodes = set()
num_edges = 0
for name in dependencies:
    nodes.add(name)
    deps = dependencies[name]
    for dep in deps:
        num_edges += 1
        if dep[0] == "from":
            nodes.add(dep[1])
        elif dep[0] == "between":
            nodes.add(dep[1])
            nodes.add(dep[2])
num_nodes = len(nodes)
assert num_edges <= num_nodes
x_names = list(nodes)

# Rephrase as a linear system.
# Assemble the matrix and rhs.
A = np.zeros((num_edges, num_nodes), np.int64)
b = np.zeros((num_edges,), np.complex64)
i = 0
for name in dependencies:
    j1 = x_names.index(name)
    deps = dependencies[name]
    for dep in deps:
        if dep[0] == "at":
            A[i, j1] = 1
            b[i] = np.complex64(dep[1], dep[2])
        elif dep[0] == "from":
            j2 = x_names.index(dep[1])
            A[i, j1] = 1
            A[i, j2] = -1
            b[i] = np.complex64(dep[2], dep[3])
        else:
            assert dep[0] == "between"
            j2 = x_names.index(dep[1])
            j3 = x_names.index(dep[2])
            A[i, j1] = 2
            A[i, j2] = -1
            A[i, j3] = -1
        i += 1
assert i == num_edges

# Find the index of the target label.
target = x_names.index("X")
e = np.zeros((num_nodes,), np.int64)
e[target] = 1

# Solve the equation using the least squares solver.
y, _, _, _ = scipy.linalg.lstsq(A.T, e)
assert np.linalg.norm(A.T @ y - e) < 1e-10

target_pos = y @ b
print("Part 2: " + str(round(target_pos.real)) + "," + str(round(target_pos.imag)))
