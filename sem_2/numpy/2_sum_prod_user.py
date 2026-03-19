import numpy as np

row = int(input("Enter number of rows: "))
column = int(input("Enter number of columns: "))

a = np.array([float(input(f"{i+1}th element of matrix A: ")) for i in range(row*column)])
a = a.reshape(row, column)
b = np.array([float(input(f"{i+1}th element of matrix B: ")) for i in range(row*column)])
b = b.reshape(row, column)

print("Matrix A:")
print(a)

print("\nMatrix B:")
print(b)

print("sum")
print(a+b)

print("product")
print(a*b)