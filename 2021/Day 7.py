"""Parsing"""
#file handling
file = open("Day 7.txt", "r")
data = file.read()
file.close()

data = data.split(",")
positions = []
for num in data:
    positions.append(int(num))

"""Parti 1 e 2"""
best_fuel_1 = -1
best_fuel_2 = -1
for i in range(min(positions),max(positions)+1):
    current_1 = 0
    current_2 = 0
    for pos in positions:
        current_1 += int(abs(pos - i))
        current_2 += int(abs(pos - i)*(abs(pos - i)+1)/2)
    if best_fuel_1 == -1 or current_1 < best_fuel_1:
        best_fuel_1 = current_1
    if best_fuel_2 == -1 or current_2 < best_fuel_2:
        best_fuel_2 = current_2
print(best_fuel_1, best_fuel_2)













    



