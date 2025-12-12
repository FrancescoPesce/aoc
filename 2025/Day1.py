""" Parse the input. """
with open("Day1.txt", "r") as f:
	data = f.read().splitlines()[:-1]
rotations = [int(line[1:]) * (-1) ** (line[0] == 'L') for line in data]

angle = 50



""" Part 1. """
counter = 0
for rotation in rotations:
	angle = (angle + rotation) % 100
	if angle == 0:
		counter += 1
print("Part 1: " + str(counter))



""" Part 2. """
angle = 50

counter = 0
for rotation in rotations:
	angle += rotation
	if angle >= 100:
		counter += angle // 100 # overflows
	elif angle <= 0:
		counter += abs(angle) // 100 + 1 # underflows and finishing in 0
		if angle == rotation: # undo the additional count where angle was 0
			counter -= 1
	angle = angle % 100
print("Part 2: " + str(counter))
