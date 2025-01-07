"""Parsing"""
#file handling
file = open("Day 3.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split('\n')
data.pop(-1)

#calcolo duplicati 1
result = 0
for rucksack in data:
    dictionary = {}
    for i in range(len(rucksack)//2):
        dictionary[rucksack[i]] = True
    for i in range(len(rucksack)//2, len(rucksack)):
        if rucksack[i] in dictionary:
            if ord(rucksack[i]) < ord('a'):
                result += ord(rucksack[i]) - ord('A') + 27
            else:
                result += ord(rucksack[i]) - ord('a') + 1
            break

#stampa risultato 1
print("Parte 1: " + str(result))

#calcolo duplicati 2
result = 0
i = 0
while i < len(data):
    dictionary = {}
    for char in data[i]:
        dictionary[char] = 1
    i += 1
    for char in data[i]:
        if char in dictionary:
            dictionary[char] = 2
    i += 1
    for char in data[i]:
        if char in dictionary and dictionary[char] == 2:
            if ord(char) < ord('a'):
                result += ord(char) - ord('A') + 27
            else:
                result += ord(char) - ord('a') + 1
            break
    i += 1

#stampa risultato 2
print("Parte 2: " + str(result))
