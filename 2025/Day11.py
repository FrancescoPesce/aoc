""" Parse the input. """
with open("Day11.txt", "r") as f:
	data = f.read().splitlines()[:-1]
data = [line.split(":") for line in data]
edges = {line[0]: line[1].split(" ")[1:] for line in data}



""" Part 1. """
def count_paths(start, end):
	if start == end:
		return 1

	neighs = edges[start]
	counter = 0
	for neigh in neighs:
		counter += count_paths(neigh, end)
	return counter

print("Part 1: " + str(count_paths("you", "out")))



""" Part 2. """
cache = {}
def count_paths_filter(start, end, found_fft=False, found_dac=False):
	if start == "fft":
		found_fft = True
	elif start == "dac":
		found_dac = True
	state = (start, found_fft, found_dac)
	if state in cache:
		return cache[state]
	if start == end:
		if found_fft and found_dac:
			return 1
		else:
			return 0

	neighs = edges[start]
	counter = 0
	for neigh in neighs:
		counter += count_paths_filter(neigh, end, found_fft, found_dac)
	cache[state] = counter
	return counter

print("Part 2: " + str(count_paths_filter("svr", "out")))
