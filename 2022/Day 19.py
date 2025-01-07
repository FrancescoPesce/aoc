import queue
import math
#file handling
file = open("Day 19.txt", "r")
data = file.read()
file.close()

#creazione blueprints: lista di blueprint, ogni blueprint è una lista dei costi dei 4 robot in ordine, ogni costo è una lista di costo in ore, in clay e in ossidiana
data = data.split("\n")
data.pop(-1)
blueprints = []
for line in data:
    blueprints.append([])
    line = line.split(".")
    blueprints[-1].append([int(line[0][34:-4]),0,0])
    blueprints[-1].append([int(line[1][23:-4]),0,0])
    line[2] = line[2].split(" ")
    blueprints[-1].append([int(line[2][5]),int(line[2][8]),0])
    line[3] = line[3].split(" ")
    blueprints[-1].append([int(line[3][5]),0,int(line[3][8])])

#funzione che calcola massimo per singola blueprint
def max_result():
    start = ((1,0,0,0),(0,0,0))
    visited_states = {}
    #visited_states[stato] vale la tupla (numero_di_turni_rimasti_max_incontrato, punteggio_min_stato)
    visited_states[start] = (MAX_TURNS, 0)
    q = queue.SimpleQueue()
    q.put(start)
    record = 0
    while not q.empty():
        current = q.get()
        if visited_states[current][1] + visited_states[current][0]*(visited_states[current][0]-1)//2 > record:
            #costruisco geode
            if current[0][2] > 0:
                needed_turns = max(math.ceil((blueprint[3][0]-current[1][0])/current[0][0]),math.ceil((blueprint[3][2]-current[1][2])/current[0][2]),0)
                if needed_turns < visited_states[current][0]:
                    new = ((current[0][0],current[0][1],current[0][2],current[0][3]+1), \
                           (current[1][0]+(needed_turns+1)*current[0][0]-blueprint[3][0],current[1][1]+(needed_turns+1)*current[0][1],current[1][2]+(needed_turns+1)*current[0][2]-blueprint[3][2]))
                    if new not in visited_states or visited_states[new][0] < visited_states[current][0]-needed_turns-1 or visited_states[new][1] < visited_states[current][1]+visited_states[current][0]-needed_turns-1:
                        visited_states[new] = (visited_states[current][0]-needed_turns-1, visited_states[current][1]+visited_states[current][0]-needed_turns-1)
                        if visited_states[new][1] > record:
                            record = visited_states[new][1]
                        q.put(new)
            #costruisco obsidian
            if current[0][2] < thresholds[2] and current[0][1] > 0:
                needed_turns = max(math.ceil((blueprint[2][0]-current[1][0])/current[0][0]),math.ceil((blueprint[2][1]-current[1][1])/current[0][1]),0)
                if needed_turns < visited_states[current][0]:
                    new = ((current[0][0],current[0][1],current[0][2]+1,current[0][3]), \
                           (current[1][0]+(needed_turns+1)*current[0][0]-blueprint[2][0],current[1][1]+(needed_turns+1)*current[0][1]-blueprint[2][1],current[1][2]+(needed_turns+1)*current[0][2]))
                    if new not in visited_states or visited_states[new][0] < visited_states[current][0]-needed_turns-1 or visited_states[new][1] < visited_states[current][1]:
                        visited_states[new] = (visited_states[current][0]-needed_turns-1, visited_states[current][1])
                        q.put(new)
            #costruisco clay
            if current[0][1] < thresholds[1]:
                needed_turns = max(math.ceil((blueprint[1][0]-current[1][0])/current[0][0]),0)
                if needed_turns < visited_states[current][0]:
                    new = ((current[0][0],current[0][1]+1,current[0][2],current[0][3]), \
                           (current[1][0]+(needed_turns+1)*current[0][0]-blueprint[1][0],current[1][1]+(needed_turns+1)*current[0][1],current[1][2]+(needed_turns+1)*current[0][2]))
                    if new not in visited_states or visited_states[new][0] < visited_states[current][0]-needed_turns-1 or visited_states[new][1] < visited_states[current][1]:
                        visited_states[new] = (visited_states[current][0]-needed_turns-1, visited_states[current][1])
                        q.put(new)
            #costruisco ore
            if current[0][0] < thresholds[0]:
                needed_turns = max(math.ceil((blueprint[0][0]-current[1][0])/current[0][0]),0)
                if needed_turns < visited_states[current][0]:
                    new = ((current[0][0]+1,current[0][1],current[0][2],current[0][3]), \
                           (current[1][0]+(needed_turns+1)*current[0][0]-blueprint[0][0],current[1][1]+(needed_turns+1)*current[0][1],current[1][2]+(needed_turns+1)*current[0][2]))
                    if new not in visited_states or visited_states[new][0] < visited_states[current][0]-needed_turns-1 or visited_states[new][1] < visited_states[current][1]:
                        visited_states[new] = (visited_states[current][0]-needed_turns-1, visited_states[current][1])
                        q.put(new)
            #non costruisco
            if visited_states[current][0] > 1:
                new = (current[0],(current[1][0]+current[0][0],current[1][1]+current[0][1],current[1][2]+current[0][2]))
                if new not in visited_states or visited_states[new][0] < visited_states[current][0]-needed_turns-1 or visited_states[new][1] < visited_states[current][1]:
                    visited_states[new] = (visited_states[current][0]-1, visited_states[current][1])
                    q.put(new)
    return record
    
#calcolo risultato 1
MAX_TURNS = 24
result = 0
for i in range(len(blueprints)):
    thresholds = [0,0,0]
    for j in range(3):
        for k in range(4):
            thresholds[j] = max(thresholds[j], blueprints[i][k][j])
    blueprint = blueprints[i]
    res = max_result()
    result += (i+1)*res

#stampa risultato 1
print("Parte 1: " + str(result))

#calcolo risultato 2
MAX_TURNS = 32
result = 1
for i in range(3):
    thresholds = [0,0,0]
    for j in range(3):
        for k in range(4):
            thresholds[j] = max(thresholds[j], blueprints[i][k][j])
    blueprint = blueprints[i]
    res = max_result()
    result *= res

#stampa risultato 2
print("Parte 2: " + str(result))



