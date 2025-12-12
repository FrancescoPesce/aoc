""" Parse the input. """
with open("Day3.txt", "r") as f:
	data = f.read().splitlines()[:-1]
banks = [[int(jolt) for jolt in bank] for bank in data]



""" Helper functions. """
def find_max_jolt(bank, start_range, end_range):
	value = 0
	idx = -1
	for i in range(start_range, end_range):
		if bank[i] > value:
			value = bank[i]
			idx = i
			if value == 9:
				return (value, idx)
	return value, idx

def find_max_jolts(bank, num_batteries):
	prev_idx = -1
	counter = 0
	for i in range(num_batteries):
		(value, prev_idx) = find_max_jolt(bank, prev_idx+1, len(bank)-num_batteries+i+1)
		counter = counter * 10 + value
	return counter

def compute_result(num_batteries):
	counter = 0
	for bank in banks:
		counter += find_max_jolts(bank, num_batteries)
	return counter



""" Part 1. """
print("Part 1: " + str(compute_result(2)))



""" Part 2. """
print("Part 2: " + str(compute_result(12)))
