from multiprocessing import Pool
import numpy as np

"""Parse the input"""
with open("Day6.txt", "r") as f:
	data = f.readlines()
	data = [[char for char in line[:-1]] for line in data[:-1]]
	
# Find the starting position and orientation.
for i, line in enumerate(data):
	for j, elem in enumerate(line):
		if elem == '.' or elem == '#':
			continue
		if elem == '>':
			orientation = 0
		elif elem == 'v':
			orientation = 1
		elif elem == '<':
			orientation = 2
		elif elem == '^':
			orientation = 3
		pos = i, j	

obstacles = np.array([[char == '#' for char in line] for line in data], dtype=bool)


"""Part 1"""
i_size = len(data[0])
j_size = len(data)

# Move the guard.
# If return_visited, return list of visited positions, 
# otherwise return true if a loop is found.
def move(obstacles, i, j, orientation, return_visited):
	visited = np.zeros(shape=(i_size,j_size,4), dtype=bool)
	visited[pos[0],pos[1],orientation] = True
	delta = ((0,1), (1,0), (0,-1), (-1,0))
	
	while True:
		# Find next position.
		di, dj = delta[orientation]
		next_i = i+di
		next_j = j+dj

		# Check if in bounds.
		if next_i < 0 or next_i >= i_size or next_j < 0 or next_j >= j_size:
			if not return_visited:
				return False
			break
		
		# Check if visited.
		if visited[next_i,next_j,orientation]:
			if not return_visited:
				return True
			break
		
		# Check if obstacle.
		while obstacles[next_i,next_j]:
			# Change orientation.
			orientation = (orientation + 1) % 4
			di, dj = delta[orientation]
			next_i = i+di
			next_j = j+dj
			
			# Check if visited again.
			if visited[next_i,next_j,orientation]:
				if not return_visited:
					return True
				else:
					return visited
		
		# Move.
		i, j = next_i, next_j
		
		# Mark as visited.
		visited[i][j][orientation] = True
	return visited

# Count visited positions.
visited = move(obstacles, pos[0], pos[1], orientation, True) 
visited_bool = [[(True in visited[i][j]) for j in range(j_size)] for i in range(i_size)]
result = 0
for i in range(i_size):
	for j in range(j_size):
		if visited_bool[i][j]:
			result += 1

# Print the result.
print("Part 1: " + str(result))


""""Part 2"""
# Count all possible obstacles that would create a loop if
# added in any column, and in rows in [start_i,end_i)
def f(i_range):
	start_i, end_i = i_range
	local_obstacles = obstacles.copy()
	
	result = 0
	for i in range(start_i, end_i):
		for j in range(j_size):
			if not visited_bool[i][j] or (i, j) == pos:
				continue
				
			local_obstacles[i][j] = True
			if move(local_obstacles, pos[0], pos[1], orientation, False):
				result += 1
			local_obstacles[i][j] = False
			
	return result

# Run the simulation on multiple cores.
P = 22

score = 0
line_scores = []
for i in range(i_size):
	line_scores.append(sum(visited_bool[i]) / result)


ranges = []
prev_max = 0
line = 0
for i in range(P):
	while sum(line_scores[:line]) < (i+1) / P and line < i_size:
		line += 1
	ranges.append([prev_max, line])
	prev_max = line
	
with Pool(P) as p:
	results = p.map(f, ranges)
result = sum(results)

# Print the result.
print("Part 2: " + str(result))
