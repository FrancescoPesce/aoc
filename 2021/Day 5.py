"""Parsing"""
#file handling
file = open("Day 5.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.splitlines()
for i in range(len(data)):
    data[i] = data[i].split(" ")
    data[i].pop(1)
    for j in range(len(data[i])):
        data[i][j] = data[i][j].split(",")
        for k in range(len(data[i][j])):
            data[i][j][k] = int(data[i][j][k])

#calcolo dimensione ocean floor
width = 0
height = 0
for line in data:
    for position in line:
        if position[0]+1 > width:
            width = position[0]+1
        if position[1]+1 > height:
            height = position[1]+1

#creazione floor
floor = []
for i in range(height):
    floor.append([])
    for j in range(width):
        floor[i].append(0)


"""Funzioni utili"""
def UpdateFloor(line, area=floor):
    if line[0][0] == line[1][0]:
        for j in range(min(line[1][1],line[0][1]),max(line[1][1],line[0][1])+1):
            area[line[0][0]][j] += 1
    elif line[0][1] == line[1][1]:
        for i in range(min(line[1][0],line[0][0]),max(line[1][0],line[0][0])+1):
            area[i][line[0][1]] += 1
    elif (line[0][0] < line[1][0] and line[0][1] > line[1][1]) or \
         (line[1][0] < line[0][0] and line[1][1] > line[0][1]):
        for i in range(max(line[1][0],line[0][0])-min(line[1][0],line[0][0])+1):
            area[min(line[1][0],line[0][0])+i][max(line[1][1],line[0][1])-i] += 1
    else:
        for i in range(max(line[1][0],line[0][0])-min(line[1][0],line[0][0])+1):
            area[min(line[1][0],line[0][0])+i][min(line[1][1],line[0][1])+i] += 1
    return

def CountDanger(threshold=2, area=floor):
    counter = 0
    for line in area:
        for tile in line:
            if tile >= threshold:
                counter += 1
    return counter


"""Parte 1"""
for line in data:
    if line[0][0] == line[1][0] or line[0][1] == line[1][1]:
        UpdateFloor(line)
print(CountDanger())


"""Parte 2"""
for line in data:
    if not (line[0][0] == line[1][0] or line[0][1] == line[1][1]):
        UpdateFloor(line)
print(CountDanger())














    



