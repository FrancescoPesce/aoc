"""Parsing"""
#file handling
file = open("Day 9.txt", "r")
data = file.read()
file.close()

#floor = matrice di numeri
data = data.splitlines()
floor = []
for line in data:
    floor.append([])
    for num in line:
        floor[-1].append(int(num))


"""Parte 1"""
risk = 0
for i in range(len(floor)):
    for j in range(len(floor[i])):
        low = True
        if i != 0 and floor[i-1][j] <= floor[i][j]:
            low = False
        elif i != len(floor)-1 and floor[i+1][j] <= floor[i][j]:
            low = False
        elif j != 0 and floor[i][j-1] <= floor[i][j]:
            low = False
        elif j != len(floor[i])-1 and floor[i][j+1] <= floor[i][j]:
            low = False

        if low:
            risk += floor[i][j] + 1
print(risk)


"""Parte 2"""
#assegna a ogni elemento della matrice valore negativo se non vale 9, se ci sono negativi vicini li copia
index = -1
for i in range(len(floor)):
    for j in range(len(floor[i])):
        if floor[i][j] != 9:
            if i != 0 and floor[i-1][j] < 0:
                floor[i][j] = floor[i-1][j]
            elif i != len(floor)-1 and floor[i+1][j] < 0:
                floor[i][j] = floor[i+1][j]
            elif j != 0 and floor[i][j-1] < 0:
                floor[i][j] = floor[i][j-1]
            elif j != len(floor[i])-1 and floor[i][j+1] < 0:
                floor[i][j] = floor[i][j+1]
            else:
                floor[i][j] = index
                index -= 1

#modifica la matrice finché ogni negativo vicino non è uguale
changed = True
while changed:
    changed = False
    for i in range(len(floor)):
        for j in range(len(floor[i])):
            if floor[i][j] != 9:
                if i != 0 and floor[i-1][j] != 9 and floor[i][j] != floor[i-1][j]:
                    floor[i][j] = max(floor[i][j],floor[i-1][j])
                    floor[i-1][j] = floor[i][j]
                    changed = True
                elif i != len(floor)-1 and floor[i+1][j] != 9 and floor[i][j] != floor[i+1][j]:
                    floor[i][j] = max(floor[i][j],floor[i+1][j])
                    floor[i+1][j] = floor[i][j]
                    changed = True
                elif j != 0 and floor[i][j-1] != 9 and floor[i][j] != floor[i][j-1]:
                    floor[i][j] = max(floor[i][j],floor[i][j-1])
                    floor[i][j-1] = floor[i][j]
                    changed = True
                elif j != len(floor[i])-1 and floor[i][j+1] != 9 and floor[i][j] != floor[i][j+1]:
                    floor[i][j] = max(floor[i][j],floor[i][j+1])
                    floor[i][j+1] = floor[i][j]
                    changed = True

#conta il numero di occorrenze di ogni numero
large1 = -1
large2 = -1
large3 = -1
for i in range(index, 0):
    occ = 0
    for line in floor:
        occ += line.count(i)
    if occ > large1:
        large3 = large2
        large2 = large1
        large1 = occ
    elif occ > large2:
        large3 = large2
        large2 = occ
    elif occ > large3:
        large3 = occ
print(large1 * large2 * large3)






    



