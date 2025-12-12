import math

""" Parse the input. """
with open("Day2.txt", "r") as f:
	data = f.read().splitlines()[0]
data = data.split(",")
data = [entry.split("-") for entry in data]
ranges = [(int(entry[0]), int(entry[1])) for entry in data]



""" Part 1. """
counter = 0
for id_range in ranges:
	start_range, end_range = id_range
	start_num_char_split = math.ceil(len(str(start_range)) / 2)
	end_num_char_split = len(str(end_range)) // 2
	for num_characters in range(start_num_char_split, end_num_char_split+1):
		first_number = 10 ** (num_characters-1)
		last_number = 10**num_characters - 1
		for number in range(first_number, last_number+1):
			value = int(str(number)+str(number))
			if value >= start_range and value <= end_range:
				counter += value

print("Part 1: " + str(counter))



""" Part 2. """
counter = 0
found_ids = set()
for id_range in ranges:
	start_range, end_range = id_range
	start_num_characters = len(str(start_range))
	end_num_characters = len(str(end_range))
	
	for repetitions in range(2, end_num_characters+1):
		start_num_char_split = math.ceil(len(str(start_range)) / repetitions)
		end_num_char_split = len(str(end_range)) // repetitions
		for num_characters in range(start_num_char_split, end_num_char_split+1):
			first_number = 10 ** (start_num_char_split-1)
			last_number = 10**end_num_char_split - 1
			for number in range(first_number, last_number+1):
				value = ""
				for _ in range(repetitions):
					value += str(number)
				value = int(value)
				if value >= start_range and value <= end_range:
					if value not in found_ids:
						counter += value
						found_ids.add(value)

print("Part 2: " + str(counter))
