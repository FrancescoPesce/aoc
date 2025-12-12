""" Parse the input. """
with open("Day9.txt", "r") as f:
	data = f.read().splitlines()[:-1]
tiles = [line.split(",") for line in data]
tiles = [tuple([int(num) for num in line]) for line in tiles]



""" Helper functions. """
def find_best_area(rectangles):
	record = 0
	for rectangle in rectangles:
		tile1_idx, tile2_idx = rectangle
		tile1 = tiles[tile1_idx]
		tile2 = tiles[tile2_idx]
		area = (abs(tile1[0] - tile2[0]) + 1) * (abs(tile1[1] - tile2[1]) + 1)
		if area > record:
			record = area
	return record



""" Part 1. """
rectangles = []
for i in range(len(tiles)):
	tile1 = tiles[i]
	for j in range(i+1,len(tiles)):
		tile2 = tiles[j]
		rectangles.append((i, j))

print("Part 1: " + str(find_best_area(rectangles)))



""" Part 2. """
# For each of the previously created rectangles, follow the path from tile1 to tile2
# and from tile 2 to tile 1: if a line between two tiles ever crosses the rectangle, or
# a tile is inside a rectangle, it is not valid.
# This assumes that there are no cases where an edge is followed by a length 1 edge followed
# by an edge touch the first one.
# The approach does not work for rectangles that are completely outside the valid area except
# for borders. Fortunately there are none that are larger than the largest valid one.
valid_rectangles = []
for rectangle in rectangles:
	tile1_idx, tile2_idx = rectangle
	tile1 = tiles[tile1_idx]
	tile2 = tiles[tile2_idx]
	min_x = min(tile1[0], tile2[0])
	max_x = max(tile1[0], tile2[0])
	min_y = min(tile1[1], tile2[1])
	max_y = max(tile1[1], tile2[1])
	
	valid = True
	for tile_idx in range(len(tiles)):
		new_tile = tiles[tile_idx]
		prev_tile = tiles[tile_idx-1]
		if new_tile == prev_tile:
			print(tile_idx)
			break
		
		# Check for tile inside the rectangle.
		new_tile_in_x = new_tile[0] > min_x and new_tile[0] < max_x
		new_tile_in_y = new_tile[1] > min_y and new_tile[1] < max_y
		new_tile_in = new_tile_in_x and new_tile_in_y
		if new_tile_in:
			valid = False
			break
		
		# Check for line crossings.
		x_line = new_tile[0] == prev_tile[0]
		y_line = new_tile[1] == prev_tile[1]
		assert x_line != y_line
		x_line_min_y = min(new_tile[1], prev_tile[1])
		x_line_max_y = max(new_tile[1], prev_tile[1])
		line_x_crossing = x_line and new_tile_in_x and x_line_min_y <= min_y and x_line_max_y >= max_y
		y_line_min_x = min(new_tile[0], prev_tile[0])
		y_line_max_x = max(new_tile[0], prev_tile[0])
		line_y_crossing = y_line and new_tile_in_y and y_line_min_x <= min_x and y_line_max_x >= max_x
		if line_x_crossing or line_y_crossing:
			valid = False
			break
	
	if valid:
		valid_rectangles.append(rectangle)

print("Part 2: " + str(find_best_area(valid_rectangles)))
