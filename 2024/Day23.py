"""Parse the input"""
with open("Day23.txt", "r") as f:
	data = f.readlines()[:-1]
	data = [[line[0:2], line[3:5]] for line in data]

# Save connections in a dictionary.
neighs = {}
for connection in data:
	n1, n2 = connection
	if n1 in neighs:
		neighs[n1].append(n2)
	else:
		neighs[n1] = [n2]
	if n2 in neighs:
		neighs[n2].append(n1)
	else:
		neighs[n2] = [n1]


"""Part 1"""
# Find sets of 3 connected computers, with one name starting with "t".
found = set()
for n1 in neighs:
	if n1[0] != 't':
		continue
	
	for n2 in neighs[n1]:
		for n3 in neighs[n2]:
			if n3 not in neighs[n1]:
				continue
			names = [n1,n2,n3]
			names.sort()
			names = tuple(names)
			if names not in found:
				found.add(names)

# Print the result.
print("Part 1: " + str(len(found)))


"""Part 2"""
# Find the maximum clique.
cliques = [[key] for key in neighs.keys()]
size = 0
found = True
while found:
	size += 1
	found = False
	new_cliques = []
	
	# Try to grow each clique.
	for clique in cliques:
		n1 = clique[0]
		for candidate in neighs[n1]:
			ok = True
			if candidate in clique:
				continue
			for n2 in clique[1:]:
				if candidate not in neighs[n2]:
					ok = False
					break
			if ok:
				new_clique = clique + [candidate]
				new_clique.sort()
				if new_clique not in new_cliques:
					new_cliques.append(new_clique)
				found = True
				break
	if found:
		cliques = new_cliques

# Print the result.
print("Part 2: " + ",".join(cliques[0]))
