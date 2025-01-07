from multiprocessing import Pool

#get the input
with open("Day9.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a list of lists of values for each parameter
parameters = [[int(token) for token in line.split(" ")] for line in data]

#define a function that, given a list of values, extrapolates the next one
def extrapolate(values):
	#store a list of all lines of values for this parameter
	triangle = [values]
	
	#down sweep
	current_index = 0
	while True:
		#check if all values are equal
		done = True
		current_line = triangle[current_index]
		value = current_line[0]
		for val in current_line:
			if val != value:
				done = False
				break
		if done:
			break
		#add a new line
		new_line = []
		for i in range(1,len(current_line)):
			new_line.append(current_line[i]-current_line[i-1])
		triangle.append(new_line)
		current_index += 1
	
	#up sweep
	current_index -= 1
	while current_index >= 0:
		current_line = triangle[current_index]
		next_line = triangle[current_index+1]
		current_line.append(current_line[-1]+next_line[-1])
		current_index -= 1
	
	return triangle[0][-1]

"""Part 1"""
#call the extrapolate function on all parameters
with Pool(4) as p:
	results = p.map(extrapolate, parameters)
total = sum(results)

#print the result
print("Part 1: " + str(total))



"""Part 2"""
#reverse the order of the values for each parameter
parameters = [list(reversed(parameter)) for parameter in parameters]

#call the extrapolate function on all parameters
with Pool(4) as p:
	results = p.map(extrapolate, parameters)
total = sum(results)

#print the result
print("Part 2: " + str(total))
