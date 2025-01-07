#get the input
with open("Day2.txt", "r") as f:
	data = f.readlines()
data = data[:-1]
data = [line[:-1] for line in data]

#get a dictonary of games with their ids
games = {int(line.split(":")[0].split(" ")[1]): line.split(":")[1] for line in data}

#get a dictionary of lists of subgames
subgames = {num: games[num].split(";") for num in games}

#get a dictonary of lists of dictionaries of cubes per color per subgame
cubes = {}
for num in subgames:
	game = subgames[num]
	cubes[num] = []
	for subgame in game:
		cubes_dict = {"red": 0, "green":0, "blue":0}
		subgame_data = subgame.split(",")
		subgame_cubes = [subgame_datum.split(" ")[1:] for subgame_datum in subgame_data]
		for subgame_cube in subgame_cubes:
			cubes_dict[subgame_cube[1]] = int(subgame_cube[0])
		cubes[num].append(cubes_dict)

"""Part 1"""
max_red = 12
max_green = 13
max_blue = 14

#main loop
total = 0
for id in cubes:
    game = cubes[id]
    valid = True
    for subgame in game:
        if subgame["red"] > max_red or subgame["green"] > max_green or subgame["blue"] > max_blue:
            valid = False
            break
    if valid:
         total += id

#print the result
print("Part 1: " + str(total))



"""Part 2"""
#main loop
total = 0
for id in cubes:
    game = cubes[id]
    min_red = 0
    min_green = 0
    min_blue = 0
    for subgame in game:
        if subgame["red"] > min_red:
        	min_red = subgame["red"]
        if subgame["green"] > min_green:
        	min_green = subgame["green"]
        if subgame["blue"] > min_blue:
        	min_blue = subgame["blue"]
    total += min_red*min_green*min_blue

#print the result
print("Part 2: " + str(total))
