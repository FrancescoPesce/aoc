from multiprocessing import Pool

#get the input
with open("Day15.txt", "r") as f:
    data = f.read()
data = data[:-2]

#get a list of steps
steps = data.split(",")

#define a function to calculate the value of a step
def get_value(step):
    counter = 0
    for char in step:
        counter = ((counter + ord(char))*17) % 256
    return counter

"""Part 1"""
#main loop
with Pool(4) as p:
    results = p.map(get_value, steps)
total = sum(results)

#print the result
print("Part 1: " + str(total))



"""Part 2"""
boxes = [[] for _ in range(256)]

#main loop
for index, step in enumerate(steps):
	if step[-1] == "-":
		string = step[:-1]
		hash_value = get_value(string)
		box = boxes[hash_value]
		remove_idx = len(box)
		for idx, item in enumerate(box):
			if item[0] == string:
				remove_idx = idx
				break
		if remove_idx != len(box):
			box.pop(remove_idx)
	else:
		string = step[:-2]
		hash_value = get_value(string)
		lens = int(step[-1])
		box = boxes[hash_value]
		insert_idx = len(box)
		for idx, item in enumerate(box):
			if item[0] == string:
				insert_idx = idx
				break
		if insert_idx != len(box):
			box[insert_idx] = (string,lens)
		else:
			box.append((string,lens))
			
#calculate the total
total = 0
for index, box in enumerate(boxes):
	for idx, item in enumerate(box):
		total += (index+1)*(idx+1)*item[1]
			
#print the result
print("Part 2: " + str(total))
