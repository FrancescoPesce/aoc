"""Parsing"""
#file handling
file = open("Day 24.txt", "r")
data = file.read()
file.close()

#commands è una lista di comandi eseguibili da python
commands = []
data = data.splitlines()
for l in data:
    if l[:3] == "inp": commands.append(l[4]+" = "+"inp")
    elif l[:3] == "eql": commands.append("if "+l[4]+" == "+l[6:]+": " \
                                         +l[4]+" = 1\nelse: "+l[4]+" = 0")
    elif l[:3] == "div": commands.append(l[4]+" = int("+l[4]+" / "+l[6:]+")")
    else:
        if l[:3] == "add": comm = " + "
        elif l[:3] == "mul": comm = " * "
        elif l[:3] == "mod": comm = " % "
        commands.append(l[4]+" = "+l[4]+comm+l[6:])
#short_commands è la lista dei comandi in un singolo step, adattati per il
#programma, cost1 e cost2 sono liste dei due parametri che variano tra steps
short_commands = []
for i in range(18):
    if i == 5: short_commands.append(commands[i][:8]+"v1")
    elif i == 15: short_commands.append(commands[i][:8]+"v2")
    elif i == 4: short_commands.append(commands[i][:12]+"v3)")
    else: short_commands.append(commands[i])
cost1 = []
cost2 = []
cost3 = []
for i in range(14):
    cost1.append(int(commands[18*i+5][8:]))
    cost2.append(int(commands[18*i+15][8:]))
    cost3.append(int(commands[18*i+4][12:-1]))


"""Funzioni utili"""
#calcola uno step
def calculate(inp, v1, v2, v3, z0):
    if z0 % 26 + v1 != inp: return int(z0/v3)*26 + (inp+v2)
    else: return int(z0/v3)
#calcola uno step per ogni input, sceglie l'input massimo per ogni risultato
def all_calculate_up(v1, v2, v3, z0):
    states = {}
    for inp in range(1, 10):
        res = calculate(inp, v1, v2, v3, z0)
        states[res] = inp
    return states
#calcola uno step per ogni input, sceglie l'input minimo per ogni risultato
def all_calculate_down(v1, v2, v3, z0):
    states = {}
    for inp in reversed(range(1, 10)):
        res = calculate(inp, v1, v2, v3, z0)
        states[res] = inp
    return states


"""Parte 1"""
z = 0
total = {0: 0}
for step in range(14):
    v1 = cost1[step]
    v2 = cost2[step]
    v3 = cost3[step]
    old_total = total.copy()
    total = {}
    for value in old_total:
        last = all_calculate_up(v1, v2, v3, value)
        for res in last:
            total[res] = old_total[value]*10+last[res]
print(total[0])


"""Parte 2"""
z = 0
total = {0: 0}
for step in range(14):
    v1 = cost1[step]
    v2 = cost2[step]
    v3 = cost3[step]
    old_total = total.copy()
    total = {}
    for value in old_total:
        last = all_calculate_down(v1, v2, v3, value)
        for res in last:
            total[res] = old_total[value]*10+last[res]
print(total[0])







        

                        
