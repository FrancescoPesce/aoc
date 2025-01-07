"""Parsing"""
#file handling
file = open("Day 10.txt", "r")
data = file.read()
file.close()

#creazione lista comandi
commands = data.split("\n")
commands.pop(-1)
for i in range(len(commands)):
    commands[i] = commands[i].split(" ")
    if len(commands[i]) == 2:
        commands[i][1] = int(commands[i][1])

#esecuzione comandi
x = 1
result = 0
i = 0
summing = False
acc = 0
for cycle in range(1, 221):
    if cycle % 40 == 20:
        result += x*cycle
    if summing:
        summing = False
        x += acc
        i += 1
    elif i >= len(commands):
        pass
    elif commands[i][0] == "noop":
        i += 1
    elif commands[i][0] == "addx":
        summing = True
        acc = commands[i][1]

#stampa risultato 1
print("Parte 1: " + str(result))

#esecuzione comandi e aggiornamento schermo
screen = ""
x = 1
summing = False
acc = 0
cycle = 1
i = 0
while i < len(commands):
    if (cycle-1)%40 >= x-1 and (cycle-1)%40 <= x+1:
        screen += "#"
    else:
        screen += "."
    if summing:
        summing = False
        x += acc
        i += 1
    elif commands[i][0] == "noop":
        i += 1
    elif commands[i][0] == "addx":
        summing = True
        acc = commands[i][1]
    cycle += 1

#stampa risultato 2
for i in range(6):
    print(screen[i*40:(i+1)*40])















            
