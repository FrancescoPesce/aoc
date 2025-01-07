"""Parsing"""
#file handling
file = open("Day 10.txt", "r")
data = file.read()
file.close()

#lines = matrice di parentesi
data = data.splitlines()
lines = []
for line in data:
    lines.append(list(line))


"""Part 1"""
#ogni parentesi aperta viene aggiunta in ordine a unmatched e rimossa se trova
#la sua parentesi chiusa, se trova una chiusa diversa viene calcolato il punteggio
score = 0
for line in lines:
    unmatched = []
    for char in line:
        if char == "(" or char == "[" or char == "{" or char == "<":
            unmatched.append(char)
        else:
            if len(unmatched) == 0 or \
               unmatched[-1] == "(" and char != ")" or \
               unmatched[-1] == "[" and char != "]" or \
               unmatched[-1] == "{" and char != "}" or \
               unmatched[-1] == "<" and char != ">":
                unmatched.pop(-1)
                if char == ")":
                    score += 3
                elif char == "]":
                    score += 57
                elif char == "}":
                    score += 1197
                elif char == ">":
                    score += 25137
                else:
                    print("Errore nel parsing")
            else:
                unmatched.pop(-1)
print(score)


"""Part 2"""
#dopo aver escluso i casi della parte 1, la lista degli unmatched viene scorsa
#all'indietro e si calcola il suo score
scores = []
for line in lines:
    score = 0
    unmatched = []
    for char in line:
        if char == "(" or char == "[" or char == "{" or char == "<":
            unmatched.append(char)
        else:
            if len(unmatched) == 0 or \
               unmatched[-1] == "(" and char != ")" or \
               unmatched[-1] == "[" and char != "]" or \
               unmatched[-1] == "{" and char != "}" or \
               unmatched[-1] == "<" and char != ">":
                unmatched = []
                break
            else:
                unmatched.pop(-1)
    while len(unmatched) != 0:
        score *= 5
        if unmatched[-1] == "(":
            score += 1
        elif unmatched[-1] == "[":
            score += 2
        elif unmatched[-1] == "{":
            score += 3
        elif unmatched[-1] == "<":
            score += 4
        else:
            print("Errore nel parsing")
        unmatched.pop(-1)
    if score != 0:
        scores.append(score)

scores.sort()
print(scores[int((len(scores)-1)/2)])





    



