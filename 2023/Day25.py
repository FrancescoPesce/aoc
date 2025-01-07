from collections import deque
import networkx as nx 
import matplotlib.pyplot as plt 

#get the input
with open("Day25.txt", "r") as f:
	data = f.readlines()
data = data[:-1]

#get the graph described in the input
data = [[line.split(":")[0], line.split(":")[1][:-1].split(" ")[1:]] for line in data]
edges = {}
for line in data:
	if line[0] not in edges:
		edges[line[0]] = set()
	for edge in line[1]:
		edges[line[0]].add(edge)
		
#visualize the graph
class GraphVisualization: 
    def __init__(self): 
        self.visual = [] 
          
    def addEdge(self, a, b): 
        temp = [a, b] 
        self.visual.append(temp) 
          
    def visualize(self): 
        G = nx.Graph() 
        G.add_edges_from(self.visual) 
        nx.draw_networkx(G) 
        plt.show() 
     
G = GraphVisualization()    
for node1 in edges:
	for node2 in edges[node1]:
		G.addEdge(node1, node2)
G.visualize()

#ask which nodes to remove
edge1 = tuple(input("Select first edge to remove (in the form \"node1,node2\"): ").split(","))
edge2 = tuple(input("Select second edge to remove: ").split(","))
edge3 = tuple(input("Select last edge to remove: ").split(","))
#edge1 = ("jxd", "bbz")
#edge2 = ("glz", "mxd")
#edge3 = ("brd", "clb")

#remove the nodes
for edge in [edge1, edge2, edge3]:
	if edge[0] in edges and edge[1] in edges[edge[0]]:
		edges[edge[0]].remove(edge[1])
	else:
		edges[edge[1]].remove(edge[0])
		
#duplicate the edges
old_edges = edges.copy()
for node1 in old_edges:
	for node2 in old_edges[node1]:
		if node2 not in old_edges:
			edges[node2] = set()
		edges[node2].add(node1)

#main loop
result = 1
for start_node in [edge1[0], edge1[1]]:
	visited = set()
	visited.add(start_node)
	queue = deque()
	queue.append(start_node)
	while len(queue) != 0:
		curr_node = queue.popleft()
		for other_node in edges[curr_node]:
			if other_node not in visited:
				visited.add(other_node)
				queue.append(other_node)
	result *= len(visited)
	
#print the result
print("Part 1: " + str(result))
