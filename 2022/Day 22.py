#file handling
file = open("Day 22.txt", "r")
data = file.read()
file.close()

#creazione board (con bordi), calcolo start e lista actions
data = data.split("\n")
data.pop(-1)
data.pop(-2)
temp = data.pop(-1)
length = 0
for line in data:
    if len(line) > length:
        length = len(line)
#board
board = [[]]
for _ in range(length+2):
    board[-1].append(" ")
for line in data:
    board.append([" "])
    for i in range(len(line)):
        board[-1].append(line[i])
    for i in range(len(line),length):
        board[-1].append(" ")
    board[-1].append(" ")
board.append([])
for _ in range(length+2):
    board[-1].append(" ")
#start
for i in range(length+2):
    if board[1][i] != " ":
        start = [1, i]
        break
#actions
pos = 0
actions = []
while pos < len(temp):
    old_pos = pos
    while pos < len(temp) and ord(temp[pos]) >= ord("0") and ord(temp[pos]) <= ord("9"):
        pos += 1
    actions.append(int(temp[old_pos:pos]))
    if pos < len(temp):
        actions.append(temp[pos])
        pos += 1

#esecuzione movimenti
direction = 0
pos = start
for action in actions:
    if action == "R":
        direction += 1
        direction = direction % 4
    elif action == "L":
        direction -= 1
        direction = direction % 4
    else:
        if direction == 0:
            moved = 1
            temp_pos = pos.copy()
            while moved < action+1:
                if board[temp_pos[0]][temp_pos[1]+moved] == "#":
                    break
                elif board[temp_pos[0]][temp_pos[1]+moved] == " ":
                    old_pos = [temp_pos[0], temp_pos[1]+moved]
                    temp_pos = [temp_pos[0], 0]
                    while board[temp_pos[0]][temp_pos[1]] == " ":
                        temp_pos[1] += 1
                    if board[temp_pos[0]][temp_pos[1]] == "#":
                        temp_pos = old_pos.copy()
                        moved = 0
                        break
                    action -= moved
                    moved =  0   
                moved += 1
            pos = [temp_pos[0], temp_pos[1]+moved-1]
        elif direction == 1:
            moved = 1
            temp_pos = pos.copy()
            while moved < action+1:
                if board[temp_pos[0]+moved][temp_pos[1]] == "#":
                    break
                elif board[temp_pos[0]+moved][temp_pos[1]] == " ":
                    old_pos = [temp_pos[0]+moved, temp_pos[1]]
                    temp_pos = [0, temp_pos[1]]
                    while board[temp_pos[0]][temp_pos[1]] == " ":
                        temp_pos[0] += 1
                    if board[temp_pos[0]][temp_pos[1]] == "#":
                        temp_pos = old_pos.copy()
                        moved = 0
                        break
                    action -= moved
                    moved = 0  
                moved += 1
            pos = [temp_pos[0]+moved-1, temp_pos[1]]
        elif direction == 2:
            moved = 1
            temp_pos = pos.copy()
            while moved < action+1:
                if board[temp_pos[0]][temp_pos[1]-moved] == "#":
                    break
                elif board[temp_pos[0]][temp_pos[1]-moved] == " ":
                    old_pos = [temp_pos[0], temp_pos[1]-moved]
                    temp_pos = [temp_pos[0], length+1]
                    while board[temp_pos[0]][temp_pos[1]] == " ":
                        temp_pos[1] -= 1
                    if board[temp_pos[0]][temp_pos[1]] == "#":
                        temp_pos = old_pos.copy()
                        moved = 0
                        break
                    action -= moved
                    moved = 0    
                moved += 1
            pos = [temp_pos[0], temp_pos[1]-moved+1]
        elif direction == 3:
            moved = 1
            temp_pos = pos.copy()
            while moved < action+1:
                if board[temp_pos[0]-moved][temp_pos[1]] == "#":
                    break
                elif board[temp_pos[0]-moved][temp_pos[1]] == " ":
                    old_pos = [temp_pos[0]-moved, temp_pos[1]]
                    temp_pos = [len(board)-1, temp_pos[1]]
                    while board[temp_pos[0]][temp_pos[1]] == " ":
                        temp_pos[0] -= 1
                    if board[temp_pos[0]][temp_pos[1]] == "#":
                        temp_pos = old_pos.copy()
                        moved = 0
                        break
                    action -= moved
                    moved = 0     
                moved += 1
            pos = [temp_pos[0]-moved+1, temp_pos[1]]

#stampa risultato 1
print("Parte 1: " + str(1000*pos[0]+4*pos[1]+direction))

