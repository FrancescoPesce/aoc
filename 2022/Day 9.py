"""Parsing"""
#file handling
file = open("Day 9.txt", "r")
data = file.read()
file.close()

#creazione lista movimenti
motions = data.split("\n")
motions.pop(-1)

for i in range(len(motions)):
    motions[i] = motions[i].split(" ")
    motions[i][1] = int(motions[i][1])

#funzione utile
def dis(p1, p2):
    return abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])

#funzioni per muovere teste e code
def move_head(direction, head_pos):
    if direction == "R":
        return head_pos[0], head_pos[1] + 1
    elif direction == "U":
        return head_pos[0] + 1, head_pos[1]
    elif direction == "L":
        return head_pos[0], head_pos[1] - 1
    elif direction == "D":
        return head_pos[0] - 1, head_pos[1]
    elif direction == "UR":
        return head_pos[0] + 1, head_pos[1] + 1
    elif direction == "UL":
        return head_pos[0] + 1, head_pos[1] - 1
    elif direction == "DR":
        return head_pos[0] - 1, head_pos[1] + 1
    elif direction == "DL":
        return head_pos[0] - 1, head_pos[1] - 1
    elif direction == "NO":
        return head_pos

def move_tail(direction, head_pos, new_head_pos, tail_pos):
    if abs(new_head_pos[0] - tail_pos[0]) <= 1 and abs(new_head_pos[1] - tail_pos[1]) <= 1:
        return "NO"
    elif dis(new_head_pos, tail_pos) == 2:
        if new_head_pos[0] == tail_pos[0] + 2:
            return "U"
        elif new_head_pos[0] == tail_pos[0] - 2:
            return "D"
        elif new_head_pos[1] == tail_pos[1] + 2:
            return "R"
        elif new_head_pos[1] == tail_pos[1] - 2:
            return "L"
    else:
        if head_pos[0] == tail_pos[0] + 1 and head_pos[1] == tail_pos[1] + 1:
            return "UR"
        elif head_pos[0] == tail_pos[0] + 1 and head_pos[1] == tail_pos[1] - 1:
            return "UL"
        elif head_pos[0] == tail_pos[0] - 1 and head_pos[1] == tail_pos[1] + 1:
            return "DR"
        elif head_pos[0] == tail_pos[0] - 1 and head_pos[1] == tail_pos[1] - 1:
            return "DL"
        else:
            return direction

#esecuzione movimenti 1
visited = set()
visited.add((0,0))
head_pos = (0,0)
tail_pos = (0,0)
for motion in motions:
    for _ in range(motion[1]):
        new_head_pos = move_head(motion[0], head_pos)
        direction = move_tail(motion[0], head_pos, new_head_pos, tail_pos)
        new_tail_pos = move_head(direction, tail_pos)
        tail_pos = new_tail_pos
        head_pos = new_head_pos
        visited.add(tail_pos)

#stampa risultato 1
print("Parte 1: " + str(len(visited)))

#esecuzione movimenti 2
visited = set()
visited.add((0,0))
pos = []
for i in range(10):
    pos.append((0,0))
new_pos = pos.copy()
for motion in motions:
    for _ in range(motion[1]):
        direction = motion[0]
        new_pos[0] = move_head(direction, pos[0])
        for i in range(1, 10):
            direction = move_tail(direction, pos[i-1], new_pos[i-1], pos[i])
            new_pos[i] = move_head(direction, pos[i])
        pos = new_pos.copy()
        visited.add(pos[9])

#stampa risultato 2
print("Parte 2: " + str(len(visited)))












            
