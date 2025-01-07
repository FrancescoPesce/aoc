"""Parse the input"""
with open("Day24.txt", "r") as f:
	data = f.read()
	data = data.split("\n\n")
	data = data[:-1]

values = data[0].split("\n")
values = [(line[:3], int(line[-1])) for line in values]
gates = data[1].split("\n")
gates = [line.split(" ") for line in gates]
gates = [(line[0], line[1], line[2], line[4]) for line in gates]


"""Part 1"""
# Find the MSB of the output.
max_z = -1
for line in gates:
	if line[-1][0] == 'z':
		value = int(line[-1][1:])
		if value > max_z:
			max_z = value

# Set input registers.
x_regs = []
y_regs = []
for i in range(max_z):
	x_regs.append(values[i][1])
for i in range(max_z,2*max_z):
	y_regs.append(values[i][1])
	
# For each wire, find which wires it depends on directly.
direct_dependencies = {}
for gate in gates:
	input_1 = gate[0]
	op = gate[1]
	input_2 = gate[2]
	output = gate[3]
	
	direct_dependencies[output] = (input_1, input_2, op)
				
# Compute the result in the z wires.
def compute_sum():
	# Set initial values.
	wires = {}
	for i in range(max_z):
		if i < 10:
			wire_x = "x0" + str(i)
			wire_y = "y0" + str(i)
		else:
			wire_x = "x" + str(i)
			wire_y = "y" + str(i)
		wires[wire_x] = x_regs[i]
		wires[wire_y] = y_regs[i]

	# Update wires until convergence.
	done = False
	while not done:
		done = True
		for wire in direct_dependencies:
			value = direct_dependencies[wire]
			input_1, input_2, op = value
			
			# Ignore not ready or already done values.
			if input_1 not in wires or input_2 not in wires or wire in wires:
				continue
			
			done = False
			
			# Compute the value of the wire and store it.
			value_1 = wires[input_1]
			value_2 = wires[input_2]
			
			match op:
				case "OR":
					result = value_1 | value_2
				case "AND":
					result = value_1 & value_2
				case "XOR":
					result = value_1 ^ value_2
				case _:
					assert false
			
			wires[wire] = result
	
	# If the circuit is broken, return -1.
	if len(wires) < len(values) + len(gates):
		return -1

	# Compute the result.
	result = 0
	for i in range(max_z+1):
		if i < 10:
			wire = "z0" + str(i)
		else:
			wire = "z" + str(i)
		result += wires[wire] << i
	return result

# Print the result.
print("Part 1: " + str(compute_sum()))


"""Part 2"""
names = ["fhc", "z06", "hqk", "z35", "qhj", "z11", "ggt", "mwh"]
names.sort()

print("Part 2: " + ",".join(names))
