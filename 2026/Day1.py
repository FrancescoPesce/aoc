"""Parse the input."""

with open("Day1.txt", "r") as f:
    data = f.read().splitlines()[:-1]
ids = [int(x) for x in data]
top_k = 3


""" Part 1. """
# Count occurences of each ID.
counts = {}
for id in ids:
    if id in counts:
        counts[id] += 1
    else:
        counts[id] = 1

# Get IDs per occurence count.
reverse_counts = {}
for id, occurrence in counts.items():
    if occurrence in reverse_counts:
        reverse_counts[occurrence].append(id)
    else:
        reverse_counts[occurrence] = [id]

# Get top occurrences.
occurrences = list(reverse_counts.keys())
occurrences.sort(reverse=True)


# Get most common IDs.
def get_top_id_product():
    j = 0
    i = 0
    top_ids = []
    while len(top_ids) < top_k:
        assert j < len(occurrences)
        assert occurrences[j] in reverse_counts
        i = 0
        while i < len(reverse_counts[occurrences[j]]) and len(top_ids) < top_k:
            top_ids.append(reverse_counts[occurrences[j]][i])
            i += 1
        j += 1

    # Compute product of IDs.
    result = 1
    for id in top_ids:
        result *= id
    return result


print("Part 1: " + str(get_top_id_product()))


""" Part 2. """
occurrences.sort()
print("Part 2: " + str(get_top_id_product()))
