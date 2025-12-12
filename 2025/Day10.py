from queue import Queue
from scipy.optimize import linprog

""" Parse the input. """
with open("Day10.txt", "r") as f:
 data = f.read().splitlines()[:-1]
data = [[elem[1:-1] for elem in line.split(" ")] for line in data]
target_states = [line[0] for line in data]
buttons = [line[1:-1] for line in data]
joltages = [line[-1] for line in data]
target_states = [int(("".join(["1" if char == "#" else "0" for char in state]))[::-1], 2) for state in target_states]
buttons = [[[int(num) for num in elem.split(",")] for elem in line] for line in buttons]
buttons_bin = [[sum([2 ** num for num in elem]) for elem in line] for line in buttons]
joltages = [[int(num) for num in elem.split(",")] for elem in joltages]



""" Part 1. """
# Perform BFS on the possible states.
# No button can be clicked more than once (guaranteed to be sub-obtimal) and ordering does not matter.
def bfs_1(buttons, target_state):
 num_buttons = len(buttons)
 state = 0
 unclicked_buttons = [i for i in range(num_buttons)]
  
 q = Queue()
 q.put((state, unclicked_buttons))
 while not q.empty():
  state, unclicked_buttons = q.get()
  
  if state == target_state:
   return num_buttons - len(unclicked_buttons)
  
  assert len(unclicked_buttons) > 0
  for button_idx in unclicked_buttons:
   button = buttons[button_idx]
   new_state = state ^ button
   new_unclicked_buttons = [new_button for new_button in unclicked_buttons if new_button != button_idx]
   q.put((new_state, new_unclicked_buttons))

counter = 0
for i in range(len(target_states)):
 counter += bfs_1(buttons_bin[i], target_states[i])

print("Part 1: " + str(counter))



""" Part 2. """
# BFS is unfeasible even in the example.
# The joltages are linear combinations of the buttons, with integer coefficients -> ILP.
def ilp(buttons, target_joltages):
 num_buttons = len(buttons)
 num_lights = len(target_joltages)
 
 A = [[0 for i in range(num_buttons)] for j in range(num_lights)]
 for i, button in enumerate(buttons):
  for j in button:
   A[j][i] = 1 
 b = target_joltages
 c = [1 for i in range(num_buttons)]
 
 x = linprog(c, A_eq=A, b_eq=b, integrality=1)
 assert x.success
 return int(x.fun)
 
counter = 0
for i in range(len(target_states)):
 counter += ilp(buttons[i], joltages[i])

print("Part 2: " + str(counter))
