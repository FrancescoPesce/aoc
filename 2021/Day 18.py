from copy import deepcopy
from math import floor, ceil

"""Parsing"""
#file handling
file = open("Day 18.txt", "r")
data = file.read()
file.close()

#numbers è la lista di numeri in input
numbers = []
for line in data.splitlines():
    exec("lst = " + line)
    numbers.append(lst)


"""Funzioni utili"""
def add(l1, l2):
    #concatenazione delle liste
    res = [deepcopy(l1)] + [deepcopy(l2)]

    #riduzione numeri
    changed = True
    while changed:
        changed = False
        
        #esplosione
        for i1 in range(len(res)):
            if type(res[i1]) == list:
                for i2 in range(len(res[i1])):
                    if type(res[i1][i2]) == list:
                        for i3 in range(len(res[i1][i2])):
                            if type(res[i1][i2][i3]) == list:
                                for i4 in range(len(res[i1][i2][i3])):
                                    if type(res[i1][i2][i3][i4]) == list and not changed:
                                        changed = True
                                        
                                        if i4 != 0:
                                            res[i1][i2][i3][0] += res[i1][i2][i3][i4][0]
                                        elif i3 != 0:
                                            if type(res[i1][i2][0]) == int:
                                                res[i1][i2][0] += res[i1][i2][i3][i4][0]
                                            else:
                                                res[i1][i2][0][1] += res[i1][i2][i3][i4][0]
                                        elif i2 != 0:
                                            if type(res[i1][0]) == int:
                                                res[i1][0] += res[i1][i2][i3][i4][0]
                                            else:
                                                if type(res[i1][0][1]) == int:
                                                    res[i1][0][1] += res[i1][i2][i3][i4][0]
                                                else:
                                                    res[i1][0][1][1] += res[i1][i2][i3][i4][0]
                                        elif i1 != 0:
                                            if type(res[0]) == int:
                                                res[0] += res[i1][i2][i3][i4][0]
                                            else:
                                                if type(res[0][1]) == int:
                                                    res[0][1] += res[i1][i2][i3][i4][0]
                                                else:
                                                    if type(res[0][1][1]) == int:
                                                        res[0][1][1] += res[i1][i2][i3][i4][0]
                                                    else:
                                                        res[0][1][1][1] += res[i1][i2][i3][i4][0]

                                        if i4 != 1:
                                            if type(res[i1][i2][i3][1]) == int:
                                                res[i1][i2][i3][1] += res[i1][i2][i3][i4][1]
                                            else:
                                                res[i1][i2][i3][1][0] += res[i1][i2][i3][i4][1]
                                        elif i3 != 1:
                                            if type(res[i1][i2][1]) == int:
                                                res[i1][i2][1] += res[i1][i2][i3][i4][1]
                                            else:
                                                if type(res[i1][i2][1][0]) == int:
                                                    res[i1][i2][1][0] += res[i1][i2][i3][i4][1]
                                                else:
                                                    res[i1][i2][1][0][0] += res[i1][i2][i3][i4][1]
                                        elif i2 != 1:
                                            if type(res[i1][1]) == int:
                                                res[i1][1] += res[i1][i2][i3][i4][1]
                                            else:
                                                if type(res[i1][1][0]) == int:
                                                    res[i1][1][0] += res[i1][i2][i3][i4][1]
                                                else:
                                                    if type(res[i1][1][0][0]) == int:
                                                        res[i1][1][0][0] += res[i1][i2][i3][i4][1]
                                                    else:
                                                        res[i1][1][0][0][0] += res[i1][i2][i3][i4][1]
                                        elif i1 != 1:
                                            if type(res[1]) == int:
                                                res[1] += res[i1][i2][i3][i4][1]
                                            else:
                                                if type(res[1][0]) == int:
                                                    res[1][0] += res[i1][i2][i3][i4][1]
                                                else:
                                                    if type(res[1][0][0]) == int:
                                                        res[1][0][0] += res[i1][i2][i3][i4][1]
                                                    else:
                                                        if type(res[1][0][0][0]) == int:
                                                            res[1][0][0][0] += res[i1][i2][i3][i4][1]
                                                        else:
                                                            res[1][0][0][0][0] += res[i1][i2][i3][i4][1]
                                                            
                                        res[i1][i2][i3][i4] = 0

        #split
        for i1 in range(len(res)):
            if type(res[i1]) == int:
                if res[i1] > 9 and not changed:
                    changed = True
                    res[i1] = [floor(res[i1]/2),ceil(res[i1]/2)]
            else:
                for i2 in range(len(res[i1])):
                    if type(res[i1][i2]) == int:
                        if res[i1][i2] > 9 and not changed:
                            changed = True
                            res[i1][i2] = [floor(res[i1][i2]/2),ceil(res[i1][i2]/2)]
                    else:
                        for i3 in range(len(res[i1][i2])):
                            if type(res[i1][i2][i3]) == int:
                                if res[i1][i2][i3] > 9 and not changed:
                                    changed = True
                                    res[i1][i2][i3] = [floor(res[i1][i2][i3]/2),ceil(res[i1][i2][i3]/2)]
                            else:
                                for i4 in range(len(res[i1][i2][i3])):
                                    if type(res[i1][i2][i3][i4]) == int:
                                        if res[i1][i2][i3][i4] > 9 and not changed:
                                            changed = True
                                            res[i1][i2][i3][i4] = [floor(res[i1][i2][i3][i4]/2),ceil(res[i1][i2][i3][i4]/2)]

    return res

def magn(num):
    if type(num) == int:
        return num
    else:
        return magn(num[0])*3 + magn(num[1])*2


"""Part 1"""
current = numbers[0]
for i in range(1, len(numbers)):
    current = add(current, numbers[i])
print(magn(current))


"""Part 2"""
record = -1
for num1 in numbers:
    for num2 in numbers:
        if num1 != num2:
            res = add(num1, num2)
            if magn(res) > record:
                record = magn(res)
print(record)



                            


                                            
                    























