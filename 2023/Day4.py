#get the input
with open("Day4.txt", "r") as f:
    data = f.readlines()
data = data[:-1]
data = [line[:-1] for line in data]

#get a dictonary of card numbers and a list of winning numbers and numbers you have
cards = {}
for line in data:
	split_line = line.split(":")
	card_id = int(split_line[0].split(" ")[-1])
	split_numbers = split_line[1].split("|")
	winning_numbers = [int(value) for value in split_numbers[0].split(" ") if value != ""]
	your_numbers = [int(value) for value in split_numbers[1].split(" ") if value != ""]
	cards[card_id] = [winning_numbers, your_numbers]

"""Part 1"""
#main loop
total = 0
for card in cards:
	winning_numbers = cards[card][0]
	your_numbers = cards[card][1]
	matching_numbers = 0
	for number in your_numbers:
		if number in winning_numbers:
			matching_numbers += 1
	if matching_numbers != 0:
		total += 2 ** (matching_numbers - 1)
		
#print the result
print("Part 1: " + str(total))



"""Part 2"""
#get a dictionary of card numbers and their number of copies
card_copies = {card: 1 for card in cards}

#main loop
total = 0
for card in cards:
	total += card_copies[card]
	winning_numbers = cards[card][0]
	your_numbers = cards[card][1]
	matching_numbers = 0
	for number in your_numbers:
		if number in winning_numbers:
			matching_numbers += 1
	for i in range(1,matching_numbers+1):
		card_copies[card+i] += card_copies[card]
		
#print the result
print("Part 2: " + str(total))
