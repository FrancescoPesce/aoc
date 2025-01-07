import math
#file handling
file = open("Day 14.txt", "r")
data = file.read()
file.close()

#manipolazione input
data = data.split("\n")
data.pop(-1)
newdata = []
for i in range(len(data)):
    newdata.append([])
    data[i] = data[i].split(" -> ")
    for item in data[i]:
        exec("newdata[-1].append((" + item + "))")

#calcolo boundaries mappa
min_x = math.inf
max_x = 0
max_y = 0
for line in newdata:
    for item in line:
        if item[0] < min_x:
            min_x = item[0]
        if item[0] > max_x:
            max_x = item[0]
        if item[1] > max_y:
            max_y = item[1]

#creazione mappa
mappa = []
for _ in range(max_y+1):
    mappa.append([])
    for _ in range(max_x-min_x+1):
        mappa[-1].append(".")
for line in newdata:
    for i in range(len(line)-1):
        if line[i][1] == line[i+1][1]:
            for j in range(min(line[i][0],line[i+1][0]),max(line[i][0],line[i+1][0])+1):
                mappa[line[i][1]][j-min_x] = "#"
        else:
            for j in range(min(line[i][1],line[i+1][1]),max(line[i][1],line[i+1][1])+1):
                mappa[j][line[i][0]-min_x] = "#"

#simulazione caduta sabbia 1
start = (500, 0)
count = 0
running = True
while running:
    pos = start
    while True:
        if pos[1] >= max_y:
            running = False
            break
        if mappa[pos[1]+1][pos[0]-min_x] == ".":
            pos = (pos[0],pos[1]+1)
        else:
            if pos[0]-1 < min_x:
                running = False
                break
            if mappa[pos[1]+1][pos[0]-min_x-1] == ".":
                pos = (pos[0]-1,pos[1]+1)
            else:
                if pos[0]+1 > max_x:
                    running = False
                    break
                if mappa[pos[1]+1][pos[0]-min_x+1] == ".":
                    pos = (pos[0]+1,pos[1]+1)
                else:
                    mappa[pos[1]][pos[0]-min_x] = "o"
                    count += 1
                    break

#stampa risultato 1
print("Parte 1: " + str(count))

#aggiustamento mappa
mappa.append([])
mappa.append([])
for _ in range(len(mappa[0])):
    mappa[-2].append(".")
    mappa[-1].append("#")

#simulazione caduta sabbia 2
running = True
while running:
    pos = start
    while True:
        if mappa[pos[1]+1][pos[0]-min_x] == ".":
            pos = (pos[0],pos[1]+1)
        else:
            if pos[0]-1 < min_x:
                for i in range(len(mappa)-1):
                    mappa[i].insert(0, ".")
                mappa[-1].insert(0, "#")
                min_x -= 1
            if mappa[pos[1]+1][pos[0]-min_x-1] == ".":
                pos = (pos[0]-1,pos[1]+1)
            else:
                if pos[0]+1 > max_x:
                    for i in range(len(mappa)-1):
                        mappa[i].append(".")
                    mappa[-1].append("#")
                    max_x += 1
                if mappa[pos[1]+1][pos[0]-min_x+1] == ".":
                    pos = (pos[0]+1,pos[1]+1)
                else:
                    mappa[pos[1]][pos[0]-min_x] = "o"
                    count += 1
                    if pos == start:
                        running = False
                    break
    
#stampa risultato 2
print("Parte 2: " + str(count))
            















            
