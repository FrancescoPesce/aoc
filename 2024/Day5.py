"""Parse the input"""
with open("Day5.txt", "r") as f:
	data = f.read()

data = data.split("\n\n")
rules = data[0]
updates = data[1]
rules = [[int(num) for num in line.split("|")] for line in rules.split("\n")]
updates = [[int(num) for num in line.split(",")] for line in updates.split("\n")]


"""Part 1"""
# Save the rules as an incidence list.
incidences = {}
for rule in rules:
	elem1 = rule[0]
	elem2 = rule[1]
	if elem1 in incidences:
		incidences[elem1].add(elem2)
	else:
		incidences[elem1] = set([elem2])

# Check which updates are ordered correctly.
correct = []
incorrect = []
for update in updates:
	valid = True
	for i in range(1, len(update)):
		for j in range(i):
			if update[i] in incidences and update[j] in incidences[update[i]]:
				valid = False
				break
		if not valid:
			break
	if valid:
		correct.append(update)
	else:
		incorrect.append(update)

# Compute the result.
result = 0
for update in correct:
	result += update[len(update)//2]

# Print the result.
print("Part 1: " + str(result))


"""Part 2"""
# Reorder the incorrect updates.
for idx, update in enumerate(incorrect):
	reordered_update = []
	remaining_nodes = update.copy()
	for i in range(len(update)):
		for candidate in remaining_nodes:
			valid = True
			for node in update:
				if node in reordered_update:
					continue
				if node in incidences and candidate in incidences[node]:
					valid = False
					break
			if valid:
				reordered_update.append(candidate)
				remaining_nodes.remove(candidate)
				break
	incorrect[idx] = reordered_update

# Compute the result.
result = 0
for update in incorrect:
	result += update[len(update)//2]

# Print the result.
print("Part 2: " + str(result))
