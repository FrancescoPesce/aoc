"""Parsing"""
#file handling
file = open("Day 12.txt", "r")
data = file.read()
file.close()

#caves = lista di caves con start all'inizio e end alla fine
data = data.splitlines()
for i in range(len(data)):
    data[i] = data[i].split("-")
caves = ["start"]
for line in data:
    for cave in line:
        if cave != "end" and cave not in caves:
            caves.append(cave)
caves.append("end")

#links = lista di liste di tre elementi, al primo elemento il nome della cave,
#al secondo la lista delle caves grandi a cui è collegata,
#al terzo la la lista delle caves piccole a cui è collegata
links = []
for cave in caves:
    links.append([cave,[],[]])
    for line in data:
        if line[0] == cave:
            if line[1] == line[1].lower():
                links[-1][2].append(line[1])
            else:
                links[-1][1].append(line[1])
        elif line[1] == cave:
            if line[0] == line[0].lower():
                links[-1][2].append(line[0])
            else:
                links[-1][1].append(line[0])

                
"""Parts 1 and 2"""
#counts how many paths go from start to "end", visited is the list of lowercase
#caves that have been visited since "start", if double is set to 1, one small
#cave can be visited again
def CountPaths(start, visited, double):
    i = caves.index(start)
    counter = 0
    
    for cave in links[i][1]:
        counter += CountPaths(cave, visited, double)
    for cave in links[i][2]:
        if cave == "end":
            counter += 1
        else:
            if cave not in visited:
                counter += CountPaths(cave, visited + [cave], double)
            elif cave != "start" and double == 1:
                counter += CountPaths(cave, visited, 0)

    return counter

print(CountPaths("start", ["start"], 0))
print(CountPaths("start", ["start"], 1))
            
















                


    



