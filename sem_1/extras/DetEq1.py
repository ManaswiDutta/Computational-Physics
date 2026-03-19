import random

def determinant(a):
    det = (a[0][0] * ((a[1][1] * a[2][2]) - (a[1][2] * a[2][1]))) - (a[0][1] * ((a[1][0] * a[2][2]) - (a[1][2] * a[2][0]))) + (a[0][2] * ((a[1][0] * a[2][1]) - (a[1][1] * a[2][0])))
    return det

def add_matrices(m1, m2):
    add = [[0 for y in range(len(m1[0]))] for x in range(len(m1))]
    for i in range(len(m1)):
        for j in range(len(m1[0])):
            add[i][j] = m1[i][j] + m2[i][j]
    return add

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

det_a = determinant(a)
det_b = determinant(b)
det_add = determinant(add_matrices(a, b))

if det_a + det_b == det_add:
    print("Det(a) + Det(b) = Det")
    print(f"Det(a) = {det_a}, Det(b) = {det_b}, Det(a+b) = {det_add}")
else:
    print("Det(a) + Det(b) Is not equal to Det")
    print(f"Det(a) = {det_a}, Det(b) = {det_b}, Det(a+b) = {det_add}")