#file handling
file = open("Day 23.txt", "r")
data = file.read()
file.close()

#creazione ground e lista elfi
data = data.split("\n")
data.pop(-1)
ground = []
elves = []
for i in range(len(data)):
    ground.append(list(data[i]))
    for j in range(len(data[i])):
        if data[i][j] == "#":
            elves.append((i,j))

#funzione per aggiungere bordo a ground (trasla elfi)
def add_bordo(direction):
    if direction == "N":
        ground.insert(0, list("."*len(ground[0])))
        for i in range(len(elves)):
            elves[i] = (elves[i][0]+1, elves[i][1])
    elif direction == "S":
        ground.append(list("."*len(ground[0])))
    elif direction == "W":
        for i in range(len(ground)):
            ground[i].insert(0, ".")
        for i in range(len(elves)):
            elves[i] = (elves[i][0], elves[i][1]+1)
    elif direction == "E":
        for i in range(len(ground)):
            ground[i].append(".")

#aggiunta bordi
directions = ["N", "S", "W", "E"]
for direction in directions:
    add_bordo(direction)

#funzione controllo elfi vicini
def elves_around(pos):
    count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if ground[pos[0]+i][pos[1]+j] == "#":
                count += 1
                if count > 1:
                    return True
    return False

#movimento elfi
for _ in range(10):
    elf_new_pos = {}
    new_pos_elf = {}
    for i in range(len(elves)):
        if elves_around(elves[i]):
            for direction in directions:
                if direction == "N":
                    if ground[elves[i][0]-1][elves[i][1]-1] == "." and ground[elves[i][0]-1][elves[i][1]] == "." and ground[elves[i][0]-1][elves[i][1]+1] == ".":
                        if (elves[i][0]-1, elves[i][1]) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0]-1, elves[i][1])
                            new_pos_elf[(elves[i][0]-1, elves[i][1])] = i
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0]-1, elves[i][1])]] = None
                        break
                elif direction == "S":
                    if ground[elves[i][0]+1][elves[i][1]-1] == "." and ground[elves[i][0]+1][elves[i][1]] == "." and ground[elves[i][0]+1][elves[i][1]+1] == ".":
                        if (elves[i][0]+1, elves[i][1]) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0]+1, elves[i][1])
                            new_pos_elf[(elves[i][0]+1, elves[i][1])] = i
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0]+1, elves[i][1])]] = None
                        break
                elif direction == "W":
                    if ground[elves[i][0]-1][elves[i][1]-1] == "." and ground[elves[i][0]][elves[i][1]-1] == "." and ground[elves[i][0]+1][elves[i][1]-1] == ".":
                        if (elves[i][0], elves[i][1]-1) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0], elves[i][1]-1)
                            new_pos_elf[(elves[i][0], elves[i][1]-1)] = i
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0], elves[i][1]-1)]] = None
                        break
                elif direction == "E":
                    if ground[elves[i][0]-1][elves[i][1]+1] == "." and ground[elves[i][0]][elves[i][1]+1] == "." and ground[elves[i][0]+1][elves[i][1]+1] == ".":
                        if (elves[i][0], elves[i][1]+1) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0], elves[i][1]+1)
                            new_pos_elf[(elves[i][0], elves[i][1]+1)] = i
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0], elves[i][1]+1)]] = None
                        break
    to_fix = []
    for i in range(len(elves)):
        if i in elf_new_pos and elf_new_pos[i] != None:
            ground[elves[i][0]][elves[i][1]] = "."
            ground[elf_new_pos[i][0]][elf_new_pos[i][1]] = "#"
            elves[i] = elf_new_pos[i]
            if elf_new_pos[i][0] == 0:
                to_fix.append("N")
            elif elf_new_pos[i][0] == len(ground)-1:
                to_fix.append("S")
            if elf_new_pos[i][1] == 0:
                to_fix.append("W")
            elif elf_new_pos[i][1] == len(ground[0])-1:
                to_fix.append("E")
    for direction in to_fix:
        add_bordo(direction)
    directions.append(directions.pop(0))

