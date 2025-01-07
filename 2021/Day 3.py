"""Parsing"""
file = open("Day 3.txt", "r")
data = file.read()
file.close()

#creazione lista values di interi decimali e di length numero di cifre binarie
values = data.splitlines()
length = 0
for i in range(len(values)):
    if len(values[i]) > length:
        length = len(values[i])
    values[i] = int(values[i], 2)


"""Funzione utile"""
def FindMostCommon(lst, size, favourite):
    occurrences = []
    for i in range(size):
        occurrences.append(0)
    #calcolo di numero di occorrenze di ogni bit
    for element in lst:
        for i in range(size):
            occurrences[i] += int((element & 2**i)/(2**i))
    #calcolo più comune
    for i in range(len(occurrences)):
        if 2*occurrences[i] > len(lst):
            occurrences[i] = 1
        elif 2*occurrences[i] == len(lst):
            if favourite == 1:
                occurrences[i] = 1
            elif favourite == 0:
                occurrences[i] = 0
            else:
                print("Problema mal posto")
        else:
            occurrences[i] = 0
    return occurrences



"""Parte 1"""
commons = FindMostCommon(values, length, -1)
#calcolo gamma e epsilon
gamma = 0
epsilon = 0
for i in range(length):
    if commons[i] == 1:
        gamma += 2**i
    else:
        epsilon += 2**i
        
print(gamma*epsilon)



"""Parte 2"""
old_oxygen_list = values.copy()
old_co2_list = values.copy()
new_oxygen_list = []
new_co2_list = []
oxygen_commons = []
co2_commons = []
oxygen_done = False
co2_done = False
for i in range(length):
    if not oxygen_done:
        #creazione lista più comuni per l'ossigeno
        oxygen_commons = FindMostCommon(old_oxygen_list, length, 1)
        #eliminazione elementi poco comuni
        for element in old_oxygen_list:
            if (oxygen_commons[length-1-i] == 1 and int((element & 2**(length-1-i))/2**(length-1-i)) == 1) or \
               (oxygen_commons[length-1-i] == 0 and int((element & 2**(length-1-i))/2**(length-1-i)) == 0):
                new_oxygen_list.append(element)
        old_oxygen_list = new_oxygen_list.copy()
        new_oxygen_list = []
        if len(old_oxygen_list) == 1:
            oxygen_done = True
            oxygen = old_oxygen_list[0]
    if not co2_done:
        #creazione lista più comuni per la co2
        co2_commons = FindMostCommon(old_co2_list, length, 1)
        #eliminazione elementi poco comuni
        for element in old_co2_list:
            if (co2_commons[length-1-i] == 0 and int((element & 2**(length-1-i))/2**(length-1-i)) == 1) or \
               (co2_commons[length-1-i] == 1 and int((element & 2**(length-1-i))/2**(length-1-i)) == 0):
                new_co2_list.append(element)
        old_co2_list = new_co2_list.copy()
        new_co2_list = []
        if len(old_co2_list) == 1:
            co2_done = True
            co2 = old_co2_list[0]
print(oxygen*co2)




















    



