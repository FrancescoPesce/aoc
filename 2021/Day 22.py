from copy import deepcopy

"""Parsing"""
#file handling
file = open("Day 22.txt", "r")
data = file.read()
file.close()

#commands = lista di comandi ("on"/"off", (xmin,xmax), (ymin,ymax), (zmin,zmax))
#comm = commands in [-50,50]^3
data = data.splitlines()
commands = []
for line in data:
    line = line.split(",")
    line[0] = line[0].split(" ")
    commands.append([line[0][0]])
    line[0] = line[0][1]
    for part in line:
        part = part.split("=")[1]
        part = part.split(".")
        commands[-1].append((int(part[0]),int(part[2])))
comm = []
for command in commands:
    if command[1][0] >= -50 and command[1][1] <= 50 and \
       command[2][0] >= -50 and command[2][1] <= 50 and \
       command[3][0] >= -50 and command[3][1] <= 50:
        comm.append(command)


"""Funzioni utili"""
#controlla se il nuovo cubo (1) e il vecchio overlappano, ritorna una lista di
#cubi da sostituire al cubo vecchio
def overlapping(cube1, cube2):
    cubes = []
    sides = [[], [], []]
    for i in range(3):
        if cube1[i][0] <= cube2[i][0]:
            if cube1[i][1] >= cube2[i][1]:
                sides[i].append((cube2[i], 0))
            elif cube1[i][1] >= cube2[i][0]:
                sides[i].append(((cube1[i][1]+1, cube2[i][1]), 1))
                sides[i].append(((cube2[i][0], cube1[i][1]), 0))
            else:
                sides[i].append((cube2[i], 1))
        else:
            if cube1[i][0] > cube2[i][1]:
                sides[i].append((cube2[i], 1))
            elif cube2[i][1] <= cube1[i][1]:
                sides[i].append(((cube1[i][0], cube2[i][1]), 0))
                sides[i].append(((cube2[i][0], cube1[i][0]-1), 1))
            else:
                sides[i].append((cube1[i], 0))
                sides[i].append(((cube2[i][0], cube1[i][0]-1), 1))
                sides[i].append(((cube1[i][1]+1, cube2[i][1]), 1))
    for part0 in sides[0]:
        for part1 in sides[1]:
            for part2 in sides[2]:
                if not part0[1] + part1[1] + part2[1] == 0:
                    cubes.append((part0[0],part1[0],part2[0]))
    simplify(cubes)
    return cubes
    
#calcola il volume di un cubo
def volume(cube):
    vol = 1
    for i in range(3):
        vol *= (cube[i][1] - cube[i][0] + 1)
    return vol

#traforma una lista di cubi in una lista più piccola
def simplify(lst):
    changed = True
    while changed:
        changed = False
        brakeage = False
        for cube1 in lst:
            for cube2 in lst:
                if cube1 != cube2:
                    new_cube = ()
                    if (abs(cube1[0][0]-cube2[0][1]) == 1 or abs(cube1[0][1]-cube2[0][0]) == 1) \
                       and cube1[1][0] == cube2[1][0] and cube1[1][1] == cube2[1][1] \
                       and cube1[2][0] == cube2[2][0] and cube1[2][1] == cube2[2][1]:
                        new_cube = ((min(cube1[0][0],cube2[0][0]),max(cube1[0][1],cube2[0][1])),cube1[1],cube1[2])
                    elif (abs(cube1[1][0]-cube2[1][1]) == 1 or abs(cube1[1][1]-cube2[1][0]) == 1) \
                       and cube1[0][0] == cube2[0][0] and cube1[0][1] == cube2[0][1] \
                       and cube1[2][0] == cube2[2][0] and cube1[2][1] == cube2[2][1]:
                        new_cube = (cube1[0],(min(cube1[1][0],cube2[1][0]),max(cube1[1][1],cube2[1][1])),cube1[2])
                    elif (abs(cube1[2][0]-cube2[2][1]) == 1 or abs(cube1[2][1]-cube2[2][0]) == 1) \
                       and cube1[0][0] == cube2[0][0] and cube1[0][1] == cube2[0][1] \
                       and cube1[1][0] == cube2[1][0] and cube1[1][1] == cube2[1][1]:
                        new_cube = (cube1[0],cube1[1],(min(cube1[2][0],cube2[2][0]),max(cube1[2][1],cube2[2][1])))
                    if new_cube != ():
                        changed = True
                        lst.append(new_cube)
                        lst.remove(cube1)
                        lst.remove(cube2)
                        breakage = True
                        break
            if brakeage:
                break

#risolve il problema per una lista lst di input
def run(lst):
    #controlla ogni comando e mettere in cubes la lista di cubi letti, se dei nuovi
    #comandi overlappano divide i cubi in cubes e in caso ne rimuove
    cubes = []
    new_cubes = []
    for command in lst:
        cube1 = (command[1], command[2], command[3])
        for cube2 in cubes:
            overlap = overlapping(cube1, cube2)
            new_cubes.remove(cube2)
            for cube3 in overlap:
                new_cubes.append(cube3)
        if command[0] == "on":
            new_cubes.append(cube1)
        cubes = deepcopy(new_cubes)

    #conta quali cubi sono accesi           
    lit = 0
    for cube in cubes:
        lit += volume(cube)
    return lit


"""Parti 1 e 2"""
print(run(comm))
print(run(commands))







                    
