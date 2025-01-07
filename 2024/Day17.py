"""Parse the input"""
with open("Day17.txt", "r") as f:
	data = f.readlines()[:-1]
	data = [line[:-1] for line in data]

registers = [int(data[i].split(" ")[-1]) for i in range(3)]
program = [int(char) for char in data[4].split(" ")[-1].split(",")]
operands = [0, 1, 2, 3, registers[0], registers[1], registers[2], None]
original_operands = operands.copy()


"""Part 1"""
# Run the program.
# Warning: the puzzle does not state what happens if the program reads a valid opcode, 
# but there is no operand after it.
def run(program, operands):
	outputs = []
	pc = 0
	while pc < len(program):
		instr = program[pc]
		op = program[pc+1]
		combo_op = operands[op]
		
		match instr:
			case 0:
				operands[4] = operands[4] >> combo_op
			case 1:
				operands[5] = operands[5] ^ op
			case 2:
				operands[5] = combo_op % 8
			case 3:
				if operands[4] != 0:
					pc = op - 2
			case 4:
				operands[5] = operands[5] ^ operands[6]
			case 5:
				outputs.append(combo_op % 8)
			case 6:
				operands[5] = operands[4] >> combo_op
			case 7:
				operands[6] = operands[4] >> combo_op
			case _:
				assert false
		
		pc += 2
	return outputs
	
# Get the result.
result = ",".join([str(v) for v in run(program, operands)])
	
# Print the result.
print("Part 1: " + result)


"""Part 2"""
# This is the input program, each iteration produces one output.
# The i-th output from the end (for the last output, i=1) depends on the 3*i most significant bits of A.
"""
while A != 0:
	B = A % 8
	B = B xor 2
	C = A // (2^B)
	B = B xor C
	A = A // 8
	B = B xor 7
	print B % 8
"""

# Compute the best result, iteratively choosing the next MSB of A based on the lowest
# that produces the correct new output.
num_outputs = len(program)
base_A = 0
for num_output in reversed(range(num_outputs)):
	for j in range(8):
		if num_output == num_outputs-1 and j == 0:
			continue
		A = (1 << (num_output*3)) * j + base_A
		operands = original_operands.copy()
		operands[4] = A
		outputs = run(program, operands)
		if outputs[num_output] == program[num_output]:
			base_A = A
			break
	
# Print the result.
print("Part 2: " + str(A))
