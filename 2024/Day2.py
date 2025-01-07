"""Parse the input"""
with open("Day2.txt", "r") as f:
	data = f.readlines()
	data = [line[:-1].split(" ") for line in data[:-1]]
	data = [[int(value) for value in line] for line in data]


"""Part 1"""
# Define a fuction to test if a report is safe.
# It returns 0 if it is, and the index that breaks
# the safeness if not.
def compute_unsafe(line):
	if len(line) == 1:
		return 0
	else:
		maybe_decreasing = (line[0] > line[1])
		for i in range(1, len(line)):
			if maybe_decreasing:
				if line[i] >= line[i-1]:
					return i
			else:
				if line[i] <= line[i-1]:
					return i
			if abs(line[i] - line[i-1]) > 3:
				return i
		return 0

# Count the safe reports.
result = 0
for line in data:
	if compute_unsafe(line) == 0:
		result += 1

 # Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Count the safe reports.
result = 0
for line in data:
	break_index = compute_unsafe(line)
	if break_index == 0:
		result += 1
	else:
		# If break_index breaks the safety, then either break_index or
		# the previous value need to be removed, or the assumed sorting 
		# is wrong due to indices 0 or 1.
		possible_indices = set([0, 1, break_index-1, break_index])
		for index in possible_indices:
			new_line = [line[i] for i in range(len(line)) if i != index]
			if compute_unsafe(new_line) == 0:
				result += 1
				break

 # Print the result.
print("Part 2: " + str(result))
