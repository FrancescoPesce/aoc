#get the input
with open("Day22.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a list of bricks, each represented as a list of triples
bricks = [[tuple([int(value) for value in half.split(",")]) for half in line.split("~")] for line in data]

#sort bricks so that the lowest value is in the first tuple and add a label with the direction of the brick
for i, brick in enumerate(bricks):
	for idx in range(3):
		if brick[1][idx] < brick[0][idx]:
			temp = brick[1]
			brick[1] = brick[0]
			brick[0] = temp
			break
		if brick[1][idx] != brick[0][idx]:
			brick.append(idx)
			break
	if len(brick) == 2:
		brick.append(None)

maxs = [0,0,0]
for brick in bricks:
	for i in range(3):
		maxs[i] = max(maxs[i], brick[1][i])

#create a 3D array of space
space = []
for i in range(maxs[0]+1):
	space.append([])
	for j in range(maxs[1]+1):
		space[-1].append([])
		for k in range(maxs[2]+1):
			space[i][j].append(None)
		
#define a function to get the list of points occupied by a brick
def get_points(brick):
	points = []
	if brick[2] == 0:
		for i in range(brick[0][0],brick[1][0]+1):
			points.append((i,brick[0][1],brick[0][2]))
	if brick[2] == 1:
		for j in range(brick[0][1],brick[1][1]+1):
			points.append((brick[0][0],j,brick[0][2]))
	if brick[2] == 2:
		for k in range(brick[0][2],brick[1][2]+1):
			points.append((brick[0][0],brick[0][1],k))
	else:
		points.append((brick[0][0],brick[0][1],brick[0][2]))
	return points

#initialize the array with brick contents
for idx, brick in enumerate(bricks):
	for point in get_points(brick):
		space[point[0]][point[1]][point[2]] = idx

#make blocks fall
for z in range(2,maxs[2]+1):
	current_bricks = []
	for x in range(maxs[0]+1):
		for y in range(maxs[1]+1):
			val = space[x][y][z]
			if val != None and val not in current_bricks:
				current_bricks.append(val)
	for idx in current_bricks:
		brick = bricks[idx]
		if brick[0][2] == z:
			curr_z = z
			touching = False
			points = get_points(brick)
			while not touching and curr_z > 1:
				for point in points:
					if space[point[0]][point[1]][curr_z-1] != None:
						touching = True
						break
				if not touching:
					curr_z -= 1
			if not touching:
				curr_z = 1
			delta = brick[1][2] - brick[0][2]
			brick[0] = (brick[0][0], brick[0][1], curr_z)
			brick[1] = (brick[1][0], brick[1][1], curr_z + delta)
			bricks[idx] = brick
			for point in points:
				space[point[0]][point[1]][point[2]] = None
				space[point[0]][point[1]][point[2]-z+curr_z] = idx

"""Part 1"""
#get a set of bricks that can be removed safely
valid = set()
for idx in range(len(bricks)):
	valid.add(idx)
	
#get a list of the blocks that would fall if a block was removed
falling_implications = {}
valid = set()
for idx in range(len(bricks)):
	valid.add(idx)
for idx, brick in enumerate(bricks):
	points = get_points(brick)
	holders = []
	for point in points:
		val = space[point[0]][point[1]][point[2]-1]
		if val != None and val not in holders and val != idx:
			holders.append(val)
	falling_implications[idx] = holders
	if len(holders) == 1:
		other = holders[0]
		if other in valid:
			valid.remove(other)

#print the result
print("Part 1: " + str(len(valid)))



"""Part 2"""
#define a function that returns the blocks that would fall if the provided one fell
long_falling_implications = {}
def get_falling(brick_idx):
	if brick_idx in long_falling_implications:
		return long_falling_implications[brick_idx]
		
	if brick_idx in valid:
		frozen_fallers = frozenset()
		long_falling_implications[brick_idx] = frozen_fallers
		return frozen_fallers
		
	fallers = set()
	changed = True
	
	while changed:
		changed = False
		for other in range(len(bricks)):
			if other not in fallers and other != brick_idx and bricks[other][1][2] >= bricks[brick_idx][1][2]+1:
				falling = False
				for holder in falling_implications[other]:
					if holder in fallers or holder == brick_idx:
						falling = True
						break
				if falling:
					for holder in falling_implications[other]:
						if holder != brick_idx and holder not in fallers:
							falling = False
							break
				if falling:
					changed = True
					fallers.add(other)
					fallers = fallers.union(get_falling(other))
	
	frozen_fallers = frozenset(fallers)
	long_falling_implications[brick_idx] = frozen_fallers
	return frozen_fallers
	
#main loop
total = 0
for idx in range(len(bricks)):
	total += len(get_falling(idx))

#print the result
print("Part 2: " + str(total))
