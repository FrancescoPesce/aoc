"""Parse the input."""

with open("Day5.txt", "r") as f:
    buttons = f.read().splitlines()[0].split(" ")
buttons = [button[1:-1] for button in buttons]


"""Helper functions."""


def press_button(before, button):
    if button == "bksp":
        after = str(before)[:-1]
        if after == "":
            after = "0"
    elif button == "oct":
        after = oct(before)[2:]
    elif button[0] == "*":
        after = before * int(button[1:])
    elif button[0] == "/":
        after = before // int(button[1:])
    elif "->" in button:
        old_num = button[: button.index("-")]
        new_num = button[button.index("-") + 2 :]
        after = str(before).replace(old_num, new_num)
    else:
        after = str(before)
        if after == "0":
            after = ""
        after += button
    return int(after)


""" Part 1. """
# Check reacheable states after at most 3 presses.
reacheable = {0}
old_reacheable = {0}
for _ in range(3):
    new_reacheable = set()  # Only check newly reacheable states each time.
    for button in buttons:
        for old_state in old_reacheable:
            new_state = press_button(old_state, button)
            if new_state not in reacheable:
                new_reacheable.add(new_state)
    reacheable = reacheable.union(new_reacheable)
    old_reacheable = new_reacheable

# Sum reacheable states.
total = 0
for state in reacheable:
    total += state
print("Part 1: " + str(total))


""" Part 2. """
# Remove states from part 1 over 4 digits.
for state in reacheable:
    if state >= 10000:
        reacheable.remove(state)
for state in old_reacheable:
    if state >= 10000:
        old_reacheable.remove(state)

# Check reacheable states until convergence.
while len(old_reacheable) != 0:
    new_reacheable = set()  # Only check newly reacheable states each time.
    for button in buttons:
        for old_state in old_reacheable:
            new_state = press_button(old_state, button)
            if new_state < 10000 and new_state not in reacheable:
                new_reacheable.add(new_state)
    reacheable = reacheable.union(new_reacheable)
    old_reacheable = new_reacheable

# Sum reacheable states.
total = 0
for state in reacheable:
    total += state
print("Part 2: " + str(total))
