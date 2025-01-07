"""Parsing"""
#file handling
file = open("Day 21.txt", "r")
data = file.read()
file.close()

#P1 e P2 sono dictionaries con keys pos e score, die è il valore del dado
#le posizioni sono traslate di uno per usare i resti delle divisioni dopo
data = data.splitlines()
P1 = {}
P2 = {}
P1["pos"] = int(data[0][-1]) - 1
P2["pos"] = int(data[1][-1]) - 1
P1["score"] = 0
P2["score"] = 0
die = 1


"""Part 1"""
finished = False
while not finished:
    #calcolo nuova posizione, punteggio e update dado
    P1["pos"] = (P1["pos"] + 3*(die+1)) % 10
    P1["score"] += P1["pos"] + 1
    die += 3
    if P1["score"] >= 1000:
        finished = True
        print(P2["score"]*(die-1))
    P2["pos"] = (P2["pos"] + 3*(die+1)) % 10
    P2["score"] += P2["pos"] + 1
    die += 3
    if P2["score"] >= 1000:
        finished = True
        print(P1["score"]*(die-1))


"""Part 2"""
#dict con i valori possibili della somma di 3 lanci e le loro occorrenze
rolls = {}
for i in range(1, 4):
    for j in range(1,4):
        for k in range(1,4):
            if sum([i,j,k]) not in rolls:
                rolls[sum([i,j,k])] = 1
            else:
                rolls[sum([i,j,k])] += 1
                
#conta i quanti modi è possibile raggiungere questa situazione per un giocatore
def FindWays(pos, score, turns, pos0):
    #casi base: impossibile o stato di partenza
    if score == 0 and pos == pos0 and turns == 0:
        return 1
    if score < 1 or turns == 0:
        return 0
    #parte ricorsiva
    count = 0
    for roll in rolls:
        old_pos = (pos - roll) % 10
        old_score = score - pos - 1
        if old_score < 21:
            count += rolls[roll]*FindWays(old_pos, old_score, turns-1, pos0)
    return count

pos_1 = int(data[0][-1])-1
pos_2 = int(data[1][-1])-1

#calcolo delle wins
wins1 = 0
for t in range(3, 22):
    ways1, ways2 = 0, 0
    for i in range(21, 31):
        for p in range(0, 10):
            ways1 += FindWays(p, i, t, pos_1)
    for i in range(0, 21):
        for p in range(0, 10):
            ways2 += FindWays(p, i, t-1, pos_2)
    wins1 += ways1*ways2

wins2 = 0
for t in range(3, 22):
    ways1, ways2 = 0, 0
    for i in range(21, 31):
        for p in range(0, 10):
            ways2 += FindWays(p, i, t, pos_2)
    for i in range(0, 21):
        for p in range(0, 10):
            ways1 += FindWays(p, i, t, pos_1)
    wins2 += ways1*ways2

print(max(wins1, wins2))


                            
