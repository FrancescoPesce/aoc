#get the input
with open("Day3.txt", "r") as f:
    data = f.readlines()
data = data[:-1]
data = [line[:-1] for line in data]

#add a "." padding
data = ["." + line + "." for line in data]
data.insert(0, "."*len(data[0]))
data.append("."*len(data[0]))

#get a dictionary of starting positions of numbers in the input with their number of digits and a dictionary with the same keys and the numbers' values
lengths = {}
values = {}
for i, line in enumerate(data):
    handling_number = False
    number = 0
    length = 0
    for j, char in enumerate(line):
        if char.isdigit():
            length += 1
            handling_number = True
            number = 10*number + int(char)
        else:
            if handling_number:
                lengths[(i,j-length)] = length
                values[(i,j-length)] = number
            handling_number = False
            number = 0
            length = 0

"""Part 1"""
#get a dictionary of starting positions of numbers and their neighbours
neighbours = {}
for position in values:
    neighs = [(position[0],position[1]-1), (position[0],position[1]+lengths[position])]
    for j in range(position[1]-1, position[1]+lengths[position]+1):
        neighs.append((position[0]-1, j))
        neighs.append((position[0]+1, j))
    neighbours[position] = neighs

#main loop
total = 0
for number in neighbours:
    for neigh in neighbours[number]:
        char = data[neigh[0]][neigh[1]]
        if not char.isdigit() and char != ".":
            total += values[number]
            break

#print the result
print("Part 1: " + str(total))



"""Part 2"""
#get a list of coordinates of "*" symbols
stars = []
for i, line in enumerate(data):
    for j, char in enumerate(line):
        if char == "*":
            stars.append((i,j))
            
#get a dictonary of positions in data with a number and the starting coordinates of the number
numbers = {}
for coord in values:
    for j in range(coord[1], coord[1]+lengths[coord]):
        numbers[(coord[0], j)] = coord

#main loop
total = 0
for star in stars:
    neighbours = [(star[0]-1,star[1]-1), (star[0]-1,star[1]), (star[0]-1,star[1]+1), (star[0],star[1]-1), (star[0],star[1]), (star[0],star[1]+1), (star[0]+1,star[1]-1), (star[0]+1,star[1]), (star[0]+1,star[1]+1)]
    found_numbers = []
    for neigh in neighbours:
        if neigh in numbers:
            number = numbers[neigh]
            if number not in found_numbers:
                found_numbers.append(number)
    if len(found_numbers) == 2:
        total += values[found_numbers[0]]*values[found_numbers[1]]
        
#print the result
print("Part 2: " + str(total))
