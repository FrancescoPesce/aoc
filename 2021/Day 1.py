#file handling
file = open("Day 1.txt", "r")
lines = []

newline = file.readline()
newlinelist = newline.split("\n")
while newline != '':
    lines.append(int(newlinelist[0]))
    newline = file.readline()
    newlinelist = newline.split("\n")
file.close()

#calculation
def PartOne():
    increases = 0
    for i in range(1, len(lines)):
        if lines[i] > lines[i-1]:
            increases += 1
    return increases

#calculation
def PartTwo():
    increases = 0
    old_sum = lines[0] + lines[1] + lines[2]
    for i in range(3, len(lines)):
        new_sum = lines[i-2] + lines[i-1] + lines[i]
        if new_sum > old_sum:
            increases += 1
        old_sum = new_sum
    return increases

print(PartOne())
print(PartTwo())




