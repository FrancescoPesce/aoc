from queue import Queue
import math
"""Parse the input"""
with open("Day18.txt", "r") as f:
	data = f.readlines()
	data = [tuple([int(value) for value in line[:-1].split(",")]) for line in data[:-1]]
size = 71
start_pos = (0, 0)
end_pos = (size-1, size-1)


"""Part 1"""
# Keep only the first 1024 elements.
original_data = data.copy()
data = data[:1024]

# Create a map of the area.
obstacles = [[False for j in range(size)] for i in range(size)]
for coords in data:
	j, i = coords
	obstacles[i][j] = True

# Perform BFS.
def bfs():
	pos = start_pos
	queue = Queue()
	queue.put(pos)
	distances = {pos: 0}
	while not queue.empty():
		 pos = queue.get()
		 i, j = pos
		 distance = distances[pos]
		 
		 if pos == end_pos:
		 	break
		 
		 # Check all neighbors.
		 neighs = []
		 if i > 0:
		 	neighs.append((i-1,j))
		 if i < size-1:
		 	neighs.append((i+1,j))
		 if j > 0:
		 	neighs.append((i,j-1))
		 if j < size-1:
		 	neighs.append((i,j+1))
		 
		 for neigh in neighs:
		 	if not obstacles[neigh[0]][neigh[1]] and neigh not in distances:
		 		queue.put(neigh)
		 		distances[neigh] = distance + 1
	if pos == end_pos:
		return distances[end_pos]
	else:
		return math.inf

# Print the result.
print("Part 1: " + str(bfs()))


"""Part 2"""
# Put all obstacles in.
for coords in original_data:
	j, i = coords
	obstacles[i][j] = True

# Remove an obstacle at a time and check if BFS becomes possible.
for i in reversed(range(1024,len(original_data))):
	obs = original_data[i]
	obstacles[obs[1]][obs[0]] = False
	if bfs() != math.inf:
		break

# Print the result.
print("Part 2: " + str(original_data[i][0]) + "," + str(original_data[i][1]))
