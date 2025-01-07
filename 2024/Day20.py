from queue import Queue
from multiprocessing import Pool
"""Parse the input"""
with open("Day20.txt", "r") as f:
	data = f.readlines()
	data = [line[:-1] for line in data[:-1]]

i_size = len(data)
j_size = len(data[0])

for i in range(i_size):
	for j in range(j_size):
		if data[i][j] == "S":
			start_pos = i,j
		elif data[i][j] == "E":
			end_pos = i,j

obstacles = [[line[j] == "#" for j in range(len(line))] for line in data]


"""Part 1"""
# Perform BFS from start_pos and explore the whole map.
def bfs(start_pos):
	pos = start_pos
	queue = Queue()
	queue.put(pos)
	distances = {pos: 0}
	while not queue.empty():
		 pos = queue.get()
		 i, j = pos
		 distance = distances[pos]
		 
		 # Check all neighbors.
		 neighs = []
		 if i > 0:
		 	neighs.append((i-1,j))
		 if i < i_size-1:
		 	neighs.append((i+1,j))
		 if j > 0:
		 	neighs.append((i,j-1))
		 if j < j_size-1:
		 	neighs.append((i,j+1))
		 
		 for neigh in neighs:
		 	if not obstacles[neigh[0]][neigh[1]] and neigh not in distances:
		 		queue.put(neigh)
		 		distances[neigh] = distance + 1
	return distances

# Get distances from start and end.
distances_from_start = bfs(start_pos)
distances_from_end = bfs(end_pos)
baseline = distances_from_start[end_pos]

# Check all potential cheats.
def get_best_cheats(max_cheat_length, min_i, max_i):
	result = 0
	# Iterate over the whole map.
	for i_1 in range(min_i,max_i):
		for j_1 in range(1,j_size-1):
			pos_1 = (i_1,j_1)
			
			# Ignore unreachable positions.
			if pos_1 not in distances_from_start:
				continue
			
			# Ignore positions too far from start.
			distance_1 = distances_from_start[pos_1]
			if distance_1 > baseline - 100:
				continue
			
			# Iterate over all reachable points using cheats.
			for i_2 in range(i_1-max_cheat_length,i_1+max_cheat_length+1):
				distance_12_i = abs(i_1-i_2)
				max_distance_12_j = max_cheat_length - distance_12_i
				
				min_j_2 = j_1-max_distance_12_j
				max_j_2 = j_1+max_distance_12_j+1
				for j_2 in range(min_j_2,max_j_2):
					# Ignore unreachable positions.
					pos_2 = (i_2,j_2)
					if pos_2 not in distances_from_end:
						continue
					
					# Increase the result if the path is short enough.
					distance_12 = distance_12_i + abs(j_1-j_2)
					pos_2 = (i_2,j_2)
					distance_2 = distances_from_end[pos_2]
					if distance_2 + distance_1 + distance_12 <= baseline - 100:
						result += 1
	return result

# Print the result.
print("Part 1: " + str(get_best_cheats(2,1,i_size-1)))


"""Part 2"""
# Compute the result in parallel.
def get_best_cheats_parallel(i_range):
	return get_best_cheats(20, i_range[0], i_range[1])
	
P = 16
step = (i_size - 2) // P
min_is = [1]
for i in range(1,P):
	value = min_is[-1] + step
	if i > (i_size - 2) % P:
		value += 1
	min_is.append(value)

i_ranges = []
for i in range(P-1):
	i_ranges.append((min_is[i],min_is[i+1]))
i_ranges.append((min_is[-1],i_size-1))
	
with Pool(P) as p:
	results = p.map(get_best_cheats_parallel, i_ranges)
result = sum(results)

# Print the result.
print("Part 2: " + str(result))
