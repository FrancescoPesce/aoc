import math
#file handling
file = open("Day 15.txt", "r")
data = file.read()
file.close()

#manipolazione input
data = data.split("\n")
data.pop(-1)
for i in range(len(data)):
    current = data[i].split(":")
    data[i] = ((int(current[0][current[0].index("x")+2:current[0].index(",")]),int(current[0][current[0].index("y")+2:])), \
               (int(current[1][current[1].index("x")+2:current[1].index(",")]),int(current[1][current[1].index("y")+2:])))

#funzione che calcola numero di posizioni dove non può esserci un beacon in target_y se max_x = None e
#lista intervalli dove non può esserci hidden in target_y se max_x = x dopo cui impossibile avere beacon
def impossible(target_y, max_x):
    #creazione lista posizioni no beacon
    beaconless = []
    for line in data:
        beacon_dis = abs(line[0][0]-line[1][0])+abs(line[0][1]-line[1][1])
        y_dis = abs(target_y-line[0][1])
        if y_dis <= beacon_dis:
            if max_x == None:
                if line[1][1] != target_y:
                    beaconless.append((line[0][0]-(beacon_dis-y_dis),line[0][0]+(beacon_dis-y_dis)))
                else:
                    if line[1][0] > line[0][0]-(beacon_dis-y_dis):
                        beaconless.append((line[0][0]-(beacon_dis-y_dis),line[1][0]-1))
                    if line[1][0] < line[0][0]+(beacon_dis-y_dis):
                        beaconless.append((line[1][0]+1,line[0][0]+(beacon_dis-y_dis)))
            else:
                beaconless.append((line[0][0]-(beacon_dis-y_dis),line[0][0]+(beacon_dis-y_dis)))
    if max_x != None:
        beaconless.append((max_x-1,math.inf))        

    #riduzione lista posizioni no beacon
    old_length = 0
    while old_length != len(beaconless):
        old_length = len(beaconless)
        found = False
        for item in beaconless:
            if found:
                break
            for item2 in beaconless:
                if found:
                    break
                if item != item2:
                    if (item[0] <= item2[0] and item[1] >= item2[0]) or (item2[0] <= item[0] and item2[1] >= item[0]):
                        beaconless.remove(item)
                        beaconless.remove(item2)
                        beaconless.append((min(item[0],item2[0]),max(item[1],item2[1])))
                        found = True

    #calcolo risultato
    if max_x == None:
        result = 0
        for line in beaconless:
            result += line[1] - line[0] + 1
        return result
    return beaconless

#stampa risultato 1
print("Parte 1: " + str(impossible(2000000, None)))

#calcolo risultato 2
max_y = 4000000
for y in range(0, max_y+1):
    pos = impossible(y, max_y)
    if len(pos) != 1 or pos[0][0] > 0 or pos[0][1] != math.inf:
        if len(pos) != 1:
            result = (pos[0][1]+1,y)
            break
        elif pos[0][0] > 0:
            result = (pos[0][0]-1,y)
            break
        elif pos[0][1] != math.inf:
            result = (pos[0][1]+1,y)
            break
result = result[0]*max_y+result[1]

#stampa risultato 2
print("Parte 2: " + str(result))









            
