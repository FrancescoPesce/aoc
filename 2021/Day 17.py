import math

"""Parsing"""
#file handling
file = open("Day 17.txt", "r")
data = file.read()
file.close()

#target contiene due tuple (min_x, max_x) e (min_y, max_y)
data = data.split(" ")
x = data[2][:len(data[2])-1]
y = data[3]
x = x.split("=")[1]
x = x.split(".")
x.pop(1)
y = y.split("=")[1]
y = y.split(".")
y.pop(1)
target = [(int(x[0]),int(x[1])),(int(y[0]),int(y[1]))]


"""Parte 1"""
vy = -target[1][0]-1
print(vy*(vy+1)//2)


"""Parte 2"""
min_vx = math.ceil(((1+8*target[0][0])**0.5-1)/2)
max_vx = target[0][1]
min_vy = target[1][0]
max_vy = -target[1][0]-1

count = 0
for vx in range(min_vx, max_vx+1):
    for vy in range(min_vy, max_vy+1):
        vx_c = vx
        vy_c = vy
        pos = [0, 0]
        found = False
        while pos[0] <= target[0][1] and pos[1] >= target[1][0] and not found:
            pos[0] += vx_c
            pos[1] += vy_c
            if vx_c != 0:
                vx_c -= 1
            vy_c -= 1
            if pos[0] >= target[0][0] and pos[0] <= target[0][1] and \
               pos[1] >= target[1][0] and pos[1] <= target[1][1]:
                found = True
        if found:
            count += 1

print(count)


"""#poiché il valore di vel_x scende di 1 ogni volta fino ad arrivare a 0,
#la distanza percorsa lungo x sarà sempre x*(x+1)/2, quindi la v_x minima è
min_vx = math.ceil(((1+8*target[0][0])**0.5-1)/2)
print(min_vx)
#la v_x massima è quella che raggiunge la fine del target in un solo step
max_vx = target[0][1]
print(max_vx)
#la v_y minima è quella che raggiunge la fine del target in un solo step
min_vy = target[1][0]
#poiché dopo essere salita fino al suo massimo e riscesa fino a y=0 la v_y è
#uguale a quella iniziale ma cambiata di segno +1, la v_y massima è quella per cui
#supera l'area senza passarci

#l'altezza massima è indipendente dal valore di v_x, si può scegliere quindi
#min_vx per essere sicuri di entrare nelle coordinate x, quindi è sufficiente
#controllare v_y da un valore vy0 a un valore vy1, dove
#vy0 è l'altezza del target - 1, in quanto sicuramente passerà per il target
vy0 = target[1][1] - target[1][0] - 1
#vy1 è - la coordinata y max del target, in quando lo salterà del tutto
vy1 = -target[1][0]
#ma scelto vy = -la coordinata y max del target - 1 entra nel target"""
