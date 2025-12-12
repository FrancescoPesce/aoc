""" Parse the input. """
with open("Day6.txt", "r") as f:
	data = f.read().splitlines()[:-1]



""" Part 1. """
# Parse the data for part 1.
data_1 = [line.split(" ") for line in data]
data_1 = [[elem for elem in line if elem != ""] for line in data_1]
numbers = [[int(num) for num in line] for line in data_1[:-1]]
ops = data_1[-1]

# Compute the result.
counter = 0
for i in range(len(numbers[0])):
	partial_counter = numbers[0][i]
	op = ops[i]
	for j in range(1, len(numbers)):
		if op == "+":
			partial_counter += numbers[j][i]
		else:
			assert op == "*"
			partial_counter *= numbers[j][i]
	counter += partial_counter

print("Part 1: " + str(counter))



""" Part 2. """
# Parse the data for part 2.
# Transpose.
data_2 = [[] for _ in range(len(data[0]))]
for i in range(len(data)):
	for j in range(len(data[i])):
		data_2[j].append(data[i][j])
# Ops did not change, discard them.
data_2 = [line[:-1] for line in data_2]
# Create lists of numbers.
numbers = []
problem = []
for line in data_2:
	line = "".join(line)
	try:
		problem.append(int(line))
	except:
		numbers.append(problem)
		problem = []
numbers.append(problem)
assert len(numbers) == len(ops)

# Compute the result.
counter = 0
for i in range(len(numbers)):
	problem = numbers[i]
	op = ops[i]
	partial_counter = problem[0]
	for j in range(1, len(problem)):
		if op == "+":
			partial_counter += problem[j]
		else:
			assert op == "*"
			partial_counter *= problem[j]
	counter += partial_counter

print("Part 2: " + str(counter))
