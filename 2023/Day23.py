from collections import deque

#get the input
with open("Day23.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a map of the area
area = [list(line[:-1]) for line in data]
start_pos = (0, 1)
m = len(area)
n = len(area[0])
end_pos = (m-1,n-2)

"""Part 1"""
#main loop
max_id = 0
queue = deque()
queue.append(start_pos)
visited = {start_pos: (max_id, 0)}
while len(queue) != 0:
	curr_pos = queue.popleft()
	curr_id = visited[curr_pos][0]
	curr_dist = visited[curr_pos][1]
	curr_tile = area[curr_pos[0]][curr_pos[1]]
	
	neighs = []
	if curr_pos[0] > 0 and curr_tile in [".", "^"]:
		neigh_pos = (curr_pos[0]-1,curr_pos[1])
		neigh_tile = area[neigh_pos[0]][neigh_pos[1]]
		if neigh_tile in [".", "^"]:
			neighs.append(neigh_pos)
	if curr_pos[0] < m-1 and curr_tile in [".", "v"]:
		neigh_pos = (curr_pos[0]+1,curr_pos[1])
		neigh_tile = area[neigh_pos[0]][neigh_pos[1]]
		if neigh_tile in [".", "v"]:
			neighs.append(neigh_pos)
	if curr_pos[1] > 0 and curr_tile in [".", "<"]:
		neigh_pos = (curr_pos[0],curr_pos[1]-1)
		neigh_tile = area[neigh_pos[0]][neigh_pos[1]]
		if neigh_tile in [".", "<"]:
			neighs.append(neigh_pos)
	if curr_pos[1] < n-1 and curr_tile in [".", ">"]:
		neigh_pos = (curr_pos[0],curr_pos[1]+1)
		neigh_tile = area[neigh_pos[0]][neigh_pos[1]]
		if neigh_tile in [".", ">"]:
			neighs.append(neigh_pos)
		
	valid_neighs = []
	for neigh in neighs:
		if neigh not in visited or visited[neigh][0] != curr_id:
			valid_neighs.append(neigh)
		
	neigh_id = curr_id
	for idx, neigh in enumerate(valid_neighs):
		if idx != 0 and len(valid_neighs) != 1:
			max_id += 1
			neigh_id = max_id
		if neigh not in visited or (visited[neigh][0] != curr_id and visited[neigh][1] < curr_dist+1):
			visited[neigh] = (neigh_id, curr_dist+1)
			queue.append(neigh)	

#print the result
print("Part 1: " + str(visited[end_pos][1]))



"""Part 2"""
#remove all slopes
for i in range(m):
	for j in range(n):
		if area[i][j] not in [".", "#"]:
			area[i][j] = "."
			
#create a set of nodes of a graph representing the area with nodes at start, end and conjunctions
nodes = set()
nodes.add(start_pos)
nodes.add(end_pos)
queue = deque()
queue.append(start_pos)
visited = set()
visited.add(start_pos)
while len(queue) != 0:
	curr_pos = queue.popleft()

	neighs = []
	if curr_pos[0] > 0:
		neighs.append((curr_pos[0]-1,curr_pos[1]))
		
	if curr_pos[0] < m-1:
		neighs.append((curr_pos[0]+1,curr_pos[1]))

	if curr_pos[1] > 0:
		neighs.append((curr_pos[0],curr_pos[1]-1))

	if curr_pos[1] < n-1:
		neighs.append((curr_pos[0],curr_pos[1]+1))
		
	neigh_counter = 0	
	for neigh in neighs:
		neigh_tile = area[neigh[0]][neigh[1]]
		if neigh_tile != "#":
			neigh_counter += 1
			if neigh not in visited:
				visited.add(neigh)
				queue.append(neigh)
				
	if neigh_counter > 2:
		nodes.add(curr_pos)

#check which nodes are directly connected and how long the path is
edges = {}
for node in nodes:
	edges[node] = {}
for node1 in nodes:
	for node2 in nodes:
		if node1[0] < node2[0] or (node1[0] == node2[0] and node1[1] < node2[1]):
			neighs = []
			if node1[0] > 0:
				neighs.append((node1[0]-1,node1[1]))
			if node1[0] < m-1:
				neighs.append((node1[0]+1,node1[1]))
			if node1[1] > 0:
				neighs.append((node1[0],node1[1]-1))
			if node1[1] < n-1:
				neighs.append((node1[0],node1[1]+1))
			
			best_distance = None
			for curr_pos in neighs:
				curr_tile = area[curr_pos[0]][curr_pos[1]]
				if curr_tile != "#":
					distance = 1
					prev_pos = node1
					while curr_pos != node2:
						distance += 1
						neighs = []
						if curr_pos[0] > 0:
							neighs.append((curr_pos[0]-1,curr_pos[1]))
						if curr_pos[0] < m-1:
							neighs.append((curr_pos[0]+1,curr_pos[1]))
						if curr_pos[1] > 0:
							neighs.append((curr_pos[0],curr_pos[1]-1))
						if curr_pos[1] < n-1:
							neighs.append((curr_pos[0],curr_pos[1]+1))
							
						neigh_counter = 0
						for neigh in neighs:
							neigh_tile = area[neigh[0]][neigh[1]]
							if neigh_tile != "#" and neigh != prev_pos:
								next_pos = neigh
								neigh_counter += 1
							
						if neigh_counter != 1:
							distance = None
							break
							
						prev_pos = curr_pos
						curr_pos = next_pos
				
					if distance != None:
						if best_distance == None or distance > best_distance:
							best_distance = distance
					
			if best_distance != None:
				edges[node1][node2] = best_distance
				edges[node2][node1] = best_distance		

#define a function that calculates the maximum distance between two points with a list of already visited nodes
cache = {}
def get_longest(start, end, visited):
	addr = (start, end, frozenset(visited))
	if addr in cache:
		return cache[addr]
		
	curr_pos = start
	curr_visited = visited.copy()
	
	if curr_pos == end:
		return 0
	
	distance = None
	for next_node in edges[start]:
		if next_node not in visited:
			visited.add(next_node)
			amount = get_longest(next_node, end, visited)
			if amount != None:
				amount += edges[start][next_node]
			visited.remove(next_node)
			if amount != None and (distance == None or amount > distance):
				distance = amount
	cache[addr] = distance
	return distance
	
#print the result
visited = set()
visited.add(start_pos)
print("Part 2: " + str(get_longest(start_pos, end_pos, visited)))
