"""Parse the input"""
with open("Day9.txt", "r") as f:
	data = f.readlines()[0][:-1]

# Construct a list of tuples (file id, amount) with -1 id for free space.
file_map = []
for i, char in enumerate(data):
	value = int(char)
	if i % 2 == 0:
		file_map.append((i // 2, value))
	else:
		file_map.append((-1, value)) # map free space to id -1.
original_file_map = file_map.copy()


"""Part 1"""
# Copy rightmost file fragment to the leftmost free space according to rules.
new_file_map = []
left_idx = 0
left_tuple = file_map[left_idx]
right_idx = len(file_map)-1
right_tuple = file_map[right_idx]

while right_idx > left_idx:
	# If the next left index already contains a file, copy it into the result.
	if left_tuple[0] != -1:
		new_file_map.append(left_tuple)
		left_idx += 1
		left_tuple = file_map[left_idx]
	# If the right index contains a file...
	elif right_tuple[0] != -1:
		# If the right file is small enough, copy it into the the result.
		if right_tuple[1] <= left_tuple[1]:
			new_file_map.append(right_tuple)
			left_tuple = ((left_tuple[0], left_tuple[1]-right_tuple[1]))
			right_idx -= 1
			right_tuple = file_map[right_idx]
			# If the free space ended, increase left index.
			if left_tuple[1] == 0:
				left_idx += 1
				left_tuple = file_map[left_idx]
		# Otherwise, copy only part of it.
		else:
			new_file_map.append((right_tuple[0], left_tuple[1]))
			right_tuple = (right_tuple[0], right_tuple[1]-left_tuple[1])
			left_idx += 1
			left_tuple = file_map[left_idx]
	# If the right index is free space, skip it.
	else:
		right_idx -= 1
		right_tuple = file_map[right_idx]
# Handle the final copy. 
if right_tuple[0] != -1:
	if new_file_map[-1][0] == right_tuple[0]:
		new_file_map[-1] = (new_file_map[-1][0], new_file_map[-1][1]+right_tuple[1])
	else:
		new_file_map.append(right_tuple)

# Compute the checksum.
def compute_checksum(file_map):
	checksum = 0
	global_i = 0
	for i, file_tuple in enumerate(file_map):
		file_id, amount = file_tuple
		if file_id == -1:
			global_i += amount
			continue
		checksum += file_id  * (amount * global_i + amount*(amount-1)//2)
		global_i += amount
	return checksum

result = compute_checksum(new_file_map)

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Copy leftmost full file to the rightmost free space according to rules.
file_map = original_file_map.copy()
new_file_map = []
empty_idx = 0
max_file_idx = len(file_map)

while empty_idx < len(file_map):
	# If the next left index already contains a file, copy it into the result.
	if file_map[empty_idx][0] != -1:
		new_file_map.append(file_map[empty_idx])
		empty_idx += 1
		continue
	
	empty_space = file_map[empty_idx][1]
	found = False
	# For each file, starting from the right...
	for file_idx in reversed(range(empty_idx+1, max_file_idx)):
		# Skip empty space.
		if file_map[file_idx][0] == -1:
			continue
		# If the file is small enough, fully copy it.
		file_size = file_map[file_idx][1]
		if file_size <= empty_space:
			new_file_map.append(file_map[file_idx])
			file_map[file_idx] = (-1, file_size)
			found = True
			if file_size == empty_space:
				empty_idx += 1
			else:
				file_map[empty_idx] = (-1, empty_space-file_size)
			break
	# If no file was small enough, copy the empty space.	
	if not found:
		new_file_map.append(file_map[empty_idx])
		empty_idx += 1
	# Remove empty space to the right.
	while file_map[max_file_idx-1][0] == -1:
		max_file_idx -= 1

# Compute the checksum.
result = compute_checksum(new_file_map)

# Print the result.
print("Part 2: " + str(result))
