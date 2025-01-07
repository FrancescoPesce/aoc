"""Parsing"""
#file handling
file = open("Day 8.txt", "r")
data = file.read()
file.close()

#creazione matrice alberi
data = data.split("\n")
data.pop(-1)
for i in range(len(data)):
    data[i] = list(data[i])
for i in range(len(data)):
    for j in range(len(data[i])):
        data[i][j] = int(data[i][j])

#calcolo risultato 1
result = 0
for i in range(len(data)):
    for j in range(len(data[i])):
        visible = True
        for k in range(0, i):
            if data[k][j] >= data[i][j]:
                visible = False
                break
        if not visible:
            visible = True
            for k in range(i+1, len(data)):
                if data[k][j] >= data[i][j]:
                    visible = False
                    break    
        if not visible:
            visible = True
            for k in range(0, j):
                if data[i][k] >= data[i][j]:
                    visible = False
                    break
        if not visible:
            visible = True
            for k in range(j+1, len(data[i])):
                if data[i][k] >= data[i][j]:
                    visible = False
                    break
        if visible:
            result += 1

#stampa risultato 1
print("Parte 1: " + str(result))

#calcolo risultato 2
record = 0
for i in range(len(data)):
    for j in range(len(data[i])):
        current = 1
        current_dir = 0
        for k in reversed(range(0,i)):
            current_dir += 1
            if data[k][j] >= data[i][j]:
                break
        current *= current_dir
        current_dir = 0
        for k in range(i+1,len(data)):
            current_dir += 1
            if data[k][j] >= data[i][j]:
                break
        current *= current_dir
        current_dir = 0
        for k in reversed(range(0,j)):
            current_dir += 1
            if data[i][k] >= data[i][j]:
                break
        current *= current_dir
        current_dir = 0
        for k in range(j+1,len(data[i])):
            current_dir += 1
            if data[i][k] >= data[i][j]:
                break
        current *= current_dir
        if current > record:
            record = current

#stampa risultato 2
print("Parte 2: " + str(record))


