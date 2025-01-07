"""Parsing"""
file = open("Day 2.txt", "r")
data = file.read()
file.close()
#divisione elementi input in commands, lista di liste ["direzione", val]
commands = data.splitlines()
for i in range(len(commands)):
    commands[i] = commands[i].split(" ")
    commands[i][1] = int(commands[i][1])



"""Parte 1"""
position = [0,0] #[horizontal, depth]
for command in commands:
    if command[0] == "forward":
        position[0] += command[1]
    elif command[0] == "back":
        position[0] -= command[1]
    elif command[0] == "down":
        position[1] += command[1]
    elif command[0] == "up":
        position[1] -= command[1]
    else:
        print("Errore nel Parsing")
print(position[0]*position[1])



"""Parte 2"""
position = [0,0,0] #[horizontal, depth, aim]
for command in commands:
    if command[0] == "forward":
        position[0] += command[1]
        position[1] += command[1]*position[2]
    elif command[0] == "back":
        pass
    elif command[0] == "down":
        position[2] += command[1]
    elif command[0] == "up":
        position[2] -= command[1]
    else:
        print("Errore nel Parsing")
print(position[0]*position[1])



