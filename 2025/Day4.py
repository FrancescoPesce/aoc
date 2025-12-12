""" Parse the input. """
with open("Day4.txt", "r") as f:
	data = f.read().splitlines()[:-1]
papers = [[int(char == "@") for char in line] for line in data]

# Add a border.
rows = len(papers)
cols = len(papers[0])
papers = [[0 for _ in range(cols+2)]] + [[0] + line + [0] for line in papers] + [[0 for _ in range(cols+2)]]



""" Helper functions. """
def removal_sweep():
	free_papers = set()
	counter = 0
	for i in range(1, rows+1):
		for j in range(1, cols+1):
			if papers[i][j]:
				obstacles = 0
				for pos in [(i-1,j-1), (i-1,j), (i-1, j+1), (i, j-1), (i, j+1), (i+1, j-1), (i+1, j), (i+1, j+1)]:
					if papers[pos[0]][pos[1]]:
						obstacles += 1
				if obstacles < 4:
					counter += 1	
					free_papers.add((i,j))
	return counter, free_papers



""" Part 1. """
counter, free_papers = removal_sweep()
print("Part 1: " + str(counter))



""" Part 2. """
global_counter = counter
while counter > 0:
	for pos in free_papers:
		papers[pos[0]][pos[1]] = 0
	counter, free_papers = removal_sweep()
	global_counter += counter
print("Part 1: " + str(global_counter))
