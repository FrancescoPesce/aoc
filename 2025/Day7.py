""" Parse the input. """
with open("Day7.txt", "r") as f:
	data = f.read().splitlines()[:-1]
diagram = data
pos = data[0].find("S")



""" Part 1. """
positions = set([pos])
counter = 0
for line in diagram:
	new_positions = set()
	for i, char in enumerate(line):
		if char == "^" and i in positions:
			if i > 0:
				new_positions.add(i-1)
			if i < len(line)-1:
				new_positions.add(i+1)
			counter += 1
		elif i in positions:
			new_positions.add(i)
	positions = new_positions

print("Part 1: " + str(counter))



""" Part 2. """
rows = len(diagram)
cols = len(diagram[0])

cache = {}
def compute_num_paths(pos):
	if pos in cache:
		return cache[pos]
	
	i, j = pos
	if i >= rows:
		return 1
		
	if diagram[i][j] == ".":
		return compute_num_paths((i+1, j))
	
	result = compute_num_paths((i+1, j-1)) + compute_num_paths((i+1, j+1))
	cache[pos] = result
	return result

print("Part 2: " + str(compute_num_paths((0, pos))))
