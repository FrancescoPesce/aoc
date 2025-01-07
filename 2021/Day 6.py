spawn_time = 7
delay = 2
days = 80
days_2 = 256

"""Parsing"""
#file handling
file = open("Day 6.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split(",")
for i in range(len(data)):
    data[i] = int(data[i])

#creazione lista pesci fish[i] = num pesci con i giorni da uno unovo spawn
fish = []
for i in range(spawn_time+delay):
    fish.append(data.count(i))


"""Parte 1"""
#ogni giorno viene rimosso il primo elemento facendo slidare la lista a sinistra
#l'elemento rimosso viene aggiunto ai pesci nuovi e ai pesci con 6 giorni
for i in range(days):
    new_fish = fish.pop(0)
    fish.append(new_fish)
    fish[spawn_time-1] += new_fish
    
#conta i pesci
number_fish = 0
for day in fish:
    number_fish += day
    
print(number_fish)


"""Parte 2"""
#uguale a parte 1 per altri giorni
for i in range(days_2-days):
    new_fish = fish.pop(0)
    fish.append(new_fish)
    fish[spawn_time-1] += new_fish

#conta i pesci
number_fish = 0
for day in fish:
    number_fish += day

print(number_fish)













    



