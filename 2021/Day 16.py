"""Parsing"""
#file handling
file = open("Day 16.txt", "r")
data = file.read()
file.close()

#packet è l'input tradotto in binario
packet = bin(int(data, 16))[2:]
packet = (4*len(data)-len(packet))*"0" + packet


"""Funzioni ricorsive"""
#trasforma un pack in una lista version, type, value, tot, l id, length, sub_packs
def translate(pack):
    lst = []
    lst.append(int(pack[:3], 2)) #version 0
    lst.append(int(pack[3:6], 2)) #type 1

    if lst[1] == 4:
        lst.append(0) #value 2
        ind = 6
        while pack[ind] != "0":
            lst[2] *= 16
            lst[2] += int(pack[ind+1:ind+5], 2)
            ind = ind + 5
        lst[2] *= 16
        lst[2] += int(pack[ind+1:ind+5], 2)
        ind = ind + 5
        lst.append(ind) #tot 3
    else:
        lst.append(None) #value 2
        lst.append(0) #tot 3
        lst.append(int(pack[6], 2)) #length id 4
        lst.append(0) #length 5 
        lst.append([]) #sub_pacs 6
        if lst[4] == 0:
            lst[5] = int(pack[7:22], 2)
            lst[3] = 22+lst[5]
            analized = 0
            while analized < lst[5]:
                lst[6].append(translate(pack[22+analized:]))
                analized += lst[6][-1][3]
        else:
            lst[5] = int(pack[7:18], 2)
            lst[3] = 18

            for i in range(lst[5]):
                lst[6].append(translate(pack[lst[3]:]))
                lst[3] += lst[6][-1][3]

    return lst


#return sum of versions of pack and sub_packs of any order (after translation)
def sum_version(pack):
    count = pack[0]
    if pack[2] == None:
        for p in pack[6]:
            count += sum_version(p)
    return count


#return value after calculations of a pack (after translation)
def calculate(pack):
    if pack[1] == 0:
        count = 0
        for p in pack[6]:
            count += calculate(p)
    elif pack[1] == 1:
        count = 1
        for p in pack[6]:
            count *= calculate(p)
    elif pack[1] == 2:
        count = -1
        for p in pack[6]:
            if calculate(p) < count or count == -1:
                count = calculate(p)
    elif pack[1] == 3:
        count = -1
        for p in pack[6]:
            if calculate(p) > count:
                count = calculate(p)
    elif pack[1] == 4:
        count = pack[2]
    elif pack[1] == 5:
        if calculate(pack[6][0]) > calculate(pack[6][1]):
            count = 1
        else:
            count = 0
    elif pack[1] == 6:
        if calculate(pack[6][0]) < calculate(pack[6][1]):
            count = 1
        else:
            count = 0
    else:
        if calculate(pack[6][0]) == calculate(pack[6][1]):
            count = 1
        else:
            count = 0
    return count
    

"""Part 1"""
packet = translate(packet)
print(sum_version(packet))


"""Part 2"""
print(calculate(packet))
    






    

            






    
    
    





