"""Parsing"""
#file handling
file = open("Day 4.txt", "r")
data = file.read()
file.close()

#preparazione dati - order = lista di numeri, boards = lista di boards 5x5
#ogni elemento di boards è una tupla (valore, scelto)
lines = data.splitlines()

order = lines.pop(0)
order = order.split(",")
for i in range(len(order)):
    order[i] = int(order[i])

boards = []
for line in lines:
    if line == '':
        boards.append([])
    else:
        line = line.split(" ")
        num_spaces = line.count('')
        for i in range(num_spaces):
            line.remove('')
        for i in range(len(line)):
            line[i] = int(line[i])
            line[i] = [line[i],0]
        boards[len(boards)-1].append(line)


"""Funzioni"""
#controlla se una board ha vinto
def HasWon(board, size=5):
    for line in board:
        won = True
        for i in range(len(line)):
            if line[i][1] == 0:
                won = False
        if won:
            return True
    for j in range(len(board)):
        won = True
        for i in range(len(board)):
            if board[i][j][1] == 0:
                won = False
        if won:
            return True
    return False

#calcola score di una board
def GetScore(board, last):
    score = 0
    for line in board:
        for number in line:
            if number[1] == 0:
                score += number[0]
    return score*last


"""Parte 1"""
running = True
drawn = 0
while running:
    last = order[drawn]
    drawn += 1
    #aggiorna board    
    for board in boards:
        for line in board:
            for number in line:
                if number[0] == last:
                    number[1] = 1
        if HasWon(board):
            running = False
            winner = board
print(GetScore(winner, last))


"""Parte 2"""
running = True
drawn = 0
remaining = len(boards)
winners = []
while running:
    last = order[drawn]
    drawn += 1
    #aggiorna board
    for i in range(len(boards)):
        for line in boards[i]:
            for number in line:
                if number[0] == last:
                    number[1] = 1
        if HasWon(boards[i]):
            #controlla se è la prima volta che vince
            update = True
            for winner in winners:
                if winner == i:
                    update = False
            if update:
                #aggiorna il numero di board rimaste e in caso finisce il ciclo
                winners.append(i)
                remaining -= 1
                if remaining == 0:
                    running = False
                    loser = i
print(GetScore(boards[loser], last))















    



