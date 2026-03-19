import sympy as sp

# define symbols
x, y, z = sp.symbols('x y z')

# define your matrix with variables
A = sp.Matrix([
    [2, 2, x],
    [5, 2, y],
    [1, 7, z]
])

# print the matrix
print("Matrix A:")
sp.pprint(A)

# determinant
det_A = A.det()
print("\nDeterminant of A:")
sp.pprint(det_A)
