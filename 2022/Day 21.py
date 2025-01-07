import math
#file handling
file = open("Day 21.txt", "r")
data = file.read()
file.close()

#creazione monkeys: dizionario con chiave nome scimmia e con valore:
#il suo numero, None, None, None se numero puro
#None, le due scimmie da cui dipende in ordine e l'operazione altrimenti, None verrà sostituito da risultato
#old_monkeys è una copia di monkeys per la parte 2
data = data.split("\n")
data.pop(-1)
monkeys = {}
old_monkeys = {}
for line in data:
    line = line.split(":")
    line[1] = line[1].split(" ")
    if len(line[1]) == 2:
        monkeys[line[0]] = [int(line[1][1]), None, None, None]
        old_monkeys[line[0]] = [int(line[1][1]), None, None, None]
    else:
        monkeys[line[0]] = [None, line[1][1], line[1][3], line[1][2]]
        old_monkeys[line[0]] = [None, line[1][1], line[1][3], line[1][2]]

#calcolo numeri
while monkeys["root"][0] == None:
    for monkey in monkeys:
        if monkeys[monkey][0] == None:
            if monkeys[monkeys[monkey][1]][0] != None and monkeys[monkeys[monkey][2]][0] != None:
                exec("monkeys[monkey][0] = int(monkeys[monkeys[monkey][1]][0] " + monkeys[monkey][3] + " monkeys[monkeys[monkey][2]][0])")

#stampa risultato 1
print("Parte 1: " + str(monkeys["root"][0]))

#calcolo valori certi
monkeys = old_monkeys
monkeys["humn"] = [None, None, None, None]
modified = True
while modified:
    modified = False
    for monkey in monkeys:
        if monkeys[monkey][0] == None and monkey != "humn":
            if monkeys[monkeys[monkey][1]][0] != None and monkeys[monkeys[monkey][2]][0] != None:
                modified = True
                exec("monkeys[monkey][0] = int(monkeys[monkeys[monkey][1]][0] " + monkeys[monkey][3] + " monkeys[monkeys[monkey][2]][0])")

#reverse engineering
if monkeys[monkeys["root"][1]][0] != None:
    monkeys[monkeys["root"][2]][0] = monkeys[monkeys["root"][1]][0]
else:
    monkeys[monkeys["root"][1]][0] = monkeys[monkeys["root"][2]][0]
monkeys["root"][0] = True
while monkeys["humn"][0] == None:
    for monkey in monkeys:
        if monkeys[monkey][0] != None and monkeys[monkey][1] != None and \
            ((monkeys[monkeys[monkey][1]][0] != None and monkeys[monkeys[monkey][2]][0] == None) or \
             (monkeys[monkeys[monkey][1]][0] == None and monkeys[monkeys[monkey][2]][0] != None)):
            if monkeys[monkey][3] == "+":
                if monkeys[monkeys[monkey][1]][0] == None:
                    monkeys[monkeys[monkey][1]][0] = monkeys[monkey][0] - monkeys[monkeys[monkey][2]][0]
                else:
                    monkeys[monkeys[monkey][2]][0] = monkeys[monkey][0] - monkeys[monkeys[monkey][1]][0]
            elif monkeys[monkey][3] == "-":
                if monkeys[monkeys[monkey][1]][0] == None:
                    monkeys[monkeys[monkey][1]][0] = monkeys[monkey][0] + monkeys[monkeys[monkey][2]][0]
                else:
                    monkeys[monkeys[monkey][2]][0] = monkeys[monkeys[monkey][1]][0] - monkeys[monkey][0]
            elif monkeys[monkey][3] == "*":
                if monkeys[monkeys[monkey][1]][0] == None:
                    monkeys[monkeys[monkey][1]][0] = monkeys[monkey][0] // monkeys[monkeys[monkey][2]][0]
                else:
                    monkeys[monkeys[monkey][2]][0] = monkeys[monkey][0] // monkeys[monkeys[monkey][1]][0]
            elif monkeys[monkey][3] == "/":
                if monkeys[monkeys[monkey][1]][0] == None:
                    monkeys[monkeys[monkey][1]][0] = monkeys[monkey][0] * monkeys[monkeys[monkey][2]][0]
                else:
                    monkeys[monkeys[monkey][2]][0] = monkeys[monkeys[monkey][1]][0] // monkeys[monkey][0]

#stampa risultato 2
print("Parte 2: " + str(monkeys["humn"][0]))
                
                


