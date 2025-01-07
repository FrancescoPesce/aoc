from math import inf
from copy import deepcopy

"""Parsing"""
#file handling
file = open("Day 23.txt", "r")
data = file.read()
file.close()

#gb_corridor = lista di posizioni, gb_rooms = lista di room, ognuna lista di
#posizioni; se piene, contengono 0,..3, se vuote -1
data = data.splitlines()
gb_corridor = [-1 for i in data[1] if i == "."]
gb_rooms = [[data[2][3],data[3][3]], [data[2][5],data[3][5]], \
           [data[2][7],data[3][7]], [data[2][9],data[3][9]]]
for i in range(len(gb_rooms)):
    for j in range(len(gb_rooms[i])):
        if gb_rooms[i][j] == "A": gb_rooms[i][j] = 0
        elif gb_rooms[i][j] == "B": gb_rooms[i][j] = 1
        elif gb_rooms[i][j] == "C": gb_rooms[i][j] = 2
        else: gb_rooms[i][j] = 3


"""Funzioni utili"""
#verifica se due posti del corridoio sono raggiungibili
def reachable(i, j, corridor):
    for k in range(min(i,j)+1,max(i,j)):
        if corridor[k] != -1:
            return False
    return True

#trova la lista di mosse contemporaneamente valide e sensate
def FindMoves(rooms, corridor):
    moves = []
    #da corridoio a stanze, se è possibile è scelto sempre
    for i in range(len(corridor)):
        #se il corridoio contiene un anfibio e la destinazione è raggiungibile
        if corridor[i] != -1 and rooms[corridor[i]][0] == -1 and reachable(i, 2+2*corridor[i], corridor):
            free = True
            for j in range(1, len(rooms[corridor[i]])):
                if rooms[corridor[i]][j] != -1:
                    free = False
                    ok = True
                    for l in range(j, len(rooms[corridor[i]])):
                        if rooms[corridor[i]][l] != corridor[i]:
                            ok = False
                    #se gli anfibi sotto sono già a posto
                    if ok:
                        return [((-1,i),(corridor[i],j-1))]
            #se la colonna è completamente libera
            if free:
                return [((-1,i),(corridor[i],len(rooms[corridor[i]])-1))]
    #da stanze a corridoio
    for i in range(len(rooms)):
        for j in range(len(corridor)):
            #se la destinazione è libera e raggiungibile
            if corridor[j] == -1 and reachable(2+2*i,j, corridor) and j not in [2, 4, 6, 8]:
                for k in range(len(rooms[i])):
                    ok = True
                    for l in range(k, len(rooms[i])):
                        if rooms[i][l] != i:
                            ok = False
                    #se l'anfibio e quelli sotto non sono già risolti
                    if not ok and rooms[i][k] != -1:
                        moves.append(((i,k),(-1,j)))
                        break
    old_moves = moves.copy()
    #da stanze a stanze, se è possibile viene scelto sempre
    for i in range(len(rooms)):
        for move in old_moves:
            if move[0][0] == i:
                value = rooms[move[0][0]][move[0][1]]
                #se la destinazione è libera e raggiungibile
                if rooms[value][0] == -1 and reachable(2*i+2, 2*value+2, corridor):
                    free = True
                    for j in range(1, len(rooms[value])):
                        if rooms[value][j] != -1:
                            free = False
                            ok = True
                            for l in range(j, len(rooms[value])):
                                if rooms[value][l] != value:
                                    ok = False
                            #se sotto alla destinazione gli anfibi sono risolti
                            if ok:
                                return [((i,move[0][1]),(value,j-1))]
                            break
                    #se la colonna è completamente libera
                    if free:
                        return [((i, move[0][1]),(value,len(rooms[value])-1))]
    return moves

#runna una mossa e tutte le possibili successive
def run(move, in_rooms, in_corridor, first, energy):
    global record
    rooms = deepcopy(in_rooms)
    corridor = deepcopy(in_corridor)
    #esegue mossa scelta
    if first:
        pass
    elif move[0][0] != -1 and move[1][0] == -1:
        corridor[move[1][1]] = rooms[move[0][0]][move[0][1]]
        energy += 10**rooms[move[0][0]][move[0][1]] * (abs(2*move[0][0]+2 - move[1][1])+1 + move[0][1])
        rooms[move[0][0]][move[0][1]] = -1
    elif move[0][0] != -1 and move[1][0] != -1:
        rooms[move[1][0]][move[1][1]] = rooms[move[0][0]][move[0][1]]
        energy += 10**rooms[move[0][0]][move[0][1]] * (abs(2*(move[1][0]-move[0][0]))+2 + move[0][1] + move[1][1])
        rooms[move[0][0]][move[0][1]] = -1
    else:
        rooms[move[1][0]][move[1][1]] = corridor[move[0][1]]
        energy += 10**rooms[move[1][0]][move[1][1]] * (abs(2*move[1][0]+2 - move[0][1])+1 + move[1][1])
        corridor[move[0][1]] = -1
    #controlla se ha finito
    finished = True
    for i in range(len(rooms)):
        for j in range(len(rooms[i])):
            if rooms[i][j] != i:
                finished = False
    if finished:
        if energy < record:
            record = energy
        return
    if energy > record:
        return
    #trova lista mosse e le runna in ordine
    moves = FindMoves(rooms, corridor)
    if moves == []:
        return
    for move in moves:
        run(move, rooms, corridor, False, energy)


"""Parte 1"""
record = inf
run(None, gb_rooms, gb_corridor, True, 0)
print(record)


"""Parte 2"""
new = [[3,3],[2,1],[1,0],[0,2]]
for i in range(len(gb_rooms)):
    gb_rooms[i] = [gb_rooms[i][0],new[i][0],new[i][1],gb_rooms[i][1]]
record = inf
run(None, gb_rooms, gb_corridor, True, 0)
print(record)
