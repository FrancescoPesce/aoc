from copy import deepcopy

"""Parsing"""
#file handling
file = open("Day 25.txt", "r")
data = file.read()
file.close()

#floor è una matrice di . > v
floor = []
data = data.splitlines()
for line in data:
    floor.append(list(line))


"""Funzioni utili"""
#muove tutti i cetrioli di un tipo
def move(kind, width, height):
    for i in range(height):
        for j in range(width):
            if kind == ">" and old_floor[i][j] == ">" \
               and old_floor[i][(j+1)%width] == ".":
                floor[i][j] = "."
                floor[i][(j+1)%width] = ">"
            elif kind == "v" and old_floor[i][j] == "v" \
               and old_floor[(i+1)%height][j] == ".":
                floor[i][j] = "."
                floor[(i+1)%height][j] = "v"
                
"""Parte 1"""
to_deactivate = 2
turns = 0
old_floor = deepcopy(floor)
while to_deactivate > 0:
    to_deactivate = 2
    turns += 1
    move(">", len(old_floor[0]), len(old_floor))
    if floor == old_floor: to_deactivate -= 1
    old_floor = deepcopy(floor)
    move("v", len(old_floor[0]), len(old_floor))
    if floor == old_floor: to_deactivate -= 1
    old_floor = deepcopy(floor)
print(turns)
    







        

                        
