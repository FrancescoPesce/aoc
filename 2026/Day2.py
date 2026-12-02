"""Parse the input."""

with open("Day2.txt", "r") as f:
    program = f.read().splitlines()[0]
waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


""" Part 1. """
# Move the rebot.
distance = 0
for instr in program:
    movement = (waypoints[instr] - (distance % len(waypoints))) % len(waypoints)
    if movement == 0:  # Fix for same waypoint twice.
        movement = len(waypoints)
    distance += movement

print("Part 1: " + str(distance))


""" Part 2. """
# Count waypoints occurrences in the program.
counts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
for waypoint in program:
    counts[waypoint] += 1

# Move the robot.
# Choose all reds.
distance = 0
distance += 6 * counts["r"]
# Choose all violets, than blue, etc.
for color in ["v", "b", "g", "y", "o"]:
    if counts[color] > 0:
        prev_offset = distance % len(waypoints)
        if prev_offset == 0:
            prev_offset = len(waypoints)
        distance += len(waypoints) + waypoints[color] - prev_offset
        distance += 6 * (counts[color] - 1)

print("Part 2: " + str(distance))
