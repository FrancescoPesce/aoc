import math

"""Parse the input"""
with open("Day8.txt", "r") as f:
	data = f.readlines()
	data = [line[:-1] for line in data[:-1]]

# Create a map of antenna positions.
antennas = {}
for i, line in enumerate(data):
	for j, char in enumerate(line):
		if char == ".":
			continue
		if char in antennas:
			antennas[char].append((i,j))
		else:
			antennas[char] = [(i,j)]
			
i_size = len(data)
j_size = len(data[0])


"""Part 1"""
# Return all valid antinodes formed by A and B according to rules of part 1.
def find_antinodes(A, B):
	nodes = []
	
	base = B[0] - A[0]
	height = B[1] - A[1]
	
	# Antinode before A.
	nodes.append((A[0]-base, A[1]-height))
	
	# Antinode after B.
	nodes.append((B[0]+base, B[1]+height))
	
	# Antinode between A and B, closer to A.
	nodes.append((A[0]+base/3, A[1]+height/3))
	
	# Antinode between A and B, closer to B.
	nodes.append((A[0]+2*base/3, A[1]+2*height/3))
	
	result = []
	for node in nodes:
		if abs(int(node[0]) - node[0]) > 1e-6:
			continue
		if abs(int(node[1]) - node[1]) > 1e-6:
			continue
		node = (int(node[0]), int(node[1]))
		if node[0] >= 0 and node[0] < i_size and node[1] >= 0 and node[1] < j_size:
			result.append(node)
	return result

# Compute all antinodes.
antinodes = set()
for antenna in antennas:
	positions = antennas[antenna]
	for i in range(len(positions)):
		for j in range(i+1, len(positions)):
			pos1 = positions[i]
			pos2 = positions[j]
			for node in find_antinodes(pos1, pos2):
				antinodes.add(node)

result = len(antinodes)

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Return all valid antinodes formed by A and B according to rules of part 2.
def find_antinodes_2(A, B):
	base = B[0] - A[0]
	height = B[1] - A[1]
	
	gcd = math.gcd(abs(base), abs(height))
	reduced_base = base // gcd
	reduced_height = height // gcd
	
	result = []
	
	if A[0] < B[0]:
		node1 = A
		node2 = B
	else:
		node1 = B
		node2 = A
	
	node = node1
	while node[0] >= 0 and node[0] < i_size and node[1] >= 0 and node[1] < j_size:
		result.append(node)
		node = (node[0] - reduced_base, node[1] - reduced_height)
	
	node = node2
	while node[0] >= 0 and node[0] < i_size and node[1] >= 0 and node[1] < j_size:
		result.append(node)
		node = (node[0] + reduced_base, node[1] + reduced_height)

	return result

# Compute all antinodes.
antinodes = set()
for antenna in antennas:
	positions = antennas[antenna]
	for i in range(len(positions)):
		for j in range(i+1, len(positions)):
			pos1 = positions[i]
			pos2 = positions[j]
			for node in find_antinodes_2(pos1, pos2):
				antinodes.add(node)

result = len(antinodes)

# Print the result.
print("Part 2: " + str(result))
