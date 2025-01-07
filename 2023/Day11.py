import numpy as np

#get the input
with open("Day11.txt", "r") as f:
	data = f.readlines()
data = data[:-1]
data = [line[:-1] for line in data]

#convert data to a numpy matrix
space = np.matrix([[True if char=="#" else False for char in line] for line in data], dtype=bool)

#define a function that calculates the number of empty rows up to row i at index i
def find_empty(matrix):
	empty = []
	found = 0
	for i in range(len(matrix)):
		if np.sum(matrix[i]) == 0:
			found += 1
		empty.append(found)
	return empty

#create a list that contains the number of empty rows up to i at index i
empty_rows = find_empty(space)
#create a list that contains the number of empty colums up to i at index i
empty_cols = find_empty(np.matrix.transpose(space))

#get a list of coordinates of galaxies
galaxies = []
for coord, value in np.ndenumerate(space):
    if value:
    	galaxies.append(coord)
    	
"""Parts 1 and 2"""
#main loop
total1 = 0
total2 = 0
for galaxy1 in galaxies:
	for galaxy2 in galaxies:
		base_amount = abs(galaxy2[0]-galaxy1[0]) + abs(galaxy2[1]-galaxy1[1])
		empty_space = abs(empty_rows[galaxy2[0]]-empty_rows[galaxy1[0]]) + abs(empty_cols[galaxy2[1]]-empty_cols[galaxy1[1]])
		total1 += base_amount + empty_space
		total2 += base_amount + empty_space*(1000000-1)
total1 = total1//2
total2 = total2//2

#print the results
print("Part 1: " + str(total1))
print("Part 2: " + str(total2))


