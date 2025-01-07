from collections import deque
from math import ceil
from copy import deepcopy

#get the input
with open("Day21.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a matrix representing the garden
garden = [list(line[:-1]) for line in data]
m = len(garden)
n = len(garden[0])

#find the initial position
for i, line in enumerate(garden):
	for j, tile in enumerate(line):
		if tile == "S":
			start_pos = (i, j)
			break

"""Part 1"""
#define a function to count the reachable tiles after num_steps
def get_reachable(num_steps):
	curr_queue = deque()
	curr_queue.append(start_pos)
	visited = set()
	distance = 0
	recheable = set()
	while distance <= num_steps:
		new_queue = deque()
		while len(curr_queue) != 0:
			curr_pos = curr_queue.popleft()
			if distance % 2 == num_steps % 2:
				recheable.add(curr_pos)
			
			neighs = []
			if curr_pos[0] > 0:
				neighs.append((curr_pos[0]-1,curr_pos[1]))
			if curr_pos[0] < m-1:
				neighs.append((curr_pos[0]+1,curr_pos[1]))
			if curr_pos[1] > 0:
				neighs.append((curr_pos[0],curr_pos[1]-1))
			if curr_pos[1] < n-1:
				neighs.append((curr_pos[0],curr_pos[1]+1))
				
			for neigh in neighs:
				if neigh not in visited and garden[neigh[0]][neigh[1]] != "#":
					visited.add(neigh)
					new_queue.append(neigh)
		
		curr_queue = new_queue
		distance += 1
		
	return recheable
	
#print the result
print("Part 1: " + str(len(get_reachable(64))))



"""Part 2"""
#input observations
#the input contains an empty line and column around the starting position
#there is an empty romboid around the start position and num_steps % n = 65
#n=m=131
num_steps = 26501365

#define a function to compute the distances of any visitable point in the starting garden from the provided starting position
def get_distances(begin_pos):
	queue = deque()
	queue.append(begin_pos)
	visited = {}
	visited[begin_pos] = 0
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
			
		for neigh in neighs:
			if neigh not in visited and garden[neigh[0]][neigh[1]] != "#":
				visited[neigh] = visited[curr_pos] + 1
				queue.append(neigh)
	return visited
		
#calculate the number of gardens traversed in a direction
semi_length = (num_steps // n)

#count the number of inner and outer valid points in a garden, for both odd and even numbers of steps
even_total = 0
even_outer = 0
even_inner = 0
even_limit = 0
odd_total = 0
odd_outer = 0
odd_inner = 0
odd_limit = 0
distances = get_distances(start_pos)
for pos in distances:
	if distances[pos] % 2 == 0:
		if abs(pos[0]-start_pos[0])+abs(pos[1]-start_pos[1]) < num_steps%n:
			even_inner += 1
		elif abs(pos[0]-start_pos[0])+abs(pos[1]-start_pos[1]) == num_steps%n:
			even_limit += 1
		else:
			even_outer += 1
		even_total += 1
	else:
		if abs(pos[0]-start_pos[0])+abs(pos[1]-start_pos[1]) < num_steps%n:
			odd_inner += 1
		elif abs(pos[0]-start_pos[0])+abs(pos[1]-start_pos[1]) == num_steps%n:
			odd_limit += 1
		else:
			odd_outer += 1
		odd_total += 1

#get the total number of points
result = (semi_length+1)**2*odd_total - (semi_length+1)*odd_outer + semi_length**2*even_total + semi_length*(even_outer+even_limit)

#print the result
print("Part 2: " + str(result))

