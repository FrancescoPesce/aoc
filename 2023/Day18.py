#get the input
with open("Day18.txt", "r") as f:
    data = f.readlines()
data = data[:-1]

#get a list of triples (direction, length, color)
instructions = [(line[0], int(line.split(" ")[1]), line.split(" ")[2][2:-2]) for line in data]

#define a function to get twice the area of a polygon (working for convex polygons)
def twice_area(segments): return abs(sum(x0*y1 - x1*y0 for ((x0, y0), (x1, y1)) in segments)) 

#define a function to get the area inside the trench
def calculate_area(instructions):
    #create the trench as a list of segments
    trench = []
    curr_i = 0
    curr_j = 0
    perimeter = 0
    for instruction in instructions:
        curr_dir = instruction[0]
        length = instruction[1]
        match curr_dir:
            case "U":
                trench.append(((curr_i,curr_j), (curr_i-length,curr_j)))
                curr_i -= length
            case "D":
                trench.append(((curr_i,curr_j), (curr_i+length,curr_j)))
                curr_i += length
            case "R":
                trench.append(((curr_i,curr_j), (curr_i,curr_j+length)))
                curr_j += length
            case _:
                trench.append(((curr_i,curr_j), (curr_i,curr_j-length)))
                curr_j -= length
        perimeter += length

    #get the area inside the trench
    return (twice_area(trench) + perimeter) // 2 + 1

"""Part 1"""
#get a list of tuples (direction, length)
first_instructions = [(line[0], line[1]) for line in instructions]

#print the result
print("Part 1: " + str(calculate_area(first_instructions)))



"""Part 2"""
#get a list of tuples (direction, length) from the colors
directions = ["R", "D", "L", "U"]
second_instructions = [(directions[int(line[2][-1])],int(line[2][:-1],16)) for line in instructions]

#print the result
print("Part 2: " + str(calculate_area(second_instructions)))
