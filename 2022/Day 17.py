#file handling
file = open("Day 17.txt", "r")
wind = file.read()
file.close()

LUNGHEZZA = 7

#esecuzione caduta rocce
chamber = []
highest = -1
gusts = 0
for fallen in range(2022):
    if fallen == 1738 + 132:
        temp = highest
    falling = True
    #- shape
    if fallen % 5 == 0:
        for _ in range(highest - len(chamber) + 5):
            chamber.append([])
            for _ in range(LUNGHEZZA):
                chamber[-1].append(".")
        pos = (2, highest+4)
        while falling:
            if wind[gusts % len(wind)] == ">" and pos[0] < LUNGHEZZA-4 and chamber[pos[1]][pos[0]+4] == ".":
                pos = (pos[0]+1, pos[1])
            elif wind[gusts % len(wind)] == "<" and pos[0] > 0 and chamber[pos[1]][pos[0]-1] == ".":
                pos = (pos[0]-1, pos[1])
            gusts += 1
            if pos[1] > 0 and chamber[pos[1]-1][pos[0]] == "." and chamber[pos[1]-1][pos[0]+1] == "." and chamber[pos[1]-1][pos[0]+2] == "." and chamber[pos[1]-1][pos[0]+3] == ".":
                pos = (pos[0], pos[1]-1)
            else:
                for i in range(4):
                    chamber[pos[1]][pos[0]+i] = "#"
                if pos[1] > highest:
                    highest = pos[1]
                falling = False
    #+ shape
    elif fallen % 5 == 1:
        for _ in range(highest - len(chamber) + 7):
            chamber.append([])
            for _ in range(LUNGHEZZA):
                chamber[-1].append(".")
        pos = (3, highest+5)
        while falling:
            if wind[gusts % len(wind)] == ">" and pos[0] < LUNGHEZZA-2 and chamber[pos[1]][pos[0]+2] == "." and chamber[pos[1]+1][pos[0]+1] == "." and chamber[pos[1]-1][pos[0]+1] == ".":
                pos = (pos[0]+1, pos[1])
            elif wind[gusts % len(wind)] == "<" and pos[0] > 1 and chamber[pos[1]][pos[0]-2] == "." and chamber[pos[1]+1][pos[0]-1] == "." and chamber[pos[1]-1][pos[0]-1] == ".":
                pos = (pos[0]-1, pos[1])
            gusts += 1
            if pos[1] > 1 and chamber[pos[1]-2][pos[0]] == "." and chamber[pos[1]-1][pos[0]+1] == "." and chamber[pos[1]-1][pos[0]-1] == ".":
                pos = (pos[0], pos[1]-1)
            else:
                for i in range(-1,2):
                    chamber[pos[1]][pos[0]+i] = "#"
                for i in range(-1,2):
                    chamber[pos[1]+i][pos[0]] = "#"
                if pos[1] + 1 > highest:
                    highest = pos[1] + 1
                falling = False
    #inverse L shape
    elif fallen % 5 == 2:
        for _ in range(highest - len(chamber) + 7):
            chamber.append([])
            for _ in range(LUNGHEZZA):
                chamber[-1].append(".")
        pos = (4, highest+4)
        while falling:
            if wind[gusts % len(wind)] == ">" and pos[0] < LUNGHEZZA-1 and chamber[pos[1]][pos[0]+1] == "." and chamber[pos[1]+1][pos[0]+1] == "." and chamber[pos[1]+2][pos[0]+1] == ".":
                pos = (pos[0]+1, pos[1])
            elif wind[gusts % len(wind)] == "<" and pos[0] > 2 and chamber[pos[1]][pos[0]-3] == "." and chamber[pos[1]+1][pos[0]-1] == "." and chamber[pos[1]+2][pos[0]-1] == ".":
                pos = (pos[0]-1, pos[1])
            gusts += 1
            if pos[1] > 0 and chamber[pos[1]-1][pos[0]] == "." and chamber[pos[1]-1][pos[0]-1] == "." and chamber[pos[1]-1][pos[0]-2] == ".":
                pos = (pos[0], pos[1]-1)
            else:
                for i in range(3):
                    chamber[pos[1]][pos[0]-i] = "#"
                for i in range(3):
                    chamber[pos[1]+i][pos[0]] = "#"
                if pos[1] + 2 > highest:
                    highest = pos[1] + 2
                falling = False
    #| shape
    elif fallen % 5 == 3:
        for _ in range(highest - len(chamber) + 8):
            chamber.append([])
            for _ in range(LUNGHEZZA):
                chamber[-1].append(".")
        pos = (2, highest+4)
        while falling:
            if wind[gusts % len(wind)] == ">" and pos[0] < LUNGHEZZA-1 and chamber[pos[1]][pos[0]+1] == "." and chamber[pos[1]+1][pos[0]+1] == "." and chamber[pos[1]+2][pos[0]+1] == "." and chamber[pos[1]+3][pos[0]+1] == ".":
                pos = (pos[0]+1, pos[1])
            elif wind[gusts % len(wind)] == "<" and pos[0] > 0 and chamber[pos[1]][pos[0]-1] == "." and chamber[pos[1]+1][pos[0]-1] == "." and chamber[pos[1]+2][pos[0]-1] == "." and chamber[pos[1]+3][pos[0]-1] == ".":
                pos = (pos[0]-1, pos[1])
            gusts += 1
            if gusts % len(wind) == 0:
                print(highest-2670)
            if pos[1] > 0 and chamber[pos[1]-1][pos[0]] == ".":
                pos = (pos[0], pos[1]-1)
            else:
                for i in range(4):
                    chamber[pos[1]+i][pos[0]] = "#"
                if pos[1] + 3 > highest:
                    highest = pos[1] + 3
                falling = False
    #square shape
    elif fallen % 5 == 4:
        for _ in range(highest - len(chamber) + 6):
            chamber.append([])
            for _ in range(LUNGHEZZA):
                chamber[-1].append(".")
        pos = (2, highest+4)
        while falling:
            if wind[gusts % len(wind)] == ">" and pos[0] < LUNGHEZZA-2 and chamber[pos[1]][pos[0]+2] == "." and chamber[pos[1]+1][pos[0]+2] == ".":
                pos = (pos[0]+1, pos[1])
            elif wind[gusts % len(wind)] == "<" and pos[0] > 0 and chamber[pos[1]][pos[0]-1] == "." and chamber[pos[1]+1][pos[0]-1] == ".":
                pos = (pos[0]-1, pos[1])
            gusts += 1
            if pos[1] > 0 and chamber[pos[1]-1][pos[0]] == "." and chamber[pos[1]-1][pos[0]+1] == ".":
                pos = (pos[0], pos[1]-1)
            else:
                for i in range(2):
                    for j in range(2):
                        chamber[pos[1]+j][pos[0]+i] = "#"
                if pos[1] + 1 > highest:
                    highest = pos[1] + 1
                falling = False

#stampa risultato 1
print("Parte 1: " + str(highest+1))

#con il mio input ogni volta che completa un ciclo di venti ha appena iniziato a muovere un blocco |, non è sceso ma si è mosso di 1 a destra
#sono scesi 1738 blocchi la prima iterazione e 1730 ognuna di quelle dopo -> rimangono 132 blocchi
#il numero di iterazioni uguali tra loro è 578034681
#nelle iterazioni uguali tra loro highest varia di 2644
#highest dopo (1738 + 132 blocchi) è storato in temp
#il risultato è quindi temp + 578034681*2644 + 1
#stampa risultato 2
print("Parte 2: " + str(temp + 578034681*2644 + 1))




                    
