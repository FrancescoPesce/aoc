"""Parse the input"""
with open("Day4.txt", "r") as f:
	data = f.read().splitlines()[:-1]


"""Part 1"""
# Check if "word" starts at index i,j horizontally.
def find_word_h(word, i, j):
	if i >= len(data):
		return False
	for idx, char in enumerate(word):
		if j + idx >= len(data[i]):
			return False
		if data[i][j+idx] != char:
			return False
	return True

# Check if "word" starts at index i,j vertically.	
def find_word_v(word, i, j):
	if j >= len(data[i]):
		return False
	for idx, char in enumerate(word):
		if i + idx >= len(data):
			return False
		if data[i+idx][j] != char:
			return False
	return True

# Check if "word" starts at index i,j diagonally top-left to bottom-right.
def find_word_d1(word, i, j):
	for idx, char in enumerate(word):
		if i + idx >= len(data):
			return False
		if j + idx >= len(data[i]):
			return False
		if data[i+idx][j+idx] != char:
			return False
	return True
	
# Check if "word" starts at index i,j diagonally bottom-left to top-right.
def find_word_d2(word, i, j):
	for idx, char in enumerate(word):
		if i - idx < 0:
			return False
		if j + idx >= len(data[i]):
			return False
		if data[i-idx][j+idx] != char:
			return False
	return True

# Count the number of times "word" starts at index i, j.
def find_word(word, i, j):
	counter = 0
	if find_word_h(word, i, j):
		counter += 1
	if find_word_v(word, i, j):
		counter += 1
	if find_word_d1(word, i, j):
		counter += 1
	if find_word_d2(word, i, j):
		counter += 1
	return counter

# Count word occurrences.
result = 0
for i in range(len(data)):
	for j in range(len(data[i])):
		result += find_word("XMAS", i, j)
		result += find_word("SAMX", i, j)

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Count cross MAS patterns starting at index i,j.
def find_cross_mas(i, j):
	if (find_word_d1("MAS", i, j) or find_word_d1("SAM", i, j)) and \
	   (find_word_d2("MAS", i+2, j) or find_word_d2("SAM", i+2, j)):
	   	return 1
	return 0
	       
# Count pattern occurrences.
result = 0
for i in range(len(data)):
	for j in range(len(data[i])):
		result += find_cross_mas(i, j)

# Print the result.
print("Part 2: " + str(result))
