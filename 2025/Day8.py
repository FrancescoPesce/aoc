""" Parse the input. """
with open("Day8.txt", "r") as f:
	data = f.read().splitlines()[:-1]
positions = [line.split(",") for line in data]
positions = [tuple([int(pos) for pos in line]) for line in positions]
num_iterations_1 = 1000



""" Shared computation. """
# Compute and sort pair-wise distances.
def sort_order(triple):
	return triple[2]

distances = [] # Square distances to avoid floats.
for i in range(len(positions)):
	for j in range(i+1, len(positions)):
		distance = (positions[i][0]-positions[j][0]) ** 2 + (positions[i][1]-positions[j][1]) ** 2 + (positions[i][2]-positions[j][2]) ** 2
		distances.append((i, j, distance))
distances.sort(key=sort_order)

def connect_signals(num_iterations=-1):
	# Initialize circuit state.
	circuits = {}
	pos_to_circuit = []
	for i, pos in enumerate(positions):
		circuits[i] = set([i])
		pos_to_circuit.append(i)
		
	# Main computation.
	i = 0
	while True:
		pos1_idx, pos2_idx, dist = distances[i]
		circ1_idx = pos_to_circuit[pos1_idx]
		circ2_idx = pos_to_circuit[pos2_idx]
		if circ1_idx != circ2_idx:
			last_connection = (pos1_idx, pos2_idx)
			circ1 = circuits[circ1_idx]
			circ2 = circuits[circ2_idx]
			new_circ = circ1 | circ2
			circuits.pop(circ2_idx)
			circuits[circ1_idx] = new_circ
			
			for idx in circ2:
				pos_to_circuit[idx] = circ1_idx
		
		i += 1
		if i == num_iterations:
			return circuits, last_connection
		
		if num_iterations == -1 and len(circuits.keys()) == 1:
			return circuits, last_connection



""" Part 1. """
circuits, _ = connect_signals(num_iterations_1)

circuit_sizes = []
for circ in circuits:
	circuit_sizes.append(len(circuits[circ]))
circuit_sizes.sort()
result = circuit_sizes[-1] * circuit_sizes[-2] * circuit_sizes[-3]

print("Part 1: " + str(result))



""" Part 2. """
_, last_connection = connect_signals()
pos1 = positions[last_connection[0]]
pos2 = positions[last_connection[1]]
result = pos1[0] * pos2[0]

print("Part 2: " + str(result))
