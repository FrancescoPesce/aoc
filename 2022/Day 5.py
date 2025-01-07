"""Parsing"""
#file handling
file = open("Day 5.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split("\n")
data.pop(-1)

#preparazione stacks
data1 = data[:data.index("")-1]
length = len(data1[-1])
num_stacks = (length+1)//4
stacks = []
for i in range(num_stacks):
    stacks.append([])
for line in reversed(data1):
    for i in range(num_stacks):
        if 4*i+1 < len(line) and line[4*i+1] != " ":
            stacks[i].append(line[4*i+1])

#preparazione regole
data2 = data[data.index("")+1:]
rules = []
for line in data2:
    rules.append((int(line[line.index("e")+2:line.index("f")-1]),int(line[line.index("r")+4:line.index("t")-1]),int(line[line.index("t")+2:])))

#backup stacks
old_stacks = []
for stack in stacks:
    old_stacks.append(stack.copy())

#evoluzione stacks
for rule in rules:
    for i in range(rule[0]):
        stacks[rule[2]-1].append(stacks[rule[1]-1].pop(-1))

#calcolo risultato 1
result = ""
for stack in stacks:
    result += stack[-1]

#stampa risultato 1
print("Parte 1: " + str(result))

#evoluzione stacks
stacks = old_stacks
for rule in rules:
        stacks[rule[2]-1] += stacks[rule[1]-1][-rule[0]:]
        stacks[rule[1]-1] = stacks[rule[1]-1][:-rule[0]]

#calcolo risultato 2
result = ""
for stack in stacks:
    result += stack[-1]

#stampa risultato 2
print("Parte 2: " + str(result))



