""" Parse the input. """
with open("Day12.txt", "r") as f:
	data = f.read().splitlines()[:-1]
	
gifts = []
regions = []
i = 0
while i < len(data):
	line = data[i]
	if line[-1] == ":":
		# Gift.
		gift = []
		i += 1
		while data[i] != "":
			gift.append(data[i])
			i += 1
		gifts.append(gift)
	else:
		# Region.
		line = line.split(":")
		sizes = line[0].split("x")
		sizes = (int(sizes[0]), int(sizes[1]))
		counts = line[1].split(" ")[1:]
		counts = [int(count) for count in counts]
		regions.append((sizes, counts))
	i += 1



""" Part 1. """
# Note: assuming all gifts are 3x3 from here on.

candidate_regions = regions

# Most optimistic scenario: all pieces tile perfectly with no gaps.
impossible_regions = []
new_candidate_regions = []
gift_areas = [sum([line.count("#") for line in gift]) for gift in gifts]
for region in candidate_regions:
	sizes, counts = region
	region_area = sizes[0] * sizes[1]
	gifts_area = 0
	for area, count in zip(gift_areas, counts):
		gifts_area += count * area
	if gifts_area > region_area:
		impossible_regions.append(region)
	else:
		new_candidate_regions.append(region)
candidate_regions = new_candidate_regions

# Most pessimistic scenario: all pieces tile perfectly with no gaps.
possible_regions = []
new_candidate_regions = []
for region in candidate_regions:
	sizes, counts = region
	region_area = (sizes[0] // 3 * 3) * (sizes[1] // 3 * 3)
	gifts_area = sum(counts) * 9
	if gifts_area <= region_area:
		possible_regions.append(region)
	else:
		new_candidate_regions.append(region)
candidate_regions = new_candidate_regions

# Note: assuming these checks are enough.
assert len(candidate_regions) == 0

print("Part 1: " + str(len(possible_regions)))

# Note: there is no part 2 today.
