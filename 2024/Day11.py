"""Parse the input"""
with open("Day11.txt", "r") as f:
	data = f.readlines()
	data = data[0][:-1]
	data = [int(value) for value in data.split(" ")]

# Store the data in a dictionary with the number of stones of each value.
# Ordering is lost.
original_stones = {}
for value in data:
	if value in original_stones:
		original_stones[value] += 1
	else:
		original_stones[value] = 1


"""Part 1"""
# Add a stone to the dictionary.
def add_stone(stones, stone, amount):
	if stone in stones:
		stones[stone] += amount
	else:
		stones[stone] = amount

# Apply the rules turns times and compute the result.
def compute_result(turns):
	global original_stones
	stones = original_stones.copy()
	
	# Apply the rules
	for idx in range(turns):
		new_stones = {}
		for stone in stones:
			amount = stones[stone]
			
			# Rule 1.
			if stone == 0:
				add_stone(new_stones, 1, amount)
				continue
			
			# Rule 2.
			stone_str = str(stone)
			num_digits = len(stone_str)
			if num_digits % 2 == 0:
				stone_1 = int(stone_str[:num_digits//2])
				stone_2 = int(stone_str[num_digits//2:])
				
				add_stone(new_stones, stone_1, amount)
				add_stone(new_stones, stone_2, amount)
				
				continue
			
			# Rule 3.
			add_stone(new_stones, stone*2024, amount)
		stones = new_stones

	# Count the number of stones.
	result = 0
	for stone in stones:
		result += stones[stone]
	return result

# Print the result.
print("Part 1: " + str(compute_result(25)))


"""Part 2"""
# Print the result.
print("Part 2: " + str(compute_result(75)))
