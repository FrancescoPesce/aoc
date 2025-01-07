from collections import deque
#get the input
with open("Day20.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a dictionary with module names as keys and couples of module type and a list of connections as values
modules = {line.split(" ->")[0][1:]: (line.split(" ->")[0][0],[elem[1:] for elem in line[:-1].split(" ->")[1].split(",")]) for line in data}
modules["broadcaster"] = ("b", modules["roadcaster"][1].copy())
modules.pop("roadcaster", None)

#add dummy modules for all unused right hand sides
for module in modules.copy():
	for other_module in modules[module][1]:
		if other_module not in modules:
			modules[other_module] = (None, [])
	
#define a function to reset the state of all modules
ff_states = {}
con_states = {}	
def reset_states():
	global ff_states
	global con_states	
	#get a dictionary of states of flip flop modules
	ff_states = {module: 0 for module in modules if modules[module][0] == "%"}

	#get a dictionary of states of each conjuction module
	con_states = {module: {} for module in modules if modules[module][0] == "&"}
	for module in modules:
		for other_module in modules[module][1]:
			if other_module in con_states:
				con_states[other_module][module] = 0
			
#define a function to handle one button press
def handle_button_press():
	found = False
	queue = deque()
	queue.append(("button", "broadcaster", 0))
	while len(queue) != 0:
		curr_action = queue.popleft()
		prev_module = curr_action[0]
		curr_module = curr_action[1]
		curr_pulse = curr_action[2]
		pulse_count[curr_pulse] += 1
		
		if curr_module == "rx" and curr_pulse == 0:
			found = True
		
		match modules[curr_module][0]:
			case "%":
				if curr_pulse == 0:
					ff_states[curr_module] = 1-ff_states[curr_module]
					for next_module in modules[curr_module][1]:
						queue.append((curr_module, next_module, ff_states[curr_module]))
			case "&":
				con_states[curr_module][prev_module] = curr_pulse
				if 0 in con_states[curr_module].values():
					next_pulse = 1
				else:
					next_pulse = 0
				for next_module in modules[curr_module][1]:
					queue.append((curr_module, next_module, next_pulse))
			case "b":
				for next_module in modules[curr_module][1]:
					queue.append((curr_module, next_module, curr_pulse))
	return found
				
"""Part 1"""				
#main loop
reset_states()
pulse_count = [0, 0]
for _ in range(1000):
	handle_button_press()

#print the result
print("Part 1: " + str(pulse_count[0]*pulse_count[1]))



"""Part 2"""
#main loop
reset_states()
counter = 0
while True:
	counter += 1
	if handle_button_press():
		break

#print the result
print("Part 2: " + str(counter))
