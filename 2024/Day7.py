from multiprocessing import Pool

"""Parse the input"""
with open("Day7.txt", "r") as f:
	data = f.readlines()[:-1]
	data = [line.split(": ") for line in data]
	data = [[int(line[0]), [int(val) for val in line[1][:-1].split(" ")]] for line in data]
	

"""Part 1"""
# Count the number of ways the final result can be reached from the partial one.
def find_operators(result, partial, remaining, allow_concatenation):
	if partial > result:
		return False
	if partial == result and len(remaining) == 0:
		return True
	if len(remaining) == 0:
		return False
	if find_operators(result, partial*remaining[0], remaining[1:], allow_concatenation):
		return True
	if find_operators(result, partial+remaining[0], remaining[1:], allow_concatenation):
		return True
	if allow_concatenation:
		if find_operators(result, partial*(10**len(str(remaining[0])))+remaining[0], remaining[1:], allow_concatenation):
			return True
	return False
	
# Count the number of ways for each line.
result = 0
for line in data:
	if find_operators(line[0], line[1][0], line[1][1:], False):
		result += line[0]
	
# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Do the same thing with concatenation in parallel.
def f(i_range):
	result = 0
	for i in range(i_range[0], i_range[1]):
		line = data[i]
		if find_operators(line[0], line[1][0], line[1][1:], True):
			result += line[0]
	return result

P = 16
num_lines = []
for i in range(P):
	num_lines.append(len(data) // P)
	if i < len(data) % P:
		num_lines[i] += 1
ranges = []
prev_max = 0
for i in range(P):
	ranges.append((prev_max, prev_max + num_lines[i]))
	prev_max += num_lines[i]
	
with Pool(P) as p:
	results = p.map(f, ranges)
result = sum(results)

# Print the result.
print("Part 2: " + str(result))
