"""Parse the input"""
from multiprocessing import Pool
with open("Day22.txt", "r") as f:
	data = f.readlines()
	data = [int(line[:-1]) for line in data[:-1]]


"""Part 1"""
# Define a function to compute the 2000th secret number of each buyer and sum them.
# Also save prices for part 2.
def compute_number_prices(i_range):
	prices = []
	result = 0
	for i in range(i_range[0], i_range[1]):
		number = data[i]
		prices.append([number%10])
		for _ in range(2000):
			# Step 1.
			new_number = number << 6 # 64
			number = number ^ new_number
			number = number & 16777215 # 2^24 remainder
			
			# Step 2.
			new_number = number >> 5 # 32
			number = number ^ new_number
			number = number & 16777215
			
			# Step 3.
			new_number = number << 11 # 2048
			number = number ^ new_number
			number = number & 16777215
			prices[-1].append(number % 10)
		result += number
	return result, prices

# Map computation over processors.
P = 16
step = len(data) // P
min_is = [0]
for i in range(1,P):
	value = min_is[-1] + step
	if i > len(data) % P:
		value += 1
	min_is.append(value)

i_ranges = []
for i in range(P-1):
	i_ranges.append((min_is[i],min_is[i+1]))
i_ranges.append((min_is[-1],len(data)))

with Pool(P) as p:
	results = p.map(compute_number_prices, i_ranges)
result = sum([result[0] for result in results])

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Define a function to find the number of bananas obtainable for each sequence on a subset of vendors.
def get_most_bananas(prices):
	# Compute price changes.
	price_changes = []
	for i, price in enumerate(prices):
		price_changes.append([])
		for j in range(1,len(price)):
			price_changes[-1].append(price[j]-price[j-1])
		prices[i] = price[1:]

	# Iterate over price changes and save the amount of bananas produced by each of them.
	bananas = {}
	for i, price_change in enumerate(price_changes):
		found = set()
		for j in range(3,len(price_change)):
			candidate = tuple(price_changes[i][j-3:j+1])
			if candidate in found:
				continue
			found.add(candidate)
			if candidate not in bananas:
				bananas[candidate] = 0
			bananas[candidate] += prices[i][j]

	return bananas

# Run in parallel.
with Pool(P) as p:
	bananas_list = p.map(get_most_bananas, [result[1] for result in results])

# Merge the results.
bananas = {}
for bananas_dict in bananas_list:
	for candidate in bananas_dict:
		if candidate not in bananas:
			bananas[candidate] = 0
		bananas[candidate] += bananas_dict[candidate]

# Find the most bananas obtainable.
result = 0
for candidate in bananas:
	if bananas[candidate] > result:
		result = bananas[candidate]

# Print the result.
print("Part 2: " + str(result))
