"""Parsing"""
#file handling
file = open("Day 11.txt", "r")
data = file.read()
file.close()

#octopi = matrice di numeri circondata da -1
data = data.splitlines()
octopi = []
octopi.append([-1 for _ in range(len(data)+2)])
for line in data:
    newline = [-1]
    for char in line:
        newline.append(int(char))
    newline.append(-1)
    octopi.append(newline)
octopi.append([-1 for _ in range(len(data)+2)])


"""Part 1"""
count = 0
step = 1
running = True
while running:
    #step 1: +1 to all octopi
    for i in range(1,len(octopi)-1):
        for j in range(1, len(octopi[0])-1):
            octopi[i][j] += 1

    #step 2: all >9 flash
    changed = True
    flashed = []
    while changed:
        changed = False
        for i in range(1,len(octopi)-1):
            for j in range(1, len(octopi[0])-1):
                if octopi[i][j] > 9 and (i,j) not in flashed:
                    flashed.append((i,j))
                    changed = True
                    #updata tutti i vicini (anche sè stesso)
                    for i1 in range(-1, 2):
                        for j1 in range(-1, 2):
                            if octopi[i+i1][j+j1] != -1:
                                octopi[i+i1][j+j1] += 1

    #step 3:
    count += len(flashed)
    for i in range(1,len(octopi)-1):
        for j in range(1, len(octopi[0])-1):
            if octopi[i][j] > 9:
                octopi[i][j] = 0

    if step == 100:
        print(count)
    if len(flashed) == (len(octopi)-2)**2:
        running = False
        print(step)
    step += 1























                


    