#calcolo area rettangolo con tutti elfi
height = len(ground)
width = len(ground[0])
for i in range(len(ground)):
    if ground[i].count("#") == 0:
        height -= 1
    else:
        break
for i in reversed(range(len(ground))):
    if ground[i].count("#") == 0:
        height -= 1
    else:
        break
for j in range(len(ground[0])):
    found = False
    for i in range(len(ground)):
        if ground[i][j] == "#":
            found = True
            break
    if found:
        break
    width -= 1
for j in reversed(range(len(ground[0]))):
    found = False
    for i in range(len(ground)):
        if ground[i][j] == "#":
            found = True
            break
    if found:
        break
    width -= 1

#stampa risultato 1
print("Parte 1: " + str(width*height-len(elves)))

#movimento elfi 2
turns = 10
changed = 1
while changed > 0:
    changed = 0
    elf_new_pos = {}
    new_pos_elf = {}
    for i in range(len(elves)):
        if elves_around(elves[i]):
            for direction in directions:
                if direction == "N":
                    if ground[elves[i][0]-1][elves[i][1]-1] == "." and ground[elves[i][0]-1][elves[i][1]] == "." and ground[elves[i][0]-1][elves[i][1]+1] == ".":
                        if (elves[i][0]-1, elves[i][1]) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0]-1, elves[i][1])
                            new_pos_elf[(elves[i][0]-1, elves[i][1])] = i
                            changed += 1
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0]-1, elves[i][1])]] = None
                            changed -= 1
                        break
                elif direction == "S":
                    if ground[elves[i][0]+1][elves[i][1]-1] == "." and ground[elves[i][0]+1][elves[i][1]] == "." and ground[elves[i][0]+1][elves[i][1]+1] == ".":
                        if (elves[i][0]+1, elves[i][1]) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0]+1, elves[i][1])
                            new_pos_elf[(elves[i][0]+1, elves[i][1])] = i
                            changed += 1
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0]+1, elves[i][1])]] = None
                            changed -= 1
                        break
                elif direction == "W":
                    if ground[elves[i][0]-1][elves[i][1]-1] == "." and ground[elves[i][0]][elves[i][1]-1] == "." and ground[elves[i][0]+1][elves[i][1]-1] == ".":
                        if (elves[i][0], elves[i][1]-1) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0], elves[i][1]-1)
                            new_pos_elf[(elves[i][0], elves[i][1]-1)] = i
                            changed += 1
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0], elves[i][1]-1)]] = None
                            changed -= 1
                        break
                elif direction == "E":
                    if ground[elves[i][0]-1][elves[i][1]+1] == "." and ground[elves[i][0]][elves[i][1]+1] == "." and ground[elves[i][0]+1][elves[i][1]+1] == ".":
                        if (elves[i][0], elves[i][1]+1) not in new_pos_elf:
                            elf_new_pos[i] = (elves[i][0], elves[i][1]+1)
                            new_pos_elf[(elves[i][0], elves[i][1]+1)] = i
                            changed += 1
                        else:
                            elf_new_pos[new_pos_elf[(elves[i][0], elves[i][1]+1)]] = None
                            changed -= 1
                        break
    to_fix = []
    for i in range(len(elves)):
        if i in elf_new_pos and elf_new_pos[i] != None:
            ground[elves[i][0]][elves[i][1]] = "."
            ground[elf_new_pos[i][0]][elf_new_pos[i][1]] = "#"
            elves[i] = elf_new_pos[i]
            if elf_new_pos[i][0] == 0:
                to_fix.append("N")
            elif elf_new_pos[i][0] == len(ground)-1:
                to_fix.append("S")
            if elf_new_pos[i][1] == 0:
                to_fix.append("W")
            elif elf_new_pos[i][1] == len(ground[0])-1:
                to_fix.append("E")
    for direction in to_fix:
        add_bordo(direction)
    directions.append(directions.pop(0))
    turns += 1

#stampa risultato 2
print("Parte 2: " + str(turns))













    

