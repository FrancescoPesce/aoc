import numpy as np

#get the input
with open("Day13.txt", "r") as f:
	data = f.read()

#get a list of numpy matrices
data = data.split("\n\n")[:-1]
data = [[line for line in block.split("\n")] for block in data]

#convert each block to a numpy matrix
patterns = [np.matrix([[True if char=="#" else False for char in line] for line in block], dtype=bool) for block in data]

"""Part 1"""
#define a function to find horizontal reflections
def find_reflections(patterns):
	total = 0
	for pattern in patterns:
		n = len(pattern)
		candidates = []
		for i in range(n-1):
			if (pattern[i] == pattern[i+1]).all():
				candidates.append(i)
		for candidate in candidates:
			valid = True
			for i in range(1,min(candidate,n-candidate-2)+1):
				if not (pattern[candidate-i] == pattern[candidate+1+i]).all():
					valid = False
					break
			if valid:
				total += candidate+1
	return total

#count horizontal reflections
total = 100*find_reflections(patterns)
#transpose every matrix
transposed_patterns = [np.matrix.transpose(pattern) for pattern in patterns]
#count vertial reflections
total += find_reflections(transposed_patterns)

#print the results
print("Part 1: " + str(total))



"""Part 2"""
#define a function to find horizontal reflections with the new concept
def new_find_reflections(patterns):
	total = 0
	for pattern in patterns:
		n = pattern.shape[0]
		m = pattern.shape[1]
		candidates = {}
		for i in range(n-1):
			intersection = (pattern[i] == pattern[i+1])
			if intersection.all():
				candidates[i] = False
			if np.count_nonzero(intersection) == m-1:
				candidates[i] = True
		for candidate in candidates:
			valid = True
			changed = candidates[candidate]
			for i in range(1,min(candidate,n-candidate-2)+1):
				intersection = (pattern[candidate-i] == pattern[candidate+1+i])
				if not intersection.all():
					if changed:
						valid = False
						break
					else:
						if np.count_nonzero(intersection) == m-1:
							changed = True
						else:
							valid = False
							break
			if valid and changed:
				total += candidate+1
	return total
	
#count horizontal reflections
total = 100*new_find_reflections(patterns)
#transpose every matrix
transposed_patterns = [np.matrix.transpose(pattern) for pattern in patterns]
#count vertial reflections
total += new_find_reflections(transposed_patterns)

#print the results
print("Part 2: " + str(total))
