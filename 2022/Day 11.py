"""Parsing"""
#file handling
file = open("Day 11.txt", "r")
data = file.read()
file.close()

#classe scimmia
class Monkey:
    def __init__(self, op, div, ifTrue, ifFalse):
        self.op = op
        self. div = div
        self.ifTrue = ifTrue
        self.ifFalse = ifFalse
        self.items = []
    def execute(self, easy):
        old = self.items[0]
        new = eval(self.op)
        self.items.pop(0)
        if easy:
            new = new // 3
        else:
            new = new % big_div
        if new % self.div == 0:
            return new, self.ifTrue
        else:
            return new, self.ifFalse

#parsing
monkeys = []
monkeys2 = []
monkey_info = data.split("\n\n")
big_div = 1
for i in range(len(monkey_info)):
    monkey_info[i] = monkey_info[i].split("\n")
    monkey_info[i].pop(0)
    #start items
    start_items_str = monkey_info[i][0][18:].split(",")
    start_items = []
    for j in range(len(start_items_str)):
        start_items.append(int(start_items_str[j]))
    #operation
    operation = monkey_info[i][1][19:]
    #divisor
    divisor = int(monkey_info[i][2][21:])
    big_div *= divisor
    #ifTrue
    ifTrue = int(monkey_info[i][3][29:])
    #ifFalse
    ifFalse = int(monkey_info[i][4][30:])
    monkeys.append(Monkey(operation, divisor, ifTrue, ifFalse))
    monkeys2.append(Monkey(operation, divisor, ifTrue, ifFalse))
    for item in start_items:
        monkeys[-1].items.append(item)
        monkeys2[-1].items.append(item)

#esecuzione azioni scimmie
inspected_items = []
for i in range(len(monkeys)):
    inspected_items.append(0)
for turn in range(20):
    for i in range(len(monkeys)):
        while monkeys[i].items != []:
            item, monkey = monkeys[i].execute(True)
            monkeys[monkey].items.append(item)
            inspected_items[i] += 1

#calcolo e stampa risultato 1
inspected_items.sort()
print("Parte 1: " + str(inspected_items[-1]*inspected_items[-2]))

#esecuzione azioni scimmie
inspected_items = []
monkeys = monkeys2
for i in range(len(monkeys)):
    inspected_items.append(0)
for turn in range(1, 10001):
    for i in range(len(monkeys)):
        while monkeys[i].items != []:
            item, monkey = monkeys[i].execute(False)
            monkeys[monkey].items.append(item)
            inspected_items[i] += 1

#calcolo e stampa risultato 2
inspected_items.sort()
print("Parte 2: " + str(inspected_items[-1]*inspected_items[-2]))


            
        
            















            
