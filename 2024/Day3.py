"""Parse the input"""
with open("Day3.txt", "r") as f:
	data = f.read()[:-1]


"""Part 1"""
# Get the occurrences.
import re 
pattern = r"mul\((\d{1,3}),(\d{1,3})\)"
muls = re.findall(pattern, data)

# Perform the multiplications.
result = 0
for mul in muls:
	result += int(mul[0]) * int(mul[1])

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
digits = [str(i) for i in range(10)]
# Define a function to find a number starting at start_idx.
# It returns the number and the index after its end.
def get_number(start_idx):
	number = 0
	idx = start_idx
	while idx < len(data) and data[idx] in digits:
		number = number * 10 + int(data[idx])
		idx += 1
	return (number, idx)

# Compute the result.
active = True
result = 0
for start_idx in range(len(data)):
	if start_idx >= len(data)-4 or data[start_idx:start_idx+4] == "do()":
		active = True
		continue
	if start_idx >= len(data)-7 or data[start_idx:start_idx+7] == "don't()":
		active = False
		continue
	if not active or not data[start_idx:start_idx+4] == "mul(":
		continue
	number1, end_number1_idx = get_number(start_idx+4)
	if not (end_number1_idx > start_idx+4 and end_number1_idx < start_idx+8):
		continue
	if end_number1_idx >= len(data) or data[end_number1_idx] != ",":
		continue
	number2, end_number2_idx = get_number(end_number1_idx+1)
	if not(end_number2_idx > end_number1_idx+1 and end_number2_idx < end_number1_idx+5):
		continue
	if end_number2_idx < len(data) and data[end_number2_idx] == ")":
		result += number1 * number2

# Print the result.
print("Part 2: " + str(result))
		
