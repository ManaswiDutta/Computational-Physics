import numpy as np
import sys

n = int(input('enter number of unknowns: '))
a = np.zeros((n, n+1))
x = np.zeros(n)

for i in range(n):
    for j in range(n+1):
        a[i][j] = float(input('enter element a[' + str(i) + '][' + str(j) + ']: '))

# print('Augmented matrix:')
# for i in range(n):
#     for j in range(n+1):
#         print(a[i][j], end=' ')
#     print()

for i in range(n):
    if a[i][i] == 0.0:
        print('Row ' + str(i) + ': Division by zero detected!')
        sys.exit('Division by zero detected!')
    for j in range(i+1, n):
        ratio = a[j][i] / a[i][i]
        for k in range(i, n+1):
            a[j][k] = a[j][k] - ratio * a[i][k]

# print('Upper triangular matrix:')
# for i in range(n):
#     for j in range(n+1):
#         print(a[i][j], end=' ')
#     print()

x[n-1]=a[n-1][n]/a[n-1][n-1]

for i in range(n-2,-1,-1):
    x[i] =a[i][n]
    for j in range(i+1,n): 
        x[i] = x[i] - a[i][j]*x[j] 
    x[i] = x[i]/a[i][i] 

print('\nRequired solution is: ') 
for i in range(n): 
    print('X%d = %0.3f' %(i,x[i]), end = '\t') 