"""Parsing"""
#file handling
file = open("Day 8.txt", "r")
data = file.read()
file.close()
#data è una lista di righe che a loro volta sono liste di 2 elementi,
#input dei wires e output generati, ognuno lista di stringhe
data = data.splitlines()
for i in range(len(data)):
    data[i] = data[i].split("|")
    for j in range(len(data[i])):
        data[i][j] = data[i][j].split(" ")
        while '' in data[i][j]:
            data[i][j].remove('')


"""Parte 1"""
counter = 0
for line in data:
    for out in line[1]:
        #se sono 1, 7, 4, o 8
        if len(out) == 2 or len(out) == 3 or len(out) == 4 or len(out) == 7:
            counter += 1
print(counter)


"""Parte 2"""
def FindOrder(inp): #crea mappa tra input ricevuti e voluti
    order = [] #contiene in ordine le lettere mappate a a,b....g
    for i in range(7):
        order.append(0)
        
    #calcolo posizione a confrontando 1 e 7
    for string in inp:
        if len(string) == 2:
            str_1 = string
        elif len(string) == 3:
            str_2 = string
    for let in str_2:
        if let not in str_1:
            order[0] = let

    #calcolo posizioni c e f confrontando 1 e 6
    for string in inp:
        if len(string) == 6 and (str_1[0] not in string or str_1[1] not in string):
            str_2 = string
    for let in str_1:
        if let not in str_2:
            order[2] = let
        else:
            order[5] = let

    #calcolo posizioni d e b confrontando 4 e 0
    for string in inp:
        if len(string) == 4:
            str_1 = string
    b_d = ""
    for let in str_1:
        if let != order[2] and let != order[5]:
            b_d = b_d + let
    for string in inp:
        if len(string) == 6 and (b_d[0] not in string or b_d[1] not in string):
            str_2 = string
    for let in b_d:
        if let not in str_2:
            order[3] = let
        else:
            order[1] = let

    #calcolo posizioni e e g controllando 8 e 9
    for string in inp:
        if len(string) == 7:
            str_1 = string
    e_g = str_1
    for elem in order:
        if elem != 0:
            e_g = e_g.replace(elem,"")
    for string in inp:
        if len(string) == 6 and (e_g[0] not in string or e_g[1] not in string):
            str_2 = string
    for let in e_g:
        if let not in str_2:
            order[4] = let
        else:
            order[6] = let
    return order

def Num(inp, order): #trova il valore di un numero dagli input
    if len(inp) == 2:
        return 1
    if len(inp) == 3:
        return 7
    if len(inp) == 4:
        return 4
    if len(inp) == 7:
        return 8
    if len(inp) == 6: 
        if order[3] not in inp:
            return 0
        if order[2] not in inp:
            return 6
        return 9
    if order[1] in inp:
        return 5
    if order[4] in inp:
        return 2
    return 3

#calcolo risultato
total = 0
for line in data:
    order = FindOrder(line[0])
    current = 0
    for i in range(len(line[1])):
        current += 10**(len(line[1])-i-1) * Num(line[1][i], order)
    total += current
print(total)












    



