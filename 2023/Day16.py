from multiprocessing import Pool

#get the input
with open("Day16.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a matrix representing the cave
cave = [line[:-1] for line in data]
m = len(cave)
n = len(cave[0])

#define a function that, given a starting state, performs beam reflection and returns the number of energized cells
def count_energized(start_state):
	states = set()
	states_queue = []
	states_queue.append(start_state)
	
	#perform beam reflection
	while len(states_queue) != 0:
		curr_state = states_queue.pop()
		curr_i = curr_state[0]
		curr_j = curr_state[1]
		curr_dir = curr_state[2]
		next_i = None
		
		match curr_dir:
			case "R":
				if curr_j < n-1:
					next_i = curr_i
					next_j = curr_j+1

					next_cell = cave[next_i][next_j]
					match next_cell:
						case "/":
							next_dirs = "U"
						case "\\":
							next_dirs = "D"
						case "|":
							next_dirs = "UD"
						case _:
							next_dirs = "R"
			case "L":
				if curr_j > 0:
					next_i = curr_i
					next_j = curr_j-1

					next_cell = cave[next_i][next_j]
					match next_cell:
						case "/":
							next_dirs = "D"
						case "\\":
							next_dirs = "U"
						case "|":
							next_dirs = "UD"
						case _:
							next_dirs = "L"
			case "U":
				if curr_i > 0:
					next_i = curr_i-1
					next_j = curr_j

					next_cell = cave[next_i][next_j]
					match next_cell:
						case "/":
							next_dirs = "R"
						case "\\":
							next_dirs = "L"
						case "-":
							next_dirs = "LR"
						case _:
							next_dirs = "U"
			case _:
				if curr_i < m-1:
					next_i = curr_i+1
					next_j = curr_j

					next_cell = cave[next_i][next_j]
					match next_cell:
						case "/":
							next_dirs = "L"
						case "\\":
							next_dirs = "R"
						case "-":
							next_dirs = "LR"
						case _:
							next_dirs = "D"
		
		if next_i != None:
			for next_dir in next_dirs:
				next_state = (next_i, next_j, next_dir)
				if next_state not in states:
					states.add(next_state)
					states_queue.append(next_state)
									
	#count how many cells in the cave are active
	total = 0
	counted_states = set()
	for state in states:
		pos = (state[0],state[1])
		if pos not in counted_states:
			counted_states.add(pos)
			total += 1
	return total

"""Part 1"""
#perform beam reflection from the top left
start_state = (0,-1,"R")
result = count_energized(start_state)
	
#print the result
print("Part 1: " + str(result))



"""Part 2"""
#create a list of all starting positions
positions = []
for i in range(m):
	#start from the left
	positions.append((i,-1,"R"))
	#start from the right
	positions.append((i,n,"L"))
for j in range(n):
	#start from the top
	positions.append((-1,j,"D"))
	#start from the bottom
	positions.append((m,j,"U"))

#run the algorithm from all starting positions
with Pool(8) as p:
	results = p.map(count_energized, positions)
best = max(results)
		
#print the result
print("Part 2: " + str(best))	
