"""Parsing"""
#file handling
file = open("Day 2.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split('\n')
partite = []
for line in data:
    if line != '':
        partite.append([0,0])
        partite[-1][0] = ord(line[0])-ord("A")+1
        partite[-1][1] = ord(line[2])-ord("X")+1

#calcolo punteggio 1
punteggio = 0
for partita in partite:
    punteggio += partita[1]
    if partita[0] == partita[1]:
        punteggio += 3
    elif partita[1] == partita [0] % 3 + 1:
        punteggio += 6

#stampa risultato 1
print("Parte 1: " + str(punteggio))

#calcolo punteggio 2
punteggio = 0
for partita in partite:
    if partita[1] == 1:
        punteggio += (partita[0] - 2) % 3 + 1
    elif partita[1] == 2:
        punteggio += 3
        punteggio += partita[0]
    else:
        punteggio += 6
        punteggio += partita[0] % 3 + 1

#stampa risultato 2
print("Parte 2: " + str(punteggio))
