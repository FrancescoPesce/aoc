from math import inf

#get the input
with open("Day5.txt", "r") as f:
    data = f.read()
data = data.split("\n\n")

#get a list of maps: each element is a list of triples
maps = data[1:-1]
maps = [[[int(num) for num in line.split(" ")] for line in group.split("\n")[1:]] for group in maps]

"""Part 1"""
#get a list of seeds
seeds = [int(value) for value in data[0].split(":")[1].split(" ") if value != ""]
seeds_copy = seeds.copy()
#main loop
for group in maps:
	for i, seed in enumerate(seeds):
		for line in group:
			if line[1] <= seed and line[1]+line[2] > seed:
				seeds[i] = line[0]+(seed-line[1])
				break
				
#print the result
print("Part 1: " + str(min(seeds)))



"""Part 2"""
#get the new list of seeds: tuples of starting address and length
new_seeds = []
seeds = seeds_copy
for i in range(len(seeds)):
	if i % 2 == 0:
		new_seeds.append((seeds[i],seeds[i+1]))
					
#main loop
for group in maps:
	old_seeds = new_seeds.copy()
	
	#split seed ranges
	new_seeds = []
	for seed in old_seeds:
		found = False
		for line in group:
			#start of the seed range inside the map range
			if line[1] <= seed[0] and line[1]+line[2] > seed[0]:
				#end of the seed range inside the map range
				if line[1] <= seed[0]+seed[1]-1 and line[1]+line[2] > seed[0]+seed[1]-1:
					new_seeds.append(seed)
					found = True
					break
				#end of the seed range outside the map range
				else:
					seed1 = (seed[0], line[1]+line[2]-seed[0])
					seed2 = (line[1]+line[2], 2*seed[0]+seed[1]-line[2]-line[1])
					new_seeds.append(seed1)
					new_seeds.append(seed2)
					found = True
					break
			#start of the seed range outside the map range
			else:
				#end of the seed range inside the map range
				if line[1] <= seed[0]+seed[1]-1 and line[1]+line[2] > seed[0]+seed[1]-1:
					seed1 = (seed[0], line[1]-seed[0])
					seed2 = (line[1], seed[0]+seed[1]-line[1])
					new_seeds.append(seed1)
					new_seeds.append(seed2)
					found = True
					break
		if not found:
			new_seeds.append(seed)
			
	#apply mapping
	for i, seed in enumerate(new_seeds):
		for line in group:
			if line[1] <= seed[0] and line[1]+line[2] > seed[0]:
				new_seeds[i] = (line[0]+(seed[0]-line[1]), seed[1])
				break
					
#get the minimum
result = inf
for seed in new_seeds:
	if seed[0] < result:
		result = seed[0]
					
#print the result
print("Part 2: " + str(result))
