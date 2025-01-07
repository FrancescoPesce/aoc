import queue
"""Parse the input"""
with open("Day12.txt", "r") as f:
	data = f.readlines()
	data = data[:-1]
	data = [line[:-1] for line in data]
	data = [[char for char in line] for line in data]
i_size = len(data)
j_size = len(data[0])

# Find connected gardens using BFS.
gardens = [[-1 for char in line] for line in data]
new_id = 0
for i in range(i_size):
	for j in range(j_size):
            if gardens[i][j] == -1:
                # ID has not been assigned yet.
                # Perform BFS on the subgraph containing this node.
                garden_queue = queue.Queue()
                garden_queue.put((i,j))

                while not garden_queue.empty():
                    # Get a garden and set its color, if not visited yet.
                    garden = garden_queue.get()
                    i_g, j_g = garden
                    if gardens[i_g][j_g] == -1:
                        gardens[i_g][j_g] = new_id
                        plant = data[i_g][j_g]

                        # Enqueue all of its neighbors.
                        if i_g > 0 and data[i_g-1][j_g] == plant:
                        	garden_queue.put((i_g-1,j_g))
                        if i_g < i_size-1 and data[i_g+1][j_g] == plant:
                        	garden_queue.put((i_g+1,j_g))
                        if j_g > 0 and data[i_g][j_g-1] == plant:
                        	garden_queue.put((i_g,j_g-1))
                        if j_g < j_size-1 and data[i_g][j_g+1] == plant:
                        	garden_queue.put((i_g,j_g+1))

                # Update the next color.
                new_id += 1


"""Part 1"""
# Iterate over the map storing garden ids, computing areas and perimeters.
gardens_dict = {}
for i in range(i_size):
	for j in range(j_size):
		plant = data[i][j]
		garden_id = gardens[i][j]
		if garden_id not in gardens_dict:
			gardens_dict[garden_id] = (1,4)
		else:
			previous_info = gardens_dict[garden_id]
			area = previous_info[0]+1
			perimeter = previous_info[1]+4
			if i > 0 and data[i-1][j] == plant:
				perimeter -= 2
			if j > 0 and data[i][j-1] == plant:
				perimeter -= 2
			gardens_dict[garden_id] = (area, perimeter)

# Compute the total price.
def compute_price():
	result = 0
	for garden_id in gardens_dict:
		garden_info = gardens_dict[garden_id]
		result += garden_info[0] * garden_info[1]
	return result

# Print the result.
print("Part 1: " + str(compute_price()))


"""Part 2"""
# Iterate over the map, computing sides from perimeters.
for i in range(i_size):
	for j in range(j_size):
		# Get previous info.
		plant = data[i][j]
		garden_id = gardens[i][j]
		previous_info = gardens_dict[garden_id]
		area = previous_info[0]
		sides = previous_info[1]
		
		# Update the number of sides.
		top_neigh = i != 0 and data[i-1][j] == plant
		left_neigh = j != 0 and data[i][j-1] == plant
		bottom_neigh = i < i_size-1 and data[i+1][j] == plant
		right_neigh = j < j_size-1 and data[i][j+1] == plant
		if left_neigh and not bottom_neigh and (i == i_size-1 or data[i+1][j-1] != plant):
			sides -= 1
		if left_neigh and not top_neigh and (i == 0 or data[i-1][j-1] != plant):
			sides -= 1
		if top_neigh and not left_neigh and (j == 0 or data[i-1][j-1] != plant):
			sides -= 1
		if top_neigh and not right_neigh and (j == j_size-1 or data[i-1][j+1] != plant):
			sides -= 1
		gardens_dict[garden_id] = (area, sides)

# Print the result.
print("Part 2: " + str(compute_price()))
