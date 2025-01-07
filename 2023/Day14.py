from copy import deepcopy

#get the input
with open("Day14.txt") as f:
	data = f.readlines()
data = data[:-1]

#get a matrix of characters
area = [list(line)[:-1] for line in data]
n = len(area[0])
m = len(area)
original_area = deepcopy(area)

#define a function to rotate north
def rotate_N():
	lowest_positions = [0]*n
	for i in range(m):
		for j in range(n):
			if area[i][j] == "#":
				lowest_positions[j] = i+1
			elif area[i][j] == "O":
				area[i][j] = "."
				area[lowest_positions[j]][j] = "O"
				lowest_positions[j] += 1
				
#define a function to calculate the value of the area
def get_value():
	total = 0
	for i, line in enumerate(area):
		for elem in line:
			if elem == "O":
				total += n-i
	return total

"""Part 1"""
#apply north rotation
rotate_N()

#print the result
print("Part 1: " + str(get_value()))



"""Part 2"""
#define functions to rotate in other directions
def rotate_S():
	highest_positions = [m-1]*n
	for i in range(m-1,-1,-1):
		for j in range(n):
			if area[i][j] == "#":
				highest_positions[j] = i-1
			elif area[i][j] == "O":
				area[i][j] = "."
				area[highest_positions[j]][j] = "O"
				highest_positions[j] -= 1
def rotate_W():
	leftmost_positions = [0]*m
	for j in range(n):
		for i in range(m):
			if area[i][j] == "#":
				leftmost_positions[i] = j+1
			elif area[i][j] == "O":
				area[i][j] = "."
				area[i][leftmost_positions[i]] = "O"
				leftmost_positions[i] += 1
def rotate_E():
	rightmost_positions = [n-1]*m
	for j in range(n-1,-1,-1):
		for i in range(m):
			if area[i][j] == "#":
				rightmost_positions[i] = j-1
			elif area[i][j] == "O":
				area[i][j] = "."
				area[i][rightmost_positions[i]] = "O"
				rightmost_positions[i] -= 1
	
#define a function to get a set of coordinates of "O" rocks (which uniquely identifies the area)
def get_state():
	state = set()
	for i, line in enumerate(area):
		for j, elem in enumerate(line):
			if elem == "O":
				state.add((i,j))
	return frozenset(state)
				
#find a loop
area = original_area
visited_states = {}
cycles = 0
visited_states[get_state()] = cycles
while True:
	rotate_N()
	rotate_W()
	rotate_S()
	rotate_E()
	cycles += 1
	state = get_state()
	if state in visited_states:
		loop_length = cycles - visited_states[state]
		break
	visited_states[state] = cycles

#apply last rotations
for _ in range((1000000000-cycles) % loop_length):
	rotate_N()
	rotate_W()
	rotate_S()
	rotate_E()
	
#print the result
print("Part 2: " + str(get_value()))
