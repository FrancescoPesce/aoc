import queue
#file handling
file = open("Day 16.txt", "r")
data = file.read()
file.close()

#manipolazione input
#nodes è un dict con key nome del nodo e value una tupla (a,b) dove
#a è il flow rate del nodo, b è una lista di nodi vicini
#first è il nodo di partenza
#relevant_nodes è la lista dei nodi con flow rate diverso da 0
data = data.split("\n")
data.pop(-1)
nodes = {}
relevant_nodes = []
first = "AA"
for i in range(len(data)):
    data[i] = data[i].split(";")
    name = data[i][0][6:8]
    rate = int(data[i][0][data[i][0].index("=")+1:])
    if rate != 0:
        relevant_nodes.append(name)
    close = []
    data[i] = data[i][1].split(", ")
    close.append(data[i][0][-2:])
    for j in range(1,len(data[i])):
        close.append(data[i][j])
    nodes[name] = (rate, close)

#BFS, restituisce dict con distanze nodi relevant da start
def BFS(start):
    visited = {}
    distances = {}
    recent = queue.SimpleQueue()
    visited[start] = 0
    if start in relevant_nodes:
        distances[start] = 0
    recent.put(start)

    while not recent.empty():
        current = recent.get()
        for node in nodes[current][1]:
            if node not in visited:
                visited[node] = visited[current] + 1
                if node in relevant_nodes:
                    distances[node] = visited[current] + 1
                recent.put(node)
    return distances

#creazione di tutti bfs per evitare conti successivi
bfs = {}
bfs[first] = BFS(first)
for node in relevant_nodes:
    bfs[node] = BFS(node)

#max_score, restituisce massimo score possibile provando ogni combinazione di visita nodi in unseen da start in turns turni
def max_score(start, turns, unseen):
    record = 0
    for node in unseen:
        if bfs[start][node] < turns - 1:
            new_unseen = unseen.copy()
            new_unseen.remove(node)
            score = (turns-bfs[start][node]-1)*nodes[node][0]
            score += max_score(node, turns-bfs[start][node]-1, new_unseen)
            if score > record:
                record = score
    return record

#stampa risultato 1
print("Parte 1: " + str(max_score(first, 30, relevant_nodes)))

#calcolo risultato 2
result = 0
for option in range(2**len(relevant_nodes)):
    my_nodes = []
    elefant_nodes = []
    for i in range(len(relevant_nodes)):
        if option & 2**i != 0:
            elefant_nodes.append(relevant_nodes[i])
        else:
            my_nodes.append(relevant_nodes[i])
    new = max_score(first, 26, my_nodes) + max_score(first, 26, elefant_nodes)
    if new > result:
        result = new

#stampa risultato 2
print("Parte 2: " + str(result))


        








            
