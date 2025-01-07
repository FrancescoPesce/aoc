"""Parse the input"""
with open("Day13.txt", "r") as f:
	data = f.read().split("\n\n")[:-1]

# Save the data a list of A, B, prize.
for i, group in enumerate(data):
	lines = group.split("\n")
	A = int(lines[0].split("X+")[1].split(",")[0]), int(lines[0].split("Y+")[1])
	B = int(lines[1].split("X+")[1].split(",")[0]), int(lines[1].split("Y+")[1])
	prize = int(lines[2].split("X=")[1].split(",")[0]), int(lines[2].split("Y=")[1])
	data[i] = (A, B, prize)


"""Part 1"""
#a[A1 A2]' + b[B1 B2]' = [P1 P2]'
#[A1 B1][a] = [P1]
#[A2 B2][b] = [P2]
#det = A1*B2 - B1*A2
#[a] = [B2 -B1][P1]
#[b] = [-A2 A1][P2] / det
# Compute the result.
def solve(part_2):
	result = 0
	for group in data:
		A, B, prize = group
		if part_2:
			prize = (prize[0] + 10000000000000, prize[1] + 10000000000000)
			
		# Compute the determinant.
		det = A[0]*B[1] - B[0]*A[1]
		if det == 0:
			# Check if the prize is reachable.
			if prize[1] * A[0] != prize[0] * A[1]:
				continue
			
			if A[0] > 3*B[0]:
				a_presses = prize[0] // A[0]
				b_presses = 0
			else:
				a_presses = 0
				b_presses = prize[0] // B[0]
		else:
			# Compute the number of presses.
			a_presses = B[1]*prize[0] - B[0]*prize[1]
			b_presses = -A[1]*prize[0] + A[0]*prize[1]
			
			if a_presses % det != 0 or b_presses % det != 0:
				continue
			a_presses //= det
			b_presses //= det
			if a_presses < 0 or b_presses < 0:
				continue
			if not part_2 and (a_presses > 100 or b_presses > 100):
				continue
		
		# Update the result.
		result += 3*a_presses + b_presses
	return result

# Print the result.
print("Part 1: " + str(solve(False)))


"""Part 2"""
# Print the result.
print("Part 2: " + str(solve(True)))
