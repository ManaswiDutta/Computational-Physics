import random

def add_matrices(m1, m2):
    add = [[0 for y in range(len(m1[0]))] for x in range(len(m1))]
    for i in range(len(m1)):
        for j in range(len(m1[0])):
            add[i][j] = m1[i][j] + m2[i][j]
    return add

def trace(matrix):
    t = 0
    for x in range(len(matrix)):
        t += matrix[x][x]
    return t

I = 3
J = 3

# I = int (input("Enter number of rows: "))
# J = int (input("Enter number of columns: "))

a = [[random.randint(0,10) for y in range(J)]for x in range(I)]
b = [[random.randint(0,10) for y in range(J)]for x in range(I)]


print("Matrix a:")
for row in a:
    print(row)

print("Matrix b:")
for row in b:
    print(row)

t_a = trace(a)
t_b = trace(b)
t_aPb = trace(add_matrices(a, b))

if t_a + t_b == t_aPb:
    print("Trace(a) + Trace(b) = Trace")
    print(f"Trace(a) = {t_a}, Trace(b) = {t_b}, Trace(a+b) = {t_aPb}")
else:
    print("Trace(a) + Trace(b) Is not equal to Trace")
    print(f"Trace(a) = {t_a}, Trace(b) = {t_b}, Trace(a+b) = {t_aPb}")