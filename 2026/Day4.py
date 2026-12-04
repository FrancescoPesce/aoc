import math

"""Parse the input."""

with open("Day4.txt", "r") as f:
    instructions = f.read().splitlines()


"""Helper functions."""


def get_min_pattern_length(instruction):
    instruction_length = len(instruction)

    # Check all possible pattern lengths, in order.
    for pattern_length in range(1, instruction_length + 1):
        # Split the instruction in many pattern-length pieces.
        partial_pattern = list(
            "?" * pattern_length
        )  # Save partial pattern requirements.

        ok = True
        for i in range(math.ceil(instruction_length / pattern_length)):
            current_piece = instruction[
                i * pattern_length : min((i + 1) * pattern_length, instruction_length)
            ]
            for j in range(len(current_piece)):
                if current_piece[j] != "?":
                    if (
                        partial_pattern[j] != "?"
                        and current_piece[j] != partial_pattern[j]
                    ):
                        ok = False
                        break
                    partial_pattern[j] = current_piece[j]
            if not ok:
                break

        if ok:
            return pattern_length

    assert False


""" Part 1. """
total = 0
for instr in instructions:
    total += get_min_pattern_length(instr)

print("Part 1: " + str(total))


""" Part 2. """
instruction = ""
for instr in instructions:
    instruction += instr

print("Part 2: " + str(get_min_pattern_length(instruction)))
