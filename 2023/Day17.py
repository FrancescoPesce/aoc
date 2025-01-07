from collections import deque
from math import inf
from multiprocessing import Pool

#get the input
with open("Day17.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a matrix of heat loss
matrix = [[int(char) for char in line[:-1]] for line in data]
m = len(matrix)
n = len(matrix[0])

#define a function to get the lowest possible heat loss while going at least min_consecutive tiles and at most max_consecutive tiles in a set direction
#min_consecutive should be at least 1
def get_heatloss(min_consecutive, max_consecutive):
	queue = deque()
	state1 = ((0,min_consecutive),"R",min_consecutive)
	state2 = ((min_consecutive,0),"D",min_consecutive)
	queue.append(state1)
	queue.append(state2)
	record = inf
	visited = {}
	amount1 = 0
	amount2 = 0
	for i in range(1,min_consecutive+1):
		amount1 += matrix[0][i]
		amount2 += matrix[i][0]
	visited[state1] = amount1
	visited[state2] = amount2

	while len(queue) != 0:
		#get data from the queue
		current_state = queue.popleft()
		current_pos = current_state[0]
		current_i = current_pos[0]
		current_j = current_pos[1]
		current_dir = current_state[1]
		current_consecutive = current_state[2]
		current_value = visited[current_state]
		
		#check if this is the end position
		if current_pos == (m-1,n-1):
			if current_value < record:	
				record = current_value
		
		#get the next valid states
		next_states = {}
		match current_dir:
			case "R":
				if current_i-min_consecutive >= 0:
					amount = current_value
					for i in range(current_i-min_consecutive, current_i):
						amount += matrix[i][current_j]
					next_states[((current_i-min_consecutive,current_j),"U",min_consecutive)] = amount
				if current_i+min_consecutive < m:
					amount = current_value
					for i in range(current_i+1, current_i+min_consecutive+1):
						amount += matrix[i][current_j]
					next_states[((current_i+min_consecutive,current_j),"D",min_consecutive)] = amount
				if current_j < n-1 and current_consecutive != max_consecutive:
					amount = current_value + matrix[current_i][current_j+1]
					next_states[((current_i,current_j+1),"R",current_consecutive+1)] = amount
			case "L":
				if current_i-min_consecutive >= 0:
					amount = current_value
					for i in range(current_i-min_consecutive, current_i):
						amount += matrix[i][current_j]
					next_states[((current_i-min_consecutive,current_j),"U",min_consecutive)] = amount
				if current_i+min_consecutive < m:
					amount = current_value
					for i in range(current_i+1, current_i+min_consecutive+1):
						amount += matrix[i][current_j]
					next_states[((current_i+min_consecutive,current_j),"D",min_consecutive)] = amount
				if current_j > 0 and current_consecutive != max_consecutive:
					amount = current_value + matrix[current_i][current_j-1]
					next_states[((current_i,current_j-1),"L",current_consecutive+1)] = amount
			case "D":
				if current_j-min_consecutive >= 0:
					amount = current_value
					for j in range(current_j-min_consecutive, current_j):
						amount += matrix[current_i][j]
					next_states[((current_i,current_j-min_consecutive),"L",min_consecutive)] = amount
				if current_j+min_consecutive < n:
					amount = current_value
					for j in range(current_j+1, current_j+min_consecutive+1):
						amount += matrix[current_i][j]
					next_states[((current_i,current_j+min_consecutive),"R",min_consecutive)] = amount
				if current_i < m-1 and current_consecutive != max_consecutive:
					amount = current_value + matrix[current_i+1][current_j]
					next_states[((current_i+1,current_j),"D",current_consecutive+1)] = amount
			case _:
				if current_j-min_consecutive >= 0:
					amount = current_value
					for j in range(current_j-min_consecutive, current_j):
						amount += matrix[current_i][j]
					next_states[((current_i,current_j-min_consecutive),"L",min_consecutive)] = amount
				if current_j+min_consecutive < n:
					amount = current_value
					for j in range(current_j+1, current_j+min_consecutive+1):
						amount += matrix[current_i][j]
					next_states[((current_i,current_j+min_consecutive),"R",min_consecutive)] = amount
				if current_i > 0 and current_consecutive != max_consecutive:
					amount = current_value + matrix[current_i-1][current_j]
					next_states[((current_i-1,current_j),"U",current_consecutive+1)] = amount
			
		#enqueue states and update data in the dictionary		
		for next_state in next_states:
			next_value = next_states[next_state]
			if next_state in visited:
				if visited[next_state] <= next_value:
					continue
			visited[next_state] = next_value
			queue.append(next_state)
			
	return record
	
"""Part 1 and 2"""
#print the results
print("Part 1: " + str(get_heatloss(1, 3)))
print("Part 2: " + str(get_heatloss(4, 10)))
