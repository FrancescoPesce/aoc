from copy import deepcopy

#get the input
with open("Day19.txt", "r") as f:
	data = f.read()
	
#get a list of categories
categories = ["x", "m", "a", "s"]
	
#get a dictionary with the name of the workflow as key, and the list of instructions as value, the list is a list of quadruples (category, >/<, amount, workflow)
workflow_data = data.split("\n\n")[0].split("\n")
workflows = {line.split("{")[0]: [(categories.index(instruction.split(":")[0][0]), instruction.split(":")[0][1], int(instruction.split(":")[0][2:]), instruction.split(":")[1]) for instruction in line.split("{")[1].split(",")[:-1]] + [(None, None, None, line.split("{")[1].split(",")[-1][:-1])] for line in workflow_data}

"""Part 1"""
#get a list of quadruples (x, m, a, s)
parts = data.split("\n\n")[1].split("\n")
parts = [[int(rule.split("=")[1]) for rule in line[:-1].split(",")] for line in parts]

#main loop
accepted = []
rejected = []
for part in parts:
	curr_flow = "in"
	while True:
		if curr_flow == "A":
			accepted.append(part)
			break
		if curr_flow == "R":
			rejected.append(part)
			break

		for rule in workflows[curr_flow]:
			if rule[0] == None:
				curr_flow = rule[3]
				break
			if rule[1] == "<":
				if part[rule[0]] < rule[2]:
					curr_flow = rule[3]
					break
			else:
				if part[rule[0]] > rule[2]:
					curr_flow = rule[3]
					break
				
#calculate the result
result = sum(sum(part) for part in accepted)

#print the result
print("Part 1: " + str(result))



"""Part 2"""
#define a function to recursively add a list of rules that lead to acceptance
acceptance_rules = []
def check_acceptance(rules, workflow):
	if workflow == "A":
		acceptance_rules.append(deepcopy(rules))
		return
	if workflow == "R":
		return
	workflow = workflows[workflow]
	new_rules = deepcopy(rules)
	for rule in workflow:
		if rule[0] == None:
			check_acceptance(new_rules, rule[3])
		else:
			future_rules = deepcopy(new_rules)
			if rule[1] == "<":
				future_rules[rule[0]][1] = min(new_rules[rule[0]][1], rule[2]-1)
				if future_rules[rule[0]][1] >= future_rules[rule[0]][0]:
					check_acceptance(future_rules, rule[3])
				new_rules[rule[0]][0] = max(new_rules[rule[0]][0], rule[2])
			else:
				future_rules[rule[0]][0] = max(new_rules[rule[0]][0], rule[2]+1)
				if future_rules[rule[0]][0] <= future_rules[rule[0]][1]:
					check_acceptance(future_rules, rule[3])
				new_rules[rule[0]][1] = min(new_rules[rule[0]][1], rule[2])
				
#apply the algorithm
check_acceptance([[1,4000],[1,4000],[1,4000],[1,4000]], "in")

#calculate the result
result = 0
for rule in acceptance_rules:
	amount = 1
	for i in range(4):
		amount *= rule[i][1]-rule[i][0]+1
	result += amount

#print the result
print("Part 2: " + str(result))
