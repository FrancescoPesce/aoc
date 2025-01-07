from math import inf

#file handling
file = open("Day 15.txt", "r")
data = file.read()
file.close()

#floor = matrice di interi
data = data.splitlines()
floor = []
for line in data:
    floor.append([])
    line = list(line)
    for elem in line:
        floor[-1].append(int(elem))


"""Funzioni utili"""
#aggiunge bordo di -1 a floor
def Bordo():
    floor.insert(0, [-1 for i in range(len(floor[0])+2)])
    for i in range(1, len(floor)):
        floor[i].insert(0, -1)
        floor[i].append(-1)
    floor.append([-1 for i in range(len(floor[0])+2)])

#fa il vero lavoro
def FindDistance():
    #distances = distanze dall'obiettivo, per i bordi rimane inf
    distances = [[inf for i in range(len(floor[0]))] for j in range(len(floor))]
    distances[len(floor)-2][len(floor[0])-2] = 0

    #updata distances con il minimo delle distanze + valore dei vicini finché cambia
    changed = True
    while changed:
        changed = False
        for i in range(1, len(floor)-1):
            for j in range(1, len(floor[0])-1):
                adj = [(i+1,j), (i-1,j), (i,j+1), (i,j-1)]
                for ad in adj:
                    if distances[ad[0]][ad[1]] + floor[ad[0]][ad[1]] < distances[i][j]:
                        distances[i][j] = distances[ad[0]][ad[1]] + floor[ad[0]][ad[1]]
                        changed = True                
    return distances[1][1]


"""Part 1"""
Bordo()
print(FindDistance())


"""Part 2"""
#cambiamento di floor
floor.pop(0)
floor.pop(-1)
for line in floor:
    line.pop(0)
    line.pop(-1)
    
width = len(floor[0])
height = len(floor)
for i in range(height):
    for k in range(1, 5):
        for j in range(width):
            new_num = floor[i][j] + k
            if new_num > 9:
                new_num = new_num % 9
            floor[i].append(new_num)
for k in range(1, 5):
    for i in range(height):
        floor.append([])
        for j in range(len(floor[0])):
            new_num = floor[i][j] + k
            if new_num > 9:
                new_num = new_num % 9
            floor[-1].append(new_num)

Bordo()
print(FindDistance())



    

            






    
    
    





