"""Parse the input"""
with open("Day19.txt", "r") as f:
	data = f.readlines()
	data = [line[:-1] for line in data[:-1]]

patterns = data[0].split(", ")
towels = data[2:]


"""Part 1"""
# Create a recursive function to check if a given towel is possible to create.
def is_possible(towel_idx, start_idx):
	towel = towels[towel_idx][start_idx:]
	length = len(towel)
	
	if length == 0:
		return True
	
	for pattern in patterns:
		pattern_length = len(pattern)
		if towel[:pattern_length] != pattern:
			continue
		if is_possible(towel_idx, start_idx+pattern_length):
			return True
	
	return False

# Get the result.
result = 0
for towel_idx in range(len(towels)):
	if is_possible(towel_idx, 0):
		result += 1

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Create a recursive function to count the ways to create a given towel.
counters = {}
def count_possible(towel_idx, start_idx):
	towel = towels[towel_idx][start_idx:]
	
	if towel in counters:
		return counters[towel]
	
	length = len(towel)
	if length == 0:
		return 1
	
	counter = 0
	for pattern in patterns:
		pattern_length = len(pattern)
		if towel[:pattern_length] != pattern:
			continue
		counter += count_possible(towel_idx, start_idx+pattern_length)
	
	counters[towel] = counter
	return counter

# Get the result.
result = 0
for towel_idx in range(len(towels)):
	result += count_possible(towel_idx, 0)

# Print the result.
print("Part 2: " + str(result))
