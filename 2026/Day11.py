"""Parse the input."""

with open("Day11.txt", "r") as f:
    program = f.read().splitlines()


""" Part 1. """
# Run the program.
env = {"acc": 2026}

for line in program:
    assert line[:6] == "acc = "
    if "if" in line:
        statement, if_clause = line.split("if")
        if eval(if_clause, globals(), env):
            exec(statement, globals(), env)
    else:
        exec(line, globals(), env)

print("Part 1: " + str(env["acc"]))


""" Part 2. """


# Return valid and invalid subranges based on if they meet the if clause.
def check_if(value_range, inequality, if_constant):
    if (inequality == ">" and value_range[0] > if_constant) or (
        inequality == "<" and value_range[1] < if_constant
    ):
        # All met.
        return (value_range, None)
    elif (inequality == ">" and value_range[1] < if_constant) or (
        inequality == "<" and value_range[0] > if_constant
    ):
        # All not met.
        return (None, value_range)
    else:
        # Mix.
        if inequality == ">":
            return ((if_constant + 1, value_range[1]), (value_range[0], if_constant))
        else:
            return ((value_range[0], if_constant - 1), (if_constant, value_range[1]))


def merge_ranges(range_1, range_2):
    if range_1[0] > range_2[1] + 1 or range_1[1] + 1 < range_2[0]:
        return [range_1, range_2]
    return [(min(range_1[0], range_2[0]), max(range_1[1], range_2[1]))]


# Run the program in reverse.
acc_ranges = [(2026, 2026)]
for i, line in enumerate(reversed(program)):
    if "if" in line:
        # Parse the line.
        statement, if_clause = line.split("if")
        if statement[6:9] == "acc":
            sign = 1
            assert " + " in statement
            constant = int(statement.split(" + ")[-1])
        else:
            sign = -1
            assert " - " in statement
            constant = int(statement.split(" = ")[-1].split(" - ")[0])
        if " > " in if_clause:
            inequality = ">"
            if_constant = int(if_clause.split(" > ")[-1])
        else:
            assert " < " in if_clause
            inequality = "<"
            if_constant = int(if_clause.split(" < ")[-1])

        new_acc_ranges = []
        for i, acc_range in enumerate(acc_ranges):
            # Reverse the unconditional statement.
            new_acc_1 = (acc_range[0] - constant) * sign
            new_acc_2 = (acc_range[1] - constant) * sign
            if new_acc_1 > new_acc_2:
                transformed_range = (new_acc_2, new_acc_1)
            else:
                transformed_range = (new_acc_1, new_acc_2)

            split_ranges = []
            # Verify if the if statement applies to the transformed range.
            valid_range, _ = check_if(transformed_range, inequality, if_constant)

            if valid_range is not None:
                split_ranges.append(valid_range)

            # Verify if the if statement applies to the original range.
            _, new_invalid_range = check_if(acc_range, inequality, if_constant)
            if new_invalid_range is not None:
                split_ranges.append(new_invalid_range)

            new_acc_ranges += split_ranges

        # Merge ranges.
        new_acc_ranges.sort()
        merged_ranges = []
        skip_indices = []
        for i in range(len(new_acc_ranges)):
            if i in skip_indices:
                continue
            partial = new_acc_ranges[i]
            for j in range(i + 1, len(new_acc_ranges)):
                new_partial = merge_ranges(partial, new_acc_ranges[j])
                if len(new_partial) == 1:
                    partial = new_partial[0]
                    skip_indices.append(j)
                else:
                    break
            merged_ranges.append(partial)

        acc_ranges = merged_ranges

    else:
        # Parse the line.
        if line[6:9] == "acc":
            sign = 1
            assert " + " in line
            constant = int(line.split(" + ")[-1])
        else:
            sign = -1
            assert " - " in line
            constant = int(line.split(" = ")[-1].split(" - ")[0])

        for i, acc_range in enumerate(acc_ranges):
            # Reverse the statement.
            new_acc_1 = (acc_range[0] - constant) * sign
            new_acc_2 = (acc_range[1] - constant) * sign

            # Update the ranges.
            if new_acc_1 > new_acc_2:
                new_acc_range = (new_acc_2, new_acc_1)
            else:
                new_acc_range = (new_acc_1, new_acc_2)
            acc_ranges[i] = new_acc_range

# Count valid ids.
counter = 0
for acc_range in acc_ranges:
    counter += acc_range[1] - acc_range[0] + 1

print("Part 2: " + str(counter))
