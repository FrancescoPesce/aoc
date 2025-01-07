from multiprocessing import Pool
import re

#get the input
with open("Day12.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get a list of couples of the first string and a list of the the second part of the input
records = [(line.split(" ")[0], [int(val) for val in line.split(" ")[1][:-1].split(",")]) for line in data]

#define helper functions for count_ways
def count_with(record, index, lst):
	if len(lst) == 0 or index+lst[0] > len(record):
		return 0
	begin_index = index
	while index < begin_index+lst[0]:
		if record[index] != "?" and record[index] != "#":
			return 0
		index += 1
	if index == len(record) or record[index] != "#":
		return count_ways(record[index+1:], lst[1:])
	return 0
	
def count_without(record, index, lst):
	if len(record) == 0 and len(lst) == 0:
		return 1
	if record[index] == ".":
		return count_ways(record[index+1:], lst)
	return 0

#define a function to count the number of arrangements that fit the record given the list of operational ones
cache = {}
def count_ways(record, lst):
	if (record,str(lst)) in cache:
		return cache[(record,str(lst))]
	#base case
	if record.count("?") == 0:
		index = 0
		for amount in lst:
			while index < len(record) and record[index] == ".":
				index += 1
			if index >= len(record):
				return 0
			for idx in range(amount):
				if index >= len(record) or record[index] != "#":
					return 0
				index += 1
		while index < len(record):
			if record[index] == "#":
				return 0
			index += 1
		return 1
	
	#recursive step
	index = 0
	valid = False
	current_amount = 0
	current_lst_idx = 0
	small_lst = lst[current_lst_idx:]
	if record[index] == "?":
		without_record = "." + record[1:]
		with_record = "#" + record[1:]
		amount = count_without(without_record, index, small_lst) + count_with(with_record, index, small_lst)
		cache[(record,str(lst))] = amount
		return amount
	if record[index] == ".":
		amount = count_without(record, index, small_lst)
		cache[(record,str(lst))] = amount
		return amount
	amount = count_with(record, index, small_lst)
	cache[(record,str(lst))] = amount
	return amount
		
"""Part 1"""
#main loop
total = 0
for line in records:
	cache = {}
	total += count_ways(line[0], line[1])

#print the result
print("Part 1: " + str(total))



"""Part 2"""
#quintuple the input
records = [(((record[0]+"?")*5)[:-1], record[1]*5) for record in records]

#define a function to unpack values needed for count_ways
def packed_count_ways(line):
	cache = {}
	return count_ways(line[0], line[1])

#main loop
with Pool(4) as p:
	results = p.map(packed_count_ways, records)
total = sum(results)

#print the result
print("Part 2: " + str(total))
