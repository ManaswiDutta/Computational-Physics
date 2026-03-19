import random

def determinant(a):
    det = (a[0][0] * ((a[1][1] * a[2][2]) - (a[1][2] * a[2][1]))) - (a[0][1] * ((a[1][0] * a[2][2]) - (a[1][2] * a[2][0]))) + (a[0][2] * ((a[1][0] * a[2][1]) - (a[1][1] * a[2][0])))
    return det

def multiply_matrices(A, B):
    C=[[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)] 
    return C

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
det_mul = determinant(multiply_matrices(a, b))

if det_a * det_b == det_mul:
    print("Det(a) + Det(b) = Det")
    print(f"Det(a) = {det_a}, Det(b) = {det_b}, Det(a+b) = {det_mul}")
else:
    print("Det(a) + Det(b) Is not equal to Det")
    print(f"Det(a) = {det_a}, Det(b) = {det_b}, Det(a+b) = {det_mul}")