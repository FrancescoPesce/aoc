"""Parsing"""
#file handling
file = open("Day 7.txt", "r")
data = file.read()
file.close()

#preparazione dati
data = data.split("\n")
data.pop(-1)

"""Creazione albero filesystem"""
class Node():
    def __init__(self, name, is_dir, size):
        self.name = name
        self.is_dir = is_dir
        self.size = size
        self.parent = None
        self.children = []
    def __str__(self):
        return "("+self.name+", "+str(self.is_dir)+", "+str(self.size)+")"
    def find_child(self, name):
        for child in self.children:
            if child.name == name:
                return child
        return None

class Tree():
    def __init__(self, root):
        self.root = root

filesystem = Tree(Node("/", True, 0))
current = filesystem.root
data.pop(0)

#popolazione filesystem
i = 0
while i < len(data):
    if data[i] == "$ ls":
        i += 1
        while i < len(data) and data[i][0] != "$":
            if data[i][0:3] == "dir":
                new = Node(data[i][4:], True, 0)
            else:
                line = data[i].split(" ")
                new = Node(line[1], False, int(line[0]))
            if not new in current.children:
                new.parent = current
                current.children.append(new)
            i += 1
        i -= 1
    elif data[i][:4] == "$ cd":
        line = data[i].split(" ")
        if line[2] == "..":
            current = current.parent
        else:
            current = current.find_child(line[2])
    else:
        print("Domanda mal posta: " + data[i])
    i += 1

"""Funzioni utili"""
def find_size(node):
    result = node.size
    for child in node.children:
        result += find_size(child)
    return result

def smaller_then(amount, node):
    result = 0
    if node.is_dir and find_size(node) <= amount:
        result += find_size(node)
    for child in node.children:
        result += smaller_then(amount, child)
    return result

"""Calcolo risultato 1"""
print("Parte 1: " + str(smaller_then(100000, filesystem.root)))

"""Parte 2"""
#funzione per scegliere chi cancellare
def to_delete(amount, node):
    current = (node, find_size(node))
    for child in node.children:
        if child.is_dir and find_size(child) >= amount:
            new = to_delete(amount, child)
            if new[1] < current[1]:
                current = new
    return current

#calcolo risultato 2
print("Parte 2: " + str(to_delete(find_size(filesystem.root)-40000000,filesystem.root)[1]))
        



