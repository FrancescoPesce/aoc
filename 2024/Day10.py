"""Parse the input"""
with open("Day10.txt", "r") as f:
	data = f.readlines()
	data = [line for line in data[:-1]]
	data = [[int(char) for char in line[:-1]] for line in data]
i_size = len(data)
j_size = len(data[0])


"""Part 1"""
# Find the positions of 9s reachable by position (i,j) with previous value prev_value.
def find_9s(i, j, prev_value):
	if i < 0 or j < 0 or i >= i_size or j >= j_size:
		return set()
	new_value = data[i][j]
	if new_value != prev_value + 1:
		return set()
	if new_value == 9:
		return set([(i,j)])
	
	return find_9s(i+1,j,new_value).union(find_9s(i-1,j,new_value)).union(find_9s(i,j+1,new_value)).union(find_9s(i,j-1,new_value))

# Compute the total trailhead score.
result = 0
for i in range(i_size):
	for j in range(j_size):
		if data[i][j] == 0:
			result += len(find_9s(i, j, -1))

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Count the trails reachable by position (i,j) with previous value prev_value.
def count_trails(i, j, prev_value):
	if i < 0 or j < 0 or i >= i_size or j >= j_size:
		return 0
	new_value = data[i][j]
	if new_value != prev_value + 1:
		return 0
	if new_value == 9:
		return 1
	
	return count_trails(i+1,j,new_value) + count_trails(i-1,j,new_value) + count_trails(i,j+1,new_value) + count_trails(i,j-1,new_value)

# Compute the total rating.
result = 0
for i in range(i_size):
	for j in range(j_size):
		if data[i][j] == 0:
			result += count_trails(i, j, -1)

# Print the result.
print("Part 1: " + str(result))
