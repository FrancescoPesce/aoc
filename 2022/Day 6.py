"""Parsing"""
#file handling
file = open("Day 6.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split("\n")
data = data[0]

#calcolo risultato 1
for i in range(3, len(data)):
    if len(set(data[i-3:i+1])) == 4:
        result = i+1
        break

#stampa risultato 1
print("Parte 1: " + str(result))

#calcolo risultato 2
for i in range(13, len(data)):
    if len(set(data[i-13:i+1])) == 14:
        result = i+1
        break

#stampa risultato 2
print("Parte 2: " + str(result))



