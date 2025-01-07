from copy import deepcopy

"""Parsing"""
#file handling
file = open("Day 20.txt", "r")
data = file.read()
file.close()

#algorithm = lista di 512 caratteri di input 1 o 0
#image = matrice di pixel 1 o 0
data = data.splitlines()
algorithm = list(data.pop(0))
for i in range(len(algorithm)):
    if algorithm[i] == "#":
        algorithm[i] = 1
    else:
        algorithm[i] = 0
data.pop(0)
image = []
for line in data:
    line = list(line)
    image.append([])
    for char in line:
        if char == "#":
            image[-1].append(1)
        else:
            image[-1].append(0)


"""Funzioni utili"""
#aggiunge bordo attorno a new_image
def Bordo(b):
    for i in range(len(new_image)):
        new_image[i].insert(0,b)
        new_image[i].append(b)
    new_image.insert(0,[b for i in range(len(new_image[0]))])
    new_image.append([b for i in range(len(new_image[0]))])

#calcola l'indice valutando i 9 vicini in image
def Index(i, j):
    index = 0
    index += image[i-1][j-1] * 256
    index += image[i-1][j] * 128
    index += image[i-1][j+1] * 64
    index += image[i][j-1] * 32
    index += image[i][j] * 16
    index += image[i][j+1] * 8
    index += image[i+1][j-1] * 4
    index += image[i+1][j] * 2
    index += image[i+1][j+1]
    return index

#flippa il bordo di new_image
def CambiaBordo():
    for i in range(1,len(new_image)-1):
        new_image[i][0] = 1-new_image[i][0]
        new_image[i][-1] = 1-new_image[i][-1]
    new_image[0] = [1-new_image[0][0] for i in range(len(new_image[0]))]
    new_image[-1] = [1-new_image[-1][0] for i in range(len(new_image[0]))]


"""Parti 1 e 2"""
#updata image secondo le regole
new_image = deepcopy(image)
Bordo(0)
Bordo(0)
image = deepcopy(new_image)
for step in range(50):
    #printa parte 1
    if step == 2:
        lit = 0
        for line in image:
            lit += sum(line)
        print(lit)
    
    for i in range(1,len(image)-1):
        for j in range(1,len(image[i])-1):
            new_image[i][j] = algorithm[Index(i,j)]
    #data che il mio input super cringe ha 1 in prima posizione e 0 in ultima,
    #ogni turno devo flippare il resto dell'universo
    if algorithm[0] == 1:
        CambiaBordo()
        Bordo(1-step%2)
    else:
        Bordo(0)
    image = deepcopy(new_image)

#conta i pixel 1 in image
lit = 0
for line in image:
    lit += sum(line)
print(lit)
            




                            


                                            
                    