# 12
# 3
#54
#6
#funzione per muoversi sul cubo
def move(pos, amount, direction):
    #right
    if direction == 0:
        moved = 1
        while moved < amount+1:
            if board[pos[0]][pos[1]+moved] == "#":
                return [0, [pos[0], pos[1]+moved-1]]
            elif board[pos[0]][pos[1]+moved] == " ":
                #warp da 2 a 4
                if pos[0] <= 50:
                    new_pos = [150-pos[0]+1, 100]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [0, [pos[0], pos[1]+moved-1]]
                    return move(new_pos, amount-moved, 2)
                #warp da 4 a 2
                if pos[0] > 100 and pos[0] <= 150:
                    new_pos = [150-pos[0]+1, 150]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [0, [pos[0], pos[1]+moved-1]]
                    return move(new_pos, amount-moved, 2)
                #warp da 3 a 2
                if pos[0] > 50 and pos[0] <= 100:
                    new_pos = [50, 50+pos[0]]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [0, [pos[0], pos[1]+moved-1]]
                    return move(new_pos, amount-moved, 3)
                #warp da 6 a 4
                if pos[0] > 150:
                    new_pos = [150, pos[0]-100]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [0, [pos[0], pos[1]+moved-1]]
                    return move(new_pos, amount-moved, 3)
            moved += 1
        return [0, [pos[0], pos[1]+moved-1]]
    #down
    elif direction == 1:
        moved = 1
        while moved < amount+1:
            if board[pos[0]+moved][pos[1]] == "#":
                return [1, [pos[0]+moved-1, pos[1]]]
            elif board[pos[0]+moved][pos[1]] == " ":
                #warp da 2 a 3
                if pos[1] > 100:
                    new_pos = [pos[1]-50, 100]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [1, [pos[0]+moved-1, pos[1]]]
                    return move(new_pos, amount-moved, 2)
                #warp da 4 a 6
                if pos[1] > 50 and pos[1] <= 100:
                    new_pos = [100+pos[1], 50]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [1, [pos[0]+moved-1, pos[1]]]
                    return move(new_pos, amount-moved, 2)
                #warp da 6 a 2
                if pos[1] <= 50:
                    new_pos = [1, 100+pos[1]]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [1, [pos[0]+moved-1, pos[1]]]
                    return move(new_pos, amount-moved, 1)
            moved += 1
        return [1, [pos[0]+moved-1, pos[1]]]
    #left
    elif direction == 2:
        moved = 1
        while moved < amount+1:
            if board[pos[0]][pos[1]-moved] == "#":
                return [2, [pos[0], pos[1]-moved+1]]
            elif board[pos[0]][pos[1]-moved] == " ":
                #warp da 1 a 5
                if pos[0] <= 50:
                    new_pos = [150-pos[0]+1, 1]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [2, [pos[0], pos[1]-moved+1]]
                    return move(new_pos, amount-moved, 0)
                #warp da 5 a 1
                if pos[0] > 100 and pos[0] <= 150:
                    new_pos = [150-pos[0]+1, 51]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [2, [pos[0], pos[1]-moved+1]]
                    return move(new_pos, amount-moved, 0)
                #warp da 3 a 5
                if pos[0] > 50 and pos[0] <= 100:
                    new_pos = [101, pos[0]-50]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [2, [pos[0], pos[1]-moved+1]]
                    return move(new_pos, amount-moved, 1)
                #warp da 6 a 1
                if pos[0] > 150:
                    new_pos = [1, pos[0]-100]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [2, [pos[0], pos[1]-moved+1]]
                    return move(new_pos, amount-moved, 1)
            moved += 1
        return [2, [pos[0], pos[1]-moved+1]]
    #up
    elif direction == 3:
        moved = 1
        while moved < amount+1:
            if board[pos[0]-moved][pos[1]] == "#":
                return [3, [pos[0]-moved+1, pos[1]]]
            elif board[pos[0]-moved][pos[1]] == " ":
                #warp da 2 a 6
                if pos[1] > 100:
                    new_pos = [200, pos[1]-100]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [3, [pos[0]-moved+1, pos[1]]]
                    return move(new_pos, amount-moved, 3)
                #warp da 1 a 6
                if pos[1] > 50 and pos[1] <= 100:
                    new_pos = [100+pos[1], 1]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [3, [pos[0]-moved+1, pos[1]]]
                    return move(new_pos, amount-moved, 0)
                #warp da 5 a 3
                if pos[1] <= 50:
                    new_pos = [50+pos[1], 51]
                    if board[new_pos[0]][new_pos[1]] == "#":
                        return [3, [pos[0]-moved+1, pos[1]]]
                    return move(new_pos, amount-moved, 0)
            moved += 1
        return [3, [pos[0]-moved+1, pos[1]]]

#calcolo risultato 2
direction = 0
pos = start
for action in actions:
    if action == "R":
        direction += 1
        direction = direction % 4
    elif action == "L":
        direction -= 1
        direction = direction % 4
    else:
        res = move(pos, action, direction)
        pos = res[1]
        direction = res[0]

#stampa risultato 2
print("Parte 2: " + str(1000*pos[0]+4*pos[1]+direction))
        
                


