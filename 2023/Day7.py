#get the input
with open("Day7.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a map of hand labels and bids
bids = {line.split(" ")[0]: int(line.split(" ")[1][:-1]) for line in data}

"""Part 1"""
#define a function to get the type of hand (0 for high card up to 6 for 5 of a kind)
def get_type(hand):
	histogram = [hand.count(char) for char in hand]
	if 5 in histogram:
		return 6
	if 4 in histogram:
		return 5
	if 3 in histogram and 2 in histogram:
		return 4
	if 3 in histogram:
		return 3
	if histogram.count(2) == 4:
		return 2
	if 2 in histogram:
		return 1
	return 0

#define a function that returns a unique value for each card type, with better cards with a higher value
def get_card_value(card):
	if card.isdigit():
		return 10+int(card)
	if card == "T":
		return 20
	if card == "J":
		return 21
	if card == "Q":
		return 22
	if card == "K":
		return 23
	if card == "A":
		return 24	

#define a function that returns a unique value for each hand label, with better hands with a higher value
def get_value(hand):
	value = 0
	for char in list(hand):
		value = 100*value + get_card_value(char)
	value += get_type(hand) * (100 ** 5)
	return value
	
#get a dictonary of hand labels and values for efficiency
values = {hand: get_value(hand) for hand in bids}

#get a sorted list of hand labels
hands = list(bids.keys())
def hand_to_value(hand):
	return values[hand]
hands.sort(key=hand_to_value)

#main loop
total = 0
rank = 0
for hand in hands:
	rank += 1
	total += rank * bids[hand]
	
#print the result
print("Part 1: " + str(total))



"""Part 2"""
#define a function to get the type of hand (0 for high card up to 6 for 5 of a kind)
def new_get_type(hand):
	histogram = [hand.count(char) for char in hand]
	if 5 in histogram:
		return 6
	if 4 in histogram:
		if "J" in hand:
			return 6
		return 5
	if 3 in histogram and 2 in histogram:
		if "J" in hand:
			return 6
		return 4
	if 3 in histogram:
		if "J" in hand:
			return 5
		return 3
	if histogram.count(2) == 4:
		if hand.count("J") == 2:
			return 5
		if "J" in hand:
			return 4
		return 2
	if 2 in histogram:
		if "J" in hand:
			return 3
		return 1
	if "J" in hand:
		return 1
	return 0
	
#define a function that returns a unique value for each card type, with better cards with a higher value
def new_get_card_value(card):
	if card == "J":
		return 10
	if card.isdigit():
		return 10+int(card)
	if card == "T":
		return 20
	if card == "Q":
		return 22
	if card == "K":
		return 23
	if card == "A":
		return 24	

#define a function that returns a unique value for each hand label, with better hands with a higher value
def new_get_value(hand):
	value = 0
	for char in list(hand):
		value = 100*value + new_get_card_value(char)
	value += new_get_type(hand) * (100 ** 5)
	return value
	
#get a dictonary of hand labels and values for efficiency
values = {hand: new_get_value(hand) for hand in bids}

#get a sorted list of hand labels
hands = list(bids.keys())
def new_hand_to_value(hand):
	return values[hand]
hands.sort(key=new_hand_to_value)

#main loop
total = 0
rank = 0
for hand in hands:
	rank += 1
	total += rank * bids[hand]
	
#print the result
print("Part 2: " + str(total))
