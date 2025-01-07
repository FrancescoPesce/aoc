from copy import deepcopy
"""Parse the input"""
with open("Day15.txt", "r") as f:
	data = f.read()[:-1]

area, directions = data.split("\n\n")
area = [[char for char in line] for line in area.split("\n")]
directions = "".join([line for line in directions[:-1].split("\n")])
original_area = deepcopy(area)

i_size = len(area)
j_size = len(area[1])
for i in range(i_size):
	for j in range(j_size):
		if area[i][j] == "@":
			start_pos = (i,j)


"""Part 1"""
# Move boxes.
pos = start_pos
for d in directions:
	i, j = pos
	
	if d == "^":
		next_i = i-1
		while area[next_i][j] == "O":
			next_i -= 1
		if area[next_i][j] != "#":
			area[next_i][j] = "O"
			area[i][j] = "."
			area[i-1][j] = "@"
			pos = i-1, j
	elif d == ">":
		next_j = j+1
		while area[i][next_j] == "O":
			next_j += 1
		if area[i][next_j] != "#":
			area[i][next_j] = "O"
			area[i][j] = "."
			area[i][j+1] = "@"
			pos = i, j+1
	elif d == "v":
		next_i = i+1
		while area[next_i][j] == "O":
			next_i += 1
		if area[next_i][j] != "#":
			area[next_i][j] = "O"
			area[i][j] = "."
			area[i+1][j] = "@"
			pos = i+1, j
	else:
		next_j = j-1
		while area[i][next_j] == "O":
			next_j -= 1
		if area[i][next_j] != "#":
			area[i][next_j] = "O"
			area[i][j] = "."
			area[i][j-1] = "@"
			pos = i, j-1

# Compute the GPS score.
def compute_gps(char):
	result = 0
	for i in range(i_size):
		for j in range(j_size):
			if area[i][j] == char:
				result += 100*i + j
	return result

# Print the result.
print("Part 1: " + str(compute_gps("O")))


"""Part 2"""
# Update the map.
area = original_area
for i, line in enumerate(area):
	new_line = ""
	for char in line:
		if char == ".":
			new_line += ".."
		elif char == "#":
			new_line += "##"
		elif char == "@":
			new_line += "@."
		else:
			new_line += "[]"
	new_line = [char for char in new_line]
	area[i] = new_line
j_size *= 2

# Get a tuple (movable, list of left positions of movable boxes) going up from pos.
def get_movable_up(pos):
	i, j = pos
	if area[i-1][j] == "#":
		return False, []
	if area[i-1][j] == ".":
		return True, []
	if area[i-1][j] == "[":
		base_j = j
	else:
		base_j = j-1
	res1 = get_movable_up((i-1,base_j))
	res2 = get_movable_up((i-1,base_j+1))
	if not res1[0] or not res2[0]:
		return False, []
	else:
		return True, res1[1] + res2[1] + [(i-1,base_j)]

# Get a tuple (movable, list of left positions of movable boxes) going down from pos.
def get_movable_down(pos):
	i, j = pos
	if area[i+1][j] == "#":
		return False, []
	if area[i+1][j] == ".":
		return True, []
	if area[i+1][j] == "[":
		base_j = j
	else:
		base_j = j-1
	res1 = get_movable_down((i+1,base_j))
	res2 = get_movable_down((i+1,base_j+1))
	if not res1[0] or not res2[0]:
		return False, []
	else:
		return True, res1[1] + res2[1] + [(i+1,base_j)]

# Move boxes.
pos = start_pos[0], start_pos[1]*2
for d in directions:
	i, j = pos
	
	if d == "<":
		next_j = j-1
		while area[i][next_j] == "[" or area[i][next_j] == "]":
			next_j -= 1
		if area[i][next_j] != "#":
			area[i][next_j:j] = area[i][next_j+1:j+1]
			area[i][j] = "."
			area[i][j-1] = "@"
			pos = i, j-1
	elif d == ">":
		next_j = j+1
		while area[i][next_j] == "[" or area[i][next_j] == "]":
			next_j += 1
		if area[i][next_j] != "#":
			area[i][j+1:next_j+1] = area[i][j:next_j]
			area[i][j] = "."
			area[i][j+1] = "@"
			pos = i, j+1
	elif d == "v":
		res = get_movable_down(pos)
		if res[0]:
			res[1].sort(reverse=True)
			for box_pos in res[1]:
				area[box_pos[0]][box_pos[1]] = "."
				area[box_pos[0]][box_pos[1]+1] = "."
				area[box_pos[0]+1][box_pos[1]] = "["
				area[box_pos[0]+1][box_pos[1]+1] = "]"
			area[i][j] = "."
			area[i+1][j] = "@"
			pos = i+1, j
	else:
		res = get_movable_up(pos)
		if res[0]:
			res[1].sort()
			for box_pos in res[1]:
				area[box_pos[0]][box_pos[1]] = "."
				area[box_pos[0]][box_pos[1]+1] = "."
				area[box_pos[0]-1][box_pos[1]] = "["
				area[box_pos[0]-1][box_pos[1]+1] = "]"
			area[i][j] = "."
			area[i-1][j] = "@"
			pos = i-1, j

# Print the result.
print("Part 2: " + str(compute_gps("[")))
