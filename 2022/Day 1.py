"""Parsing"""
#file handling
file = open("Day 1.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split('\n')
for i in range(len(data)):
    if data[i] == '':
        data[i] = -1
    else:
        data[i] = int(data[i])

#calcolo cumulato
cumdata = [0]
for line in data:
    if line != -1:
        cumdata[-1] += line
    else:
        cumdata.append(0)
cumdata.pop(-1)

#calcolo risultato 1
result = max(cumdata)

print("Parte 1: " + str(result))

#calcolo risultato 2
cumdata.sort()
result = cumdata[-1]+cumdata[-2]+cumdata[-3]

print("Parte 2: " + str(result))
