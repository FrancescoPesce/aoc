"""Parsing"""
with open("Day1.txt", "r") as f:
	data = f.readlines()
	data = data[:-1]
	data = [line[:-1] for line in data]

# Split the lists.
left_list = []
right_list = []
for line in data:
	left_list.append(int(line.split(" ")[0]))
	right_list.append(int(line.split(" ")[-1]))


""" Part 1 """
# Sort the lists.
left_list.sort()
right_list.sort()

# Compute the result.
result = 0
for i in range(len(left_list)):
	difference = right_list[i] - left_list[i]
	result += abs(difference)

# Print the result.
print("Part 1: " + str(result))


""" Part 2 """
# Compute the occurences of each number in the right list.
right_occurrences = {}
for num in right_list:
	if num in right_occurrences:
		right_occurrences[num] += 1
	else:
		right_occurrences[num] = 1

# Compute the result.
result = 0
for num in left_list:
	if num in right_occurrences:
		similarity = num*right_occurrences[num]
		result += similarity

# Print the result.
print("Part 2: " + str(result))
