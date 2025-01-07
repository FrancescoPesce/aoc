"""Parsing"""
#file handling
file = open("Day 19.txt", "r")
data = file.read()
file.close()

#scanners è una lista di beacons, che sono liste di [x, y, z]
scanners = [[]]
data = data.splitlines()
i = 0
for line in data:
    if line != "":
        if line[1] != "-":
            line = line.split(",")
            scanners[i].append([int(line[0]),int(line[1]),int(line[2])])
    else:
        i += 1
        scanners.append([])


"""Funzioni utili"""
#verse: 0=counterclockwise, 1=clockwise
def rotate(b, axis, verse):
    if axis == "x":
        if verse == 0:
            for i in range(len(b)):
                b[i] = [b[i][0], -b[i][2], b[i][1]]
        else:
            for i in range(len(b)):
                b[i] = [b[i][0], b[i][2], -b[i][1]]
    elif axis == "y":
        if verse == 0:
            for i in range(len(b)):
                b[i] = [b[i][2], b[i][1], -b[i][0]]
        else:
            for i in range(len(b)):
                b[i] = [-b[i][2], b[i][1], b[i][0]]
    else:
        if verse == 0:
            for i in range(len(b)):
                b[i] = [-b[i][1], b[i][0], b[i][2]]
        else:
            for i in range(len(b)):
                b[i] = [b[i][1], -b[i][0], b[i][2]]

#scelti due beacon rispetto ai due scanner, trasled è una lista delle
#coordinate dei beacon del secondo scanner se i beacon scelti sono nella
#stessa posizione, pos è la posizione del secondo scanner
def FindTrasled(scan2, b1, b2):
    diff = [b2[0]-b1[0], b2[1]-b1[1], b2[2]-b1[2]]
    trasled = []
    for b in scan2:
        trasled.append([b[0]-diff[0], b[1]-diff[1], b[2]-diff[2]])
    return trasled, diff

#ritorna le posizioni dei beacons di scan2 rispetto a scan1 e la posizione
#di scan2 rispetto a scan1 se overlappano, altrimenti None, None
def overlapping(scan1, scan2, n=12):
    #looking towards +x
    for i in range(4):
        for beacon2 in scan2:
            for beacon1 in scan1:
                trasled, pos = FindTrasled(scan2, beacon1, beacon2)
                count = 0
                for b1 in scan1:
                    for b2 in trasled:
                        if b1 == b2:
                            count += 1
                if count >= n:
                    return trasled, pos
        rotate(scan2, "x", 0)
    #looking towards -x
    rotate(scan2, "z", 0)
    rotate(scan2, "z", 0)
    for i in range(4):
        for beacon2 in scan2:
            for beacon1 in scan1:
                trasled, pos = FindTrasled(scan2, beacon1, beacon2)
                count = 0
                for b1 in scan1:
                    for b2 in trasled:
                        if b1 == b2:
                            count += 1
                if count >= n:
                    return trasled, pos
        rotate(scan2, "x", 0)
    #looking towards +y
    rotate(scan2, "z", 1)
    for i in range(4):
        for beacon2 in scan2:
            for beacon1 in scan1:
                trasled, pos = FindTrasled(scan2, beacon1, beacon2)
                count = 0
                for b1 in scan1:
                    for b2 in trasled:
                        if b1 == b2:
                            count += 1
                if count >= n:
                    return trasled, pos
        rotate(scan2, "y", 0)
    #looking towards -y
    rotate(scan2, "z", 0)
    rotate(scan2, "z", 0)
    for i in range(4):
        for beacon2 in scan2:
            for beacon1 in scan1:
                trasled, pos = FindTrasled(scan2, beacon1, beacon2)
                count = 0
                for b1 in scan1:
                    for b2 in trasled:
                        if b1 == b2:
                            count += 1
                if count >= n:
                    return trasled, pos
        rotate(scan2, "y", 0)
    #looking towards +z
    rotate(scan2, "x", 0)
    for i in range(4):
        for beacon2 in scan2:
            for beacon1 in scan1:
                trasled, pos = FindTrasled(scan2, beacon1, beacon2)
                count = 0
                for b1 in scan1:
                    for b2 in trasled:
                        if b1 == b2:
                            count += 1
                if count >= n:
                    return trasled, pos
        rotate(scan2, "z", 0)
    #looking towards -z
    rotate(scan2, "y", 0)
    rotate(scan2, "y", 0)
    for i in range(4):
        for beacon2 in scan2:
            for beacon1 in scan1:
                trasled, pos = FindTrasled(scan2, beacon1, beacon2)
                count = 0
                for b1 in scan1:
                    for b2 in trasled:
                        if b1 == b2:
                            count += 1
                if count >= n:
                    return trasled, pos
        rotate(scan2, "z", 0)
    return None, None


"""Part 1"""
#riconosce le posizioni degli scanners e li ruota e trasla
found = [scanners[0]]
found_ind = [0]
found_pos = [[0,0,0]]
while len(found_ind) != len(scanners):
    new = False
    for i in range(len(scanners)):
        if i not in found_ind and not new:
            for scan1 in found:
                if not new:
                    distances, pos = overlapping(scan1, scanners[i])
                    if distances != None:
                        found.append(distances)
                        found_ind.append(i)
                        new = True
                        found_pos.append(pos)

#conta i beacons
beacons = set()
for scanner in found:
    for beacon in scanner:
        beacons.add(tuple(beacon))
print(len(beacons))


"""Part 2"""
#trova la massima distanza tra scanners
max_dist = -1
for s1 in found_pos:
    for s2 in found_pos:
        distance = abs(s1[0]-s2[0]) + abs(s1[1]-s2[1]) + abs(s1[2]-s2[2])
        if distance > max_dist:
            max_dist = distance
print(max_dist)





                            


                                            
                    























