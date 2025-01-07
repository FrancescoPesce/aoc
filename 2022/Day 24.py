import queue
#file handling
file = open("Day 24.txt", "r")
data = file.read()
file.close()

#creazione lista bufere: contiene una lista delle bufere presenti a ogni turno
data = data.split("\n")
data.pop(-1)
start = (0, 1)
end = (len(data)-1,len(data[-1])-2)
blizzards = [[]]
for i in range(len(data)):
    for j in range(len(data[i])):
        if data[i][j] != "#" and data[i][j] != ".":
            blizzards[-1].append((data[i][j], (i,j)))

#funzione per simulare un turno di bufera
def move_blizzards():
    result = []
    for blizzard in blizzards[-1]:
        if blizzard[0] == "<":
            if blizzard[1][1] > 1:
                result.append((blizzard[0], (blizzard[1][0], blizzard[1][1]-1)))
            else:
                result.append((blizzard[0], (blizzard[1][0], len(data[0])-2)))
        elif blizzard[0] == ">":
            if blizzard[1][1] < len(data[0]) - 2:
                result.append((blizzard[0], (blizzard[1][0], blizzard[1][1]+1)))
            else:
                result.append((blizzard[0], (blizzard[1][0], 1)))
        elif blizzard[0] == "^":
            if blizzard[1][0] > 1:
                result.append((blizzard[0], (blizzard[1][0]-1, blizzard[1][1])))
            else:
                result.append((blizzard[0], (len(data)-2, blizzard[1][1])))
        elif blizzard[0] == "v":
            if blizzard[1][0] < len(data) - 2:
                result.append((blizzard[0], (blizzard[1][0]+1, blizzard[1][1])))
            else:
                result.append((blizzard[0], (1, blizzard[1][1])))
    blizzards.append(result)

#BFS
def BFS(start, end, turn):
    start = (turn, start)
    visited = {}
    recent = queue.SimpleQueue()
    recent.put(start)
    visited[start] = True
    while True:
        current = recent.get()
        for pos in [(current[1][0]+1, current[1][1]), (current[1][0]-1, current[1][1]), (current[1][0], current[1][1]+1), (current[1][0], current[1][1]-1), current[1]]:
            if pos == end:
                return current[0] + 1
            if ((pos[0] > 0 and pos[0] < len(data) - 1 and pos[1] > 0 and pos[1] < len(data[0]) - 1) or pos == current[1]) and (current[0]+1, pos) not in visited:
                blizzarded = False
                if current[0]+1 > len(blizzards)-1:
                    move_blizzards()
                for blizzard in blizzards[current[0]+1]:
                    if blizzard[1] == pos:
                        blizzarded = True
                        break
                if not blizzarded:
                    new = (current[0]+1, pos)
                    visited[new] = True
                    recent.put(new)

#stampa risultato 1
res = BFS(start, end, 0)
print("Parte 1: " + str(res))

#stampa risultato 2
res = BFS(end, start, res)
res = BFS(start, end, res)
print("Parte 2: " + str(res))










    

