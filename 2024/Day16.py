from sortedcontainers import SortedList
"""Parse the input"""
with open("Day16.txt", "r") as f:
	data = f.readlines()
	data = [line[:-1] for line in data[:-1]]

i_size = len(data)
j_size = len(data[0])
for i, line in enumerate(data):
	for j, char in enumerate(line):
		if char == "S":
			start_pos = (i,j)
		elif char == "E":
			end_pos = (i,j)
start_dir = 0 # right


"""Part 1"""
# Find the shorted path with BFS.
scores = SortedList([0])
scores_dict = {0: [(start_pos[0], start_pos[1], start_dir)], 1000: [(start_pos[0], start_pos[1], (start_dir+2)%4)]}
visited = {(start_pos[0], start_pos[1], start_dir): 0, (start_pos[0], start_pos[1], (start_dir+2)%4): 1000}
found = False
while not found:
	score = scores.pop(0)
	states = scores_dict[score]
	
	# Iterate over each state with the current score.
	for state in states:
		i, j, d = state
		if (i,j) == end_pos:
			found = True
		if d == 0:
			neighs = [((i,j+1,0),score+1), ((i+1,j,1),score+1001), ((i-1,j,3),score+1001)]
		elif d == 1:
			neighs = [((i+1,j,1),score+1), ((i,j+1,0),score+1001), ((i,j-1,2),score+1001)]
		elif d == 2:
			neighs = [((i,j-1,2),score+1), ((i+1,j,1),score+1001), ((i-1,j,3),score+1001)]
		else:
			neighs = [((i-1,j,3),score+1), ((i,j+1,0),score+1001), ((i,j-1,2),score+1001)]
		
		# For each neighbour of the current state...	
		for neigh in neighs:
			new_state, new_score = neigh
			new_i, new_j, new_d = new_state
			# If not a wall and not visited:
			if data[new_i][new_j] == "#":
				continue
			if new_state in visited:
				continue
			# Add its score to the data structures.
			if new_score not in scores:
				scores.add(new_score)
				scores_dict[new_score] = [new_state]
			elif new_state not in scores_dict[new_score]:
				scores_dict[new_score].append(new_state)
			visited[new_state] = new_score
			
# Print the result.
print("Part 1: " + str(score))


"""Part 2"""
# Find all states in shortest paths.
done = False
shortest = set([(end_pos[0],end_pos[1],i,score) for i in range(4)])
global_shortest = shortest.copy()
while not done:
	done = True
	
	# Iterate over all states already in the shortest paths.
	new_shortest = set()
	for state in shortest:
		i, j, d, score = state
		if d == 0:
			neighs = [((i,j-1,0),score-1), ((i,j-1,1),score-1001), ((i,j-1,3),score-1001)]
		elif d == 1:
			neighs = [((i-1,j,1),score-1), ((i-1,j,0),score-1001), ((i-1,j,2),score-1001)]
		elif d == 2:
			neighs = [((i,j+1,2),score-1), ((i,j+1,1),score-1001), ((i,j+1,3),score-1001)]
		else:
			neighs = [((i+1,j,3),score-1), ((i+1,j,0),score-1001), ((i+1,j,2),score-1001)]
		
		# For each neighbour of the current state...	
		for neigh in neighs:
			# If not already marked and visited:
			if neigh in global_shortest:
				continue
			if neigh[0] not in visited:
				continue
			if visited[neigh[0]] != neigh[1]:
				continue
			# Mark it.
			i, j, d = neigh[0]
			new_shortest.add((i,j,d,neigh[1]))
			done = False
	global_shortest = global_shortest.union(new_shortest)
	shortest = new_shortest

# Remove duplicate rotations.
shortest = set()
for state in global_shortest:
	shortest.add(state[:2])

# Print the result.
print("Part 2: " + str(len(shortest)))
