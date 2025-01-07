from math import floor, ceil

#get the input
with open("Day6.txt", "r") as f:
    data = f.readlines()
data = data[:-1]
data = [[int(item) for item in line.split(" ")[1:] if item != ""] for line in data]

#get a list of tuples of times and records
races = []
for i in range(len(data[0])):
    races.append((data[0][i], data[1][i]))

#define a function that returns the number of ways to beat the record in a race
def get_ways(race):
    #if t0 is the charging time and t the total time, distance = speed * time = t0 * (t-t0) > record
    #x*(race[0]-x) > race[1]
    #solve
    a = -1
    b = race[0]
    c = -race[1]
    t1 = (-b + (b**2-4*a*c)**0.5)/(2*a)
    t2 = (-b - (b**2-4*a*c)**0.5)/(2*a)
    #valid if charging for between t1 and t2
    #apply integrality and strict inequality
    if t1 == ceil(t1):
        t1 += 1
    else:
        t1 = ceil(t1)
    if t2 == floor(t2):
        t2 -= 1
    else:
        t2 = floor(t2)
    return t2 - t1 + 1

"""Part 1"""
#main loop
total = 1
for race in races:
    total *= get_ways(race)

#print the result
print("Part 1: " + str(total))



"""Part 2"""
#fuse times and distances
race = ["",""]
for i in range(2):
    for couple in races:
        race[i] += str(couple[i])
    race[i] = int(race[i])

#print the result
print("Part 2: " + str(get_ways(race)))

