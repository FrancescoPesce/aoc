from modint import chinese_remainder
from math import gcd
from multiprocessing import Pool

#get the input
with open("Day8.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a string of LR directions
LR = data[0][:-1]
len_LR = len(LR)

#get a dictonary of nodes and tuples of their neighbours
data = [line[:-1] for line in data[2:]]
graph = {line[0:3]: (line[7:10], line[12:15]) for line in data}

"""Part 1"""
#main loop
index = 0
steps = 0
curr_node = "AAA"
while curr_node != "ZZZ":
	if LR[index] == "L":
		idx = 0
	else:
		idx = 1

	curr_node = graph[curr_node][idx]
	index = (index + 1) % len_LR
	steps += 1
	
#print the result
print("Part 1: " + str(steps))



"""Part 2"""
#get a list of nodes that end in A
starting_nodes = [node for node in graph if node[2] == "A"]

#get a dictonary of starting nodes and information about loops involving them
#starting nodes are the keys, the values are a triple (node, index, steps) of the first node found twice
loops = {}
#define the multiprocessing function
def get_loop(starting_node):
	visited_states = set()
	
	curr_node = starting_node
	index = 0
	steps = 0
	curr_state = (curr_node, index)
	
	#keep changing state until one is visited twice with the same index in the LR sequence
	while curr_state not in visited_states:
		visited_states.add(curr_state)
		
		if LR[index] == "L":
			idx = 0
		else:
			idx = 1
	
		curr_node = graph[curr_node][idx]
		curr_state = (curr_node, index)
			
		index = (index + 1) % len_LR
		steps += 1
		
	return (curr_state[0], curr_state[1], steps)

with Pool(4) as p:
	values = p.map(get_loop, starting_nodes)
for i,value in enumerate(values):
	loops[starting_nodes[i]] = value


#get dictonaries with starting nodes as keys and as values respectively:
#the number of steps to enter a loop
#the length of a loop in number of steps
#a set of number of steps to reach an end node before the start of a loop
#a set of offsets inside the loop to reach an end node in a loop
loop_starts = {}
loop_lengths = {}
ended_before_loops = {}
ended_in_loops = {}
#define the thread function
def get_loop_data(starting_node):
	loop_node = loops[starting_node][0]
	loop_index = loops[starting_node][1]
	
	ended_before_loop = set()
	ended_in_loop = set()
	
	curr_node = starting_node
	index = 0
	steps = 0
	
	#get information about the first three dictionaries
	while curr_node != loop_node:
		if curr_node[2] == "Z":
			ended_before_loop.add(steps)
			
		if LR[index] == "L":
			idx = 0
		else:
			idx = 1
	
		curr_node = graph[curr_node][idx]
		index = (index + 1) % len_LR
		steps += 1
		
	loop_start = steps
	loop_length = loops[starting_node][2] - steps
	
	loop_starts[starting_node] = loop_start
	loop_lengths[starting_node] = loop_length
	ended_before_loops[starting_node] = ended_before_loop
	
	offset = 0
	while offset < loop_length:
		if curr_node[2] == "Z":
			ended_in_loop.add(offset)
			
		if LR[index] == "L":
			idx = 0
		else:
			idx = 1
	
		curr_node = graph[curr_node][idx]
		index = (index + 1) % len_LR
		offset += 1
	return (loop_start, loop_length, ended_before_loop, ended_in_loop)

with Pool(4) as p:
	values = p.map(get_loop_data, starting_nodes)
for i,value in enumerate(values):
	loop_starts[starting_nodes[i]] = value[0]
	loop_lengths[starting_nodes[i]] = value[1]
	ended_before_loops[starting_nodes[i]] = value[2]
	ended_in_loops[starting_nodes[i]] = value[3]

#define a function to factorize n
def factorization(n):
    factors = []

    def get_factor(n):
        x_fixed = 2
        cycle_size = 2
        x = 2
        factor = 1

        while factor == 1:
            for count in range(cycle_size):
                if factor > 1: break
                x = (x * x + 1) % n
                factor = gcd(x - x_fixed, n)

            cycle_size *= 2
            x_fixed = x

        return factor

    while n > 1:
        next = get_factor(n)
        factors.append(next)
        n //= next

    return factors
    
#define a function that, given a list lst and a list of lists new_lst, modifies lst so that it contains all combinations of elements in lists in new_lst and lst
def to_test(lst, new_lst):
	if len(new_lst) == 0:
		return
	if len(new_lst) == 1:
		old_lst = lst.copy()
		lst.clear()
		for new_elem in new_lst[0]:
			for elem in old_lst:
				try:
					int(elem)
					elem = [elem]
				except:
					elem = elem.copy()
				finally:
					elem.append(new_elem)
				lst.append(elem)
	else:
		to_test(lst, [new_lst[0]])
		to_test(lst, new_lst[1:])

#handle the case where everything finishes before a loop
min_loop_start = min(loop_lengths.values())
for starting_node in starting_nodes:
	for end_offset in ended_in_loops[starting_node]:
		curr_offset = end_offset
		while loop_starts[starting_node] + curr_offset < min_loop_start:
			ended_before_loops[starting_node].add(loop_starts[starting_node] + curr_offset)
			curr_offset += loop_lengths[starting_node]

ended_before_loops_intersection = ended_before_loops[starting_nodes[0]]
for starting_node in starting_nodes:
	ended_before_loops_intersection = ended_before_loops_intersection.intersection(ended_before_loops[starting_node])
	
if ended_before_loops_intersection:
	steps = min(ended_before_loops_intersection)

#handle the more interesting case
else:
	#get a list of lists of possible combinations of end lengths	
	test_cases = list(ended_in_loops[starting_nodes[0]])
	other_ends = []
	for i in range(1, len(starting_nodes)):
		other_ends.append(list(ended_in_loops[starting_nodes[i]]))
	to_test(test_cases, other_ends)
	
	#main loop
	for test_case in test_cases:
		#factorize lengths and apply the chinese remainder method
		modulos_list = []
		remainders_list = []
		modulos = set()
		for i, starting_node in enumerate(starting_nodes):
			factors = factorization(loop_lengths[starting_node])
			#inputs of the chinese remainder method are 1-based
			remainder = loop_starts[starting_node] + test_case[i] + 1
			for factor in factors:
				if factor not in modulos:
					modulos_list.append(factor)
					remainders_list.append(remainder % factor)
					modulos.add(factor)
		steps = chinese_remainder(modulos_list, remainders_list)
		
		#translate the result so that it is valid
		lcm = 1
		for factor in modulos:
			lcm *= factor
		for starting_node in starting_nodes:
			while steps < loop_starts[starting_node] + test_case[i] + 1:
				steps += lcm 
		
		#inputs of the chinese remainder method are 1-based
		steps -= 1

#print the result
print("Part 2: " + str(steps))
