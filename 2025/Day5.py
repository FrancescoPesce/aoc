""" Parse the input. """
with open("Day5.txt", "r") as f:
	data = f.read().split("\n\n")[0:2]

fresh_ranges = [line.split("-") for line in data[0].split("\n")]
fresh_ranges = [(int(line[0]), int(line[1])) for line in fresh_ranges]
ingredients = [int(line) for line in data[1].split("\n")]



""" Part 1. """
counter = 0
for ingredient in ingredients:
	for fresh_range in fresh_ranges:
		start, end = fresh_range
		if ingredient >= start and ingredient <= end:
			counter += 1
			break
			
print("Part 1: " + str(counter))



""" Part 2. """
# Merge the ranges iteratively.
merged_ranges = []
for fresh_range in fresh_ranges:
	start, end = fresh_range
	found = False
	for i in range(len(merged_ranges)):
		start_merged, end_merged = merged_ranges[i]
		if end < start_merged:
			merged_ranges = merged_ranges[:i] + [fresh_range] + merged_ranges[i:]
			found = True
			break
		if start > end_merged:
			continue
		# The range we are considering starts before i or ends after it
		
		# Find the start of the new range.
		new_start_range = min(start_merged, start)
		
		# Find the end of the new range.
		new_end_range = end
		for j in range(i, len(merged_ranges)):
			new_start_merged, new_end_merged = merged_ranges[j]
			if end >= new_start_merged and end <= new_end_merged:
				new_end_range = new_end_merged
			elif end < new_start_merged:
				j -= 1
				break
				
		merged_ranges = merged_ranges[:i] + [(new_start_range, new_end_range)] + merged_ranges[j+1:]
		
		found = True
		break
		
	if not found:
		merged_ranges.append(fresh_range)

counter = 0
for merged_range in merged_ranges:
	start, end = merged_range
	counter += end - start + 1
print("Part 2: " + str(counter))
