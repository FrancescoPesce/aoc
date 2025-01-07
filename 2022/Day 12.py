import queue
import math

"""Parsing"""
#file handling
file = open("Day 12.txt", "r")
data = file.read()
file.close()

#crea mappa land
data = data.split("\n")
data.pop(-1)
land = []
for i in range(len(data)):
    land.append([])
    for j in range(len(data[i])):
        if data[i][j] == "E":
            land[-1].append(25)
            end = (i, j)
        elif data[i][j] == "S":
            land[-1].append(0)
            start = (i, j)
        else:
            land[-1].append(ord(data[i][j])-ord('a'))

#BFS
def BFS(start, record):
    seen = {start: 0}
    recent = queue.SimpleQueue()
    recent.put(start)
    current = start
    while seen[current] < record:
        if recent.empty():
            return math.inf
        current = recent.get()
        if current == end:
            return seen[end]
        if current[0] > 0 and land[current[0]-1][current[1]] - land[current[0]][current[1]] <= 1:
            if (current[0]-1, current[1]) not in seen:
                seen[(current[0]-1, current[1])] = seen[current] + 1
                recent.put((current[0]-1, current[1]))
        if current[0] < len(data) - 1 and land[current[0]+1][current[1]] - land[current[0]][current[1]] <= 1: 
            if (current[0]+1, current[1]) not in seen:
                seen[(current[0]+1, current[1])] = seen[current] + 1
                recent.put((current[0]+1, current[1]))
        if current[1] > 0 and land[current[0]][current[1]-1] - land[current[0]][current[1]] <= 1:
            if (current[0], current[1]-1) not in seen:
                seen[(current[0], current[1]-1)] = seen[current] + 1
                recent.put((current[0], current[1]-1))
        if current[1] < len(data[current[0]]) - 1 and land[current[0]][current[1]+1] - land[current[0]][current[1]] <= 1:
            if (current[0], current[1]+1) not in seen:
                seen[(current[0], current[1]+1)] = seen[current] + 1
                recent.put((current[0], current[1]+1))
    return math.inf

#stampa risultato 1
print("Parte 1: " + str(BFS(start, math.inf)))

#creazione lista altezza 0
to_check = []
for i in range(len(land)):
    for j in range(len(land[i])):
        if land[i][j] == 0:
            to_check.append((i,j))

#BFS per ogni to check
record = BFS(start, math.inf)
for pos in to_check:
    new = BFS(pos, record)
    if new < record:
        record = new

#stampa risultato 2
print("Parte 2: " + str(record))
    


            
        
            















            
