import functools

#file handling
file = open("Day 13.txt", "r")
data = file.read()
file.close()

#creazione lista coppie
data = data.split("\n\n")
couples = []
for couple in data:
    couple = couple.split("\n")
    couples.append([[],[]])
    exec("couples[-1][0] = " + couple[0])
    exec("couples[-1][1] = " + couple[1])

#creazione comparatore coppia
def compare(couple):
    if type(couple[0]) == int and type(couple[1]) == int:
        return couple[1] - couple[0]
    elif type(couple[0]) == list and type(couple[1]) == list:
        for i in range(min(len(couple[0]),len(couple[1]))):
            if compare([couple[0][i],couple[1][i]]) != 0:
                return compare([couple[0][i],couple[1][i]])
        return len(couple[1]) - len(couple[0])
    elif type(couple[0]) == list:
        return compare([couple[0],[couple[1]]])
    return compare([[couple[0]],couple[1]])

result = 0
for i in range(len(couples)):
    if compare(couples[i]) > 0:
        result += i+1

#stampa risultato 1
print("Parte 1: " + str(result))

#creazione lista pacchetti
packets = []
for couple in couples:
    packets.append(couple[0])
    packets.append(couple[1])
packets.append([[2]])
packets.append([[6]])

#creazione comparatore coppia adatto a .sort()
def comp(a, b):
    return -compare([a, b])

#calcolo risultato
packets.sort(key=functools.cmp_to_key(comp))
result = 1
for i in range(len(packets)):
    if packets[i] == [[2]]:
        result *= (i+1)
    elif packets[i] == [[6]]:
        result *= (i+1)

#stampa risultato 2
print("Parte 2: " + str(result))

    


            
        
            















            
