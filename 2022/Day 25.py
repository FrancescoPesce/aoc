import numpy
#file handling
file = open("Day 25.txt", "r")
data = file.read()
file.close()

digits = "=-012"

#trasformazione in decimale e somma
data = data.split("\n")
data.pop(-1)
total = 0
for line in data:
    num = 0
    for i in range(len(line)):
        if line[i] == "2":
            num += 2*5**(len(line)-i-1)
        elif line[i] == "1":
            num += 5**(len(line)-i-1)
        elif line[i] == "-":
            num -= 5**(len(line)-i-1)
        elif line[i] == "=":
            num -= 2*5**(len(line)-i-1)
    total += num

#con n cifre si rappresentano intervalli simmetrici rispetto a 0
#massimo rappresentabile con n cifre: 2*somma(5**i) con i da 0 a n-1 -> 2*(5**n-1)//4 = (5**n-1)//2
#la codifica è univoca e può rappresentare qualunque numero intero
#funzione per tradurre in snafu (non sigma, inutile)
def int_to_snafu(x, n=None):
    #calcolo numero di cifre necessarie
    if n == None:
        n = 0
        while (5**n-1)//2 < abs(x):
            n += 1
        if n == 0:
            return "0"
    if n == 0:
        return ""
    if x == 0:
        return "0" + int_to_snafu(0, n-1)
    if x > 0:
        if x > (5**(n-1)-1)//2 + 5**(n-1):
            msd = 2
        elif x > (5**(n-1)-1)//2:
            msd = 1
        else:
            msd = 0
        return str(msd) + int_to_snafu(x - msd*5**(n-1), n-1)
    if x < 0:
        if x < -(5**(n-1)-1)//2 - 5**(n-1):
            msd = -2
            msds = "="
        elif x < -(5**(n-1)-1)//2:
            msd = -1
            msds = "-"
        else:
            msd = 0
            msds = "0"
        return msds + int_to_snafu(x - msd*(5**(n-1)), n-1)

#stessa funzione ma usando proprietà
def int_to_snafu_sigma(x):
    n = 0
    while (5**n-1)//2 < abs(x):
        n += 1
    x += (5**n-1)//2
    x = numpy.base_repr(x, 5)
    res = ""
    for i in range(len(x)):
        res += digits[int(x[i])]
    return res

#stampa risultato 1
print("Parte 1: " + int_to_snafu_sigma(total))
        











    

