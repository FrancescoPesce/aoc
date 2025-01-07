from copy import deepcopy
from multiprocessing import Pool
import math

"""Parse the input"""
with open("Day14.txt", "r") as f:
	data = f.readlines()[:-1]
	data = [line.split(" ") for line in data]
	data = [[part.split("=")[1].split(",") for part in line] for line in data]
	data = [[[int(value) for value in part] for part in line] for line in data]
original_data = deepcopy(data)


"""Part 1"""
# Apply robot movement.
i_size = 103
j_size = 101

def move_robots(num_steps, data):
	for idx, robot in enumerate(data):
		p, v = robot
		p[0] += v[0] * num_steps
		p[1] += v[1] * num_steps
		p[0] = p[0] % j_size
		p[1] = p[1] % i_size
		data[idx][0] = p
		
move_robots(100, data)

# Count robots in each quadrant.
quadrants = [0, 0, 0, 0]
for robot in data:
	pos = robot[0]
	if pos[0] < j_size // 2:
		if pos[1] < i_size // 2:
			quadrants[0] += 1
		elif pos[1] > i_size // 2:
			quadrants[1] += 1
	elif pos[0] > j_size // 2:
		if pos[1] < i_size // 2:
			quadrants[2] += 1
		elif pos[1] > i_size // 2:
			quadrants[3] += 1
	

# Print the result.
result = quadrants[0] * quadrants[1] * quadrants[2] * quadrants[3]
print("Part 1: " + str(result))


"""Part 2"""
# Get a boolean map of the presence of robots.
def get_map(local_data):
	area = [[False for j in range(j_size)] for i in range(i_size)]
	for robot in local_data:
		pos = robot[0]
		area[pos[1]][pos[0]] = True
		
	return area

# Simulate movement until a vertical edge of threshold robots is found.
def f(times):
	# Prepare the data.
	start_time, end_time = times
	local_data = original_data
	turn_counter = start_time
	move_robots(start_time, local_data)
	threshold = 10
	
	while turn_counter < end_time:
		# More robots and update the map.
		move_robots(1, local_data)
		area = get_map(local_data)
		turn_counter += 1
		
		# Check if the edge is found.
		counter = 0
		found = False
		for j in range(j_size):
			for i in range(i_size):
				if area[i][j]:
					counter += 1
				else:
					counter = 0
				if counter >= threshold:
					return turn_counter
	return math.inf
		
P = 16
step = 500

# Simulate step steps on each processor and return the minimum value found.
attempt = 0
while True:
	result = 0
	times = [(attempt*P*step + step*i, attempt*P*step + step*(i+1)) for i in range(P)]
	with Pool(P) as p:
		results = p.map(f, times)
	
	result = min(results)
	if result < math.inf:
		break
	
	attempt += 1
		
# Print the result.
print("Part 2: " + str(result))
