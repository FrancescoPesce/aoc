from collections import deque

#get the input
with open("Day10.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a dictionary of positions of pipes and their direction
#first value increases from top to bottom, second value increases from left to right
pipes = {}
for i, line in enumerate(data):
	for j, token in enumerate(list(line)[:-1]):
		pipes[(i,j)] = token
max_i = i
max_j = j
			
#find the start position
for pipe in pipes:
	if pipes[pipe] == "S":
		start = pipe
		break
	
"""Part 1"""	
#get a dictionary of pipes adjacent to the starting position and the direction in which they were entered
current_pipes = {(start[0]-1,start[1]):"D", (start[0]+1,start[1]):"U", (start[0],start[1]-1):"R", (start[0],start[1]+1):"L"}

#main loop
steps = 1
done = False
while not done:
	steps += 1
	new_pipes = {}
	
	for pipe_pos in current_pipes:
		#check if in bounds
		if pipe_pos[0] < 0 or pipe_pos[0] > max_i or pipe_pos[1] < 0 or pipe_pos[1] > max_j:
			continue
			
		pipe_type = pipes[pipe_pos]
		pipe_dir = current_pipes[pipe_pos]
		
		#check if done
		if pipe_type == "S":
			loop_dir = pipe_dir
			done = True
			break
		
		#add a different position based on the type of pipe
		if pipe_type == "|":
			if pipe_dir == "D":
				new_pipes[(pipe_pos[0]-1,pipe_pos[1])] = "D"
			elif pipe_dir == "U":
				new_pipes[(pipe_pos[0]+1,pipe_pos[1])] = "U"
		elif pipe_type == "-":
			if pipe_dir == "L":
				new_pipes[(pipe_pos[0],pipe_pos[1]+1)] = "L"
			elif pipe_dir == "R":
				new_pipes[(pipe_pos[0],pipe_pos[1]-1)] = "R"
		elif pipe_type == "L":
			if pipe_dir == "U":
				new_pipes[(pipe_pos[0],pipe_pos[1]+1)] = "L"
			elif pipe_dir == "R":
				new_pipes[(pipe_pos[0]-1,pipe_pos[1])] = "D"
		elif pipe_type == "J":
			if pipe_dir == "U":
				new_pipes[(pipe_pos[0],pipe_pos[1]-1)] = "R"
			elif pipe_dir == "L":
				new_pipes[(pipe_pos[0]-1,pipe_pos[1])] = "D"	
		elif pipe_type == "7":
			if pipe_dir == "D":
				new_pipes[(pipe_pos[0],pipe_pos[1]-1)] = "R"
			elif pipe_dir == "L":
				new_pipes[(pipe_pos[0]+1,pipe_pos[1])] = "U"
		elif pipe_type == "F":
			if pipe_dir == "D":
				new_pipes[(pipe_pos[0],pipe_pos[1]+1)] = "L"
			elif pipe_dir == "R":
				new_pipes[(pipe_pos[0]+1,pipe_pos[1])] = "U"
		
	current_pipes = new_pipes

#correct the result
steps = steps // 2
	
#print the result
print("Part 1: " + str(steps))



"""Part 2"""
#get where the loop starts
if loop_dir == "D":
	loop_pos = (start[0]+1, start[1])
	loop_dir = "U"
elif loop_dir == "U":
	loop_pos = (start[0]-1, start[1])
	loop_dir = "D"
elif loop_dir == "R":
	loop_pos = (start[0], start[1]+1)
	loop_dir = "L"
else:
	loop_pos = (start[0], start[1]-1)
	loop_dir = "R"
	
#prepare a queue of outside positions for BFS
queue = deque()

#get a map of positions and their colors
#positions include intermediate positions between pipes and coordinates are twice the ones used in previous maps
#colors: 
#0: undecided
#1: loop
#2: outside
color_map = {}
for i in range(-1,2*max_i+2):
	for j in range(-1,2*max_j+2):
		if i < 0 or j < 0 or i == 2*max_i+1 or j == 2*max_j+1:
			color_map[(i,j)] = 2
			queue.append((i,j))
		else:
			color_map[(i,j)] = 0
		
#write the color of loop pipes
pipe_pos = loop_pos
pipe_dir = loop_dir
if pipe_dir == "U":
	additional_pos = (2*pipe_pos[0]-1,2*pipe_pos[1])
elif pipe_dir == "D":
	additional_pos = (2*pipe_pos[0]+1,2*pipe_pos[1])
elif pipe_dir == "L":
	additional_pos = (2*pipe_pos[0],2*pipe_pos[1]-1)
elif pipe_dir == "R":
	additional_pos = (2*pipe_pos[0],2*pipe_pos[1]+1)

color_map[(2*pipe_pos[0],2*pipe_pos[1])] = 1
color_map[additional_pos] = 1
while pipe_pos != start:
	pipe_type = pipes[pipe_pos]
	
	if pipe_type == "|":
		if pipe_dir == "D":
			pipe_pos = (pipe_pos[0]-1,pipe_pos[1])
			pipe_dir = "D"
		elif pipe_dir == "U":
			pipe_pos = (pipe_pos[0]+1,pipe_pos[1])
			pipe_dir = "U"
	elif pipe_type == "-":
		if pipe_dir == "L":
			pipe_pos = (pipe_pos[0],pipe_pos[1]+1)
			pipe_dir = "L"
		elif pipe_dir == "R":
			pipe_pos = (pipe_pos[0],pipe_pos[1]-1)
			pipe_dir = "R"
	elif pipe_type == "L":
		if pipe_dir == "U":
			pipe_pos = (pipe_pos[0],pipe_pos[1]+1)
			pipe_dir = "L"
		elif pipe_dir == "R":
			pipe_pos = (pipe_pos[0]-1,pipe_pos[1])
			pipe_dir = "D"
	elif pipe_type == "J":
		if pipe_dir == "U":
			pipe_pos = (pipe_pos[0],pipe_pos[1]-1)
			pipe_dir = "R"
		elif pipe_dir == "L":
			pipe_pos = (pipe_pos[0]-1,pipe_pos[1])
			pipe_dir = "D"	
	elif pipe_type == "7":
		if pipe_dir == "D":
			pipe_pos = (pipe_pos[0],pipe_pos[1]-1)
			pipe_dir = "R"
		elif pipe_dir == "L":
			pipe_pos = (pipe_pos[0]+1,pipe_pos[1])
			pipe_dir = "U"
	elif pipe_type == "F":
		if pipe_dir == "D":
			pipe_pos = (pipe_pos[0],pipe_pos[1]+1)
			pipe_dir = "L"
		elif pipe_dir == "R":
			pipe_pos = (pipe_pos[0]+1,pipe_pos[1])
			pipe_dir = "U"
	
	if pipe_dir == "U":
		additional_pos = (2*pipe_pos[0]-1,2*pipe_pos[1])
	elif pipe_dir == "D":
		additional_pos = (2*pipe_pos[0]+1,2*pipe_pos[1])
	elif pipe_dir == "L":
		additional_pos = (2*pipe_pos[0],2*pipe_pos[1]-1)
	elif pipe_dir == "R":
		additional_pos = (2*pipe_pos[0],2*pipe_pos[1]+1)
	
	color_map[(2*pipe_pos[0],2*pipe_pos[1])] = 1
	color_map[additional_pos] = 1
		
#color everything using BFS
while len(queue) != 0:
	pos = queue.popleft()
	neighs = [(pos[0]-1,pos[1]), (pos[0]+1,pos[1]), (pos[0],pos[1]-1), (pos[0],pos[1]+1)]
	for neigh in neighs:
		if neigh in color_map:
			if color_map[neigh] == 0:
				color_map[neigh] = 2
				queue.append(neigh)
					
#main loop
count = 0
for pipe in pipes:
	if color_map[(pipe[0]*2,pipe[1]*2)] == 0:
		count += 1

#print the result
print("Part 2: " + str(count))
