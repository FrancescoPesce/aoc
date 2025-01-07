"""Parsing"""
#file handling
file = open("Day 13.txt", "r")
data = file.read()
file.close()

#dots = lista di liste di due elementi con coordinate dei punti
#intructions = lista di liste di due elementi, il primo "x" o "y", il secondo
#il numero a cui foldare
data = data.splitlines()
dots = []
i = 0
while data[i] != "":
    nums = data[i].split(",")
    dots.append([int(nums[0]),int(nums[1])])
    i += 1
instructions = []
i += 1
while i < len(data):
    istr = data[i].split(" ")[2]
    istr = istr.split("=")
    instructions.append([istr[0],int(istr[1])])
    i += 1

"""Oddio è una funzione"""
#updata dots foldando lungo la direzione indicata in xy al valore value
def Fold(xy, value):
    if xy == "y":
        for dot in dots.copy():
            if dot[1] > value:
                new_dot = dot
                new_dot[1] = 2*value - dot[1]
                dots.remove(dot)
                if new_dot not in dots:
                    dots.append(new_dot)
    else:
        for dot in dots.copy():
            if dot[0] > value:
                new_dot = dot
                new_dot[0] = 2*value - dot[0]
                dots.remove(dot)
                if new_dot not in dots:
                    dots.append(new_dot)


"""Part 1"""
Fold(instructions[0][0], instructions[0][1])
print(len(dots))


"""Part 2"""
instructions.pop(0)
for istr in instructions:
    Fold(istr[0],istr[1])

#creazione matrice per vedere il codice nascosto
height = 0
width = 0
for dot in dots:
    if dot[0] > width:
        width = dot[0]
    if dot[1] > height:
        height = dot[1]

matrix = []
for i in range(height+1):
    matrix.append([])
    for j in range(width+1):
        dotted = False
        for dot in dots:
            if dot == [j,i]:
                dotted = True
                
        if dotted:
            matrix[-1].append("#")
        else:
            matrix[-1].append(".")

for line in matrix:
    print(line)




    

    
            
















                


    



