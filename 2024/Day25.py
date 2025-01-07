"""Parse the input"""
import numpy as np
with open("Day25.txt", "r") as f:
	data = f.read()
	data = data.split("\n\n")[:-1]
	data = [block.split("\n") for block in data]
	data = [[[char for char in line] for line in block] for block in data]

data = np.array(data)

# Transform shapes into keys and locks.
keys = []
locks = []
for block in data:
	transposed_block = block.mT
	blocked_space = []
	for column in transposed_block:
		_, counts = np.unique(column, return_counts=True)
		blocked_space.append(counts[0] - 1)
	if block[0][0] == "#":
		locks.append(blocked_space)
	else:
		keys.append(blocked_space)


"""Part 1"""
# Check how many locks and keys fit together.
result = 0
for lock in locks:
	for key in keys:
		ok = True
		for i in range(5):
			if lock[i]+key[i] > 5:
				ok = False
				break
		
		if ok:
			result += 1

# Print the result.
print("Part 1: " + str(result))
