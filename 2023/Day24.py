import numpy as np

#get the input
with open("Day24.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a list of tuples of triples position, velocity
hailstones = [tuple([tuple([int(num) for num in half.split(",")]) for half in line.split("@")]) for line in data]
tol = 0.00001

"""Part 1"""
min_pos = 200000000000000
max_pos = 400000000000000

#define a function to check if two hailstones collide in a valid point
def collide(hail1, hail2):
	m1 = hail1[1][1]/hail1[1][0]
	q1 = hail1[0][1] - m1*hail1[0][0]
	m2 = hail2[1][1]/hail2[1][0]
	q2 = hail2[0][1] - m2*hail2[0][0]
	
	if abs(m1 - m2) < tol:
		return abs(q1 - q2) < tol
	
	x = (q1 - q2)/(m2 - m1)
	y = m1*x + q1
	
	if x < min_pos-tol or x > max_pos+tol or y < min_pos-tol or y > max_pos+tol:
		return False
	
	t1 = (x - hail1[0][0])/hail1[1][0]
	t2 = (x - hail2[0][0])/hail2[1][0]
	
	return t1 > -tol and t2 > -tol
	
#main loop
total = 0
for idx1, hail1 in enumerate(hailstones):
	for idx2, hail2 in enumerate(hailstones):
		if idx1 < idx2:
			if collide(hail1, hail2):
				total += 1

#print the result
print("Part 1: " + str(total))



"""Part 2"""
#main loop, over all possible starting velocities
done = False
max_vx = 0
while not done:
	for vx in [-max_vx, max_vx]:
		for vy in range(-max_vx, max_vx+1):
			for vz in range(-max_vx, max_vx+1):
				found = False
				for idx1, hail1 in enumerate(hailstones):
					for idx2 in range(idx1+1, len(hailstones)):
						hail2 = hailstones[idx2]
						A = np.array([[1, 0, 0, vx-hail1[1][0], 0],[0, 1, 0, vy-hail1[1][1], 0],[0, 0, 1, vz-hail1[1][2], 0],[1, 0, 0, 0, vx-hail2[1][0]],[0, 1, 0, 0, vy-hail2[1][1]]])
						if abs(np.linalg.det(A)) > tol:
							found = True
							break
					if found:
						break
				b = np.array([hail1[0][0],hail1[0][1],hail1[0][2],hail2[0][0],hail2[0][1]])
				x = np.linalg.solve(A, b)
				done = True
				for hailstone in hailstones:					
					if vx == hailstone[1][0]:
						if x[0] != hailstone[0][0]:
							done = False
							break
						if vy == hailstone[1][1]:
							if x[1] != hailstone[0][1]:
								done = False
								break
							if vz == hailstone[1][1]:
								if x[2] != hailstone[0][2]:
									done = False
									break
								continue
						else:
							t = (x[1] - hailstone[0][1])/(hailstone[1][1] - vy)
					else:
						t = (x[0] - hailstone[0][0])/(hailstone[1][0] - vx)
					if abs(t - int(t)) > tol or t < -tol:
						done = False
						break
					if abs((x[1] + vy*t) - (hailstone[0][1] + hailstone[1][1]*t)) > tol or abs((x[2] + vz*t) - (hailstone[0][2] + hailstone[1][2]*t)) > tol:
						done = False
						break
				if done:
					break
			if done:
				break
		if done:
			break
	max_vx += 1
	
#print the result
print("Part 2: " + str(int(x[0]+x[1]+x[2])))
