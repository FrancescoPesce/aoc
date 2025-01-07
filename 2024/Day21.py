import math
"""Parse the input"""
with open("Day21.txt", "r") as f:
	data = f.readlines()
	data = [line[:-1] for line in data[:-1]]


"""Part 1"""
# Define keypad positions.
numeric_keypad = {"7": (0,0), "8": (0,1), "9": (0,2),
                  "4": (1,0), "5": (1,1), "6": (1,2),
                  "1": (2,0), "2": (2,1), "3": (2,2),
                              "0": (3,1), "A": (3,2)}

directional_keypad = {            "^": (0,1), "A": (0,2),
                      "<": (1,0), "v": (1,1), ">": (1,2)}
       
# Find all permutations of lr_amount of up/down movements and ud_amount of left/right movements.
# lr_value and ud_value are the symbols used for the relative movements.   
def find_permutations(lr_amount, ud_amount, lr_value, ud_value):
	# Base cases.
	if lr_amount == 0 and ud_amount == 0:
		return [""]
	if lr_amount == 0:
		return [ud_amount * ud_value]
	if ud_amount == 0:
		return [lr_amount * lr_value]
		
	# Recursive step.
	result = []
	for sub in find_permutations(lr_amount-1, ud_amount, lr_value, ud_value):
		result.append(lr_value + sub)
	for sub in find_permutations(lr_amount, ud_amount-1, lr_value, ud_value):
		result.append(ud_value + sub)
	return result

# Get possible directions needed to go from start_pos to end_pos with minimum presses
# using one directional keypad layer.
# This is missing-tile safe for both keypads.
def get_directions(start_pos, end_pos, banned_tile):
	# Check number and value of directional motions.
	right_amount = end_pos[1]-start_pos[1]
	down_amount = end_pos[0]-start_pos[0]
	
	if right_amount > 0:
		lr_value = ">"
	else:
		lr_value = "<"
	if down_amount > 0:
		ud_value = "v"
	else:
		ud_value = "^"
	
	# Compute permutations of direcional motions.
	inputs = find_permutations(abs(right_amount), abs(down_amount), lr_value, ud_value)
	 		
	# Handle missing tiles.
	ok = []
	for inp in inputs:
		pos = start_pos
		ok_local = True
		
		for char in inp:
			if char == "^":
				pos = pos[0]-1, pos[1]
			elif char == "v":
				pos = pos[0]+1, pos[1]
			elif char == ">":
				pos = pos[0], pos[1]+1
			else:
				pos = pos[0], pos[1]-1
			
			if pos == banned_tile:
				ok_local = False
				break
		
		ok.append(ok_local)
	inputs = [inputs[i] for i in range(len(inputs)) if ok[i]]
	
	# Add A press.
	return [inp + "A" for inp in inputs]

# Compute the minimum number of presses to get the best among inputs in inputs_list,
# with num_layers robots, the first of which using a numeric keypad if is_numeric.
cache = {}
def compute_counter_keypad(inputs_list, num_layers, is_numeric):
	# Base case.
	if num_layers == 0:
		return len(inputs_list[0])
	
	if is_numeric:
		keypad = numeric_keypad
		banned_tile = (3,0)
	else:
		keypad = directional_keypad
		banned_tile = (0,0)
		
	best_counter = math.inf
	for inputs in inputs_list:
		# Caching.
		if (inputs, num_layers) in cache:
			counter = cache[(inputs, num_layers)]
		# Recursive step.
		else:
			counter = 0
			start_pos = keypad["A"]
			for inp in inputs:
				end_pos = keypad[inp]
				new_inputs_list = get_directions(start_pos, end_pos, banned_tile)
				start_pos = end_pos
				counter += compute_counter_keypad(new_inputs_list, num_layers-1, False)
			cache[(inputs, num_layers)] = counter
			
		if counter < best_counter:
			best_counter = counter
	return best_counter
	
# Compute the final result.
def compute_result(num_intermediate_robots):
	result = 0
	for code in data:
		result += int(code[:-1]) * compute_counter_keypad([code], num_intermediate_robots+1, True)
	return result

# Print the result.
print("Part 1: " + str(compute_result(2)))


"""Part 2"""
# Print the result.
print("Part 2: " + str(compute_result(25)))
