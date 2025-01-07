import math
#file handling
file = open("Day 20.txt", "r")
data = file.read()
file.close()

#data = "1\n2\n-3\n3\n-2\n0\n4\n"

#creazione lista numeri iniziali: tupla con posizione iniziale e numero per rendere univoci numeri uguali
data = data.split("\n")
data.pop(-1)
start_numbers = []
for i in range(len(data)):
    start_numbers.append((i,int(data[i])))
    if int(data[i]) == 0:
        start = (i, int(data[i]))

#spostamento numeri
def move():
    for i in range(len(start_numbers)):
        pos = numbers.index(start_numbers[i])
        numbers.remove(start_numbers[i])
        new_pos = (pos+start_numbers[i][1]) % (len(start_numbers)-1)
        numbers.insert(new_pos, start_numbers[i])

#calcolo risultato 1
numbers = start_numbers.copy()
move()
result = numbers[(numbers.index(start)+1000)%len(numbers)][1]+numbers[(numbers.index(start)+2000)%len(numbers)][1]+numbers[(numbers.index(start)+3000)%len(numbers)][1]

#stampa risultato 1
print("Parte 1: " + str(result))

#applicazione decryption key
for i in range(len(start_numbers)):
    start_numbers[i] = (start_numbers[i][0], start_numbers[i][1]*811589153)

#calcolo risultato 2
numbers = start_numbers.copy()
for _ in range(10):
    move()
result = numbers[(numbers.index(start)+1000)%len(numbers)][1]+numbers[(numbers.index(start)+2000)%len(numbers)][1]+numbers[(numbers.index(start)+3000)%len(numbers)][1]

#stampa risultato 2
print("Parte 2: " + str(result))



