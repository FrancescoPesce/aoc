#file handling
file = open("Day 14.txt", "r")
data = file.read()
file.close()

#poly = stringa con polimero iniziale
data = data.splitlines()
poly = data.pop(0)
data.pop(0)

#rules e couples = dict con ogni coppia come key e rispettivamente la lettera
#da inserire e il numero di occorrenze come value
rules = {}
couples = {}
for line in data:
    line = line.split(" -> ")
    rules[line[0]] = line[1]
    couples[line[0]] = 0

#inizializzazione del numero di coppie presenti in poly
for i in range(1,len(poly)):
    couples[poly[i-1]+poly[i]] += 1

#calcolo occorrenze
def get_result():
    couples = old_couples.copy()
    
    #calcolo numero di lettere presenti
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    counter = {}
    for i in range(len(letters)):
        counter[letters[i]] = 0
    for couple in couples.keys():
        counter[couple[0]] += couples[couple]
    counter[poly[-1]] += 1

    #calcolo massimo e minimo numero di occorrenze
    max_count = -1
    min_count = -1
    for value in counter.values():
        if value != 0:
            if value > max_count:
                max_count = value
            if value < min_count or min_count == -1:
                min_count = value
                
    print(max_count-min_count)

#update delle coppie
old_couples = couples
new_couples = old_couples.copy()
for step in range(40):
    if step == 10:
        get_result()
    for couple in old_couples.keys():
        new_couples[couple[0]+rules[couple]] += old_couples[couple]
        new_couples[rules[couple]+couple[1]] += old_couples[couple]
        new_couples[couple] -= old_couples[couple]
    old_couples = new_couples.copy()  

get_result()
