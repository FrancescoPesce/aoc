"""Parsing"""
#file handling
file = open("Day 4.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split('\n')
data.pop(-1)

#preparazione pairs
pairs = []
for line in data:
    temp = line.split(',')
    temp = [temp[0].split('-'),temp[1].split('-')]
    pairs.append(((int(temp[0][0]),int(temp[0][1])),(int(temp[1][0]),int(temp[1][1]))))

#calcolo overlaps 1
result = 0
for pair in pairs:
    if pair[0][0] <= pair[1][0] and pair[0][1] >= pair[1][1] or \
       pair[0][0] >= pair[1][0] and pair[0][1] <= pair[1][1]:
        result += 1

#stampa risultato 1
print("Parte 1: " + str(result))

#calcolo overlaps 2
result = 0
for pair in pairs:
    if pair[0][0] <= pair[1][0] and pair[0][1] >= pair[1][0] or \
       pair[1][0] <= pair[0][0] and pair[1][1] >= pair[0][0]:
        result += 1

#stampa risultato 2
print("Parte 2: " + str(result))



