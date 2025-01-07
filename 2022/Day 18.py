import queue
#file handling
file = open("Day 18.txt", "r")
data = file.read()
file.close()

#creazione dict con lista cubi (value completamente inutile)
data = data.split("\n")
data.pop(-1)
cubes = {}
for line in data:
    exec("temp = (" + line + ")")
    cubes[temp] = True

#calcolo superficie
surface = 0
for cube in cubes:
    if (cube[0]-1,cube[1],cube[2]) not in cubes:
        surface += 1
    if (cube[0]+1,cube[1],cube[2]) not in cubes:
        surface += 1
    if (cube[0],cube[1]-1,cube[2]) not in cubes:
        surface += 1
    if (cube[0],cube[1]+1,cube[2]) not in cubes:
        surface += 1
    if (cube[0],cube[1],cube[2]-1) not in cubes:
        surface += 1
    if (cube[0],cube[1],cube[2]+1) not in cubes:
        surface += 1

#stampa risultato 1
print("Parte 1: " + str(surface))

#calcolo massime coordinate (minime 0)
max_dim = 0
for line in data:
    exec("temp = (" + line + ")")
    if max(temp[0], temp[1], temp[2]) > max_dim:
        max_dim = max(temp[0], temp[1], temp[2])

#BFS per verificare lati raggiungibili
surface = 0
start = (0, 0, 0)
visited = {}
recent = queue.SimpleQueue()
visited[start] = 0
recent.put(start)
while not recent.empty():
    current = recent.get()
    #calcolo neighbours
    neighbours = []
    if current[0] >= 0:
        if (current[0]-1, current[1], current[2]) in cubes:
            surface += 1
        else:
            neighbours.append((current[0]-1,current[1],current[2]))
    if current[0] <= max_dim:
        if (current[0]+1, current[1], current[2]) in cubes:
            surface += 1
        else:
            neighbours.append((current[0]+1,current[1],current[2]))
    if current[1] >= 0:
        if (current[0], current[1]-1, current[2]) in cubes:
            surface += 1
        else:
            neighbours.append((current[0],current[1]-1,current[2]))
    if current[1] <= max_dim:
        if (current[0], current[1]+1, current[2]) in cubes:
            surface += 1
        else:
            neighbours.append((current[0],current[1]+1,current[2]))
    if current[2] >= 0:
        if (current[0], current[1], current[2]-1) in cubes:
            surface += 1
        else:
            neighbours.append((current[0],current[1],current[2]-1))
    if current[2] <= max_dim:
        if (current[0], current[1], current[2]+1) in cubes:
            surface += 1
        else:
            neighbours.append((current[0],current[1],current[2]+1))
    for side in neighbours:
        if side not in visited:
            visited[side] = visited[current] + 1
            recent.put(side)

#stampa risultato 2
print("Parte 2: " + str(surface))




        
