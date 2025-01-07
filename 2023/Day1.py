from multiprocessing import Pool

#get the input
with open("Day1.txt", "r") as f:
	lines = f.readlines()
lines = lines[:-1]

#get a list of all digits
digits = [str(i) for i in range(10)]

#get a list of lists of characters in each line
split_lines = [list(line) for line in lines]

#define a function to get the value from a line
def get_value(split_line):
	for char in split_line:
		if char in digits:
			first_digit = int(char)
			break
	for char in reversed(split_line):
		if char in digits:
			last_digit = int(char)
			break
	return first_digit*10 + last_digit

"""Part 1"""
#main loop
with Pool(4) as p:
	values = p.map(get_value, split_lines)
total = sum(values)
		
#print output
print("Part 1: " + str(total))



"""Part 2"""
#get a dictionary of names of digits and their values
name_digits = {"one":1, "two":2, "three":3, "four":4, "five":5, "six": 6, "seven": 7, "eight": 8, "nine": 9}
generalized_digits = {}
for digit in digits:
	generalized_digits[digit] = int(digit)
for digit in name_digits:
	generalized_digits[digit] = name_digits[digit]
	
#define a function to get the value from a line
def new_get_value(line):
	line_copy = line
	#check each substring from left to right
	for _ in range(len(line)):
		for digit in generalized_digits:
			if line.startswith(digit):
				first_digit = generalized_digits[digit]
		line = line[1:]
	line = line_copy
	for _ in reversed(range(len(line))):
		for digit in generalized_digits:
			if line.endswith(digit):
				last_digit = generalized_digits[digit]
		line = line[:-1]
	return first_digit*10 + last_digit

#main loop
with Pool(4) as p:
	values = p.map(new_get_value, lines)
total = sum(values)
		
#print the result
print("Part 2: " + str(total))
		
