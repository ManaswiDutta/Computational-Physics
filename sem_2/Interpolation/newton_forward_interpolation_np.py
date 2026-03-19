import time
import numpy as np

# Data
x = np.array([5, 10, 15, 20, 25, 30], dtype=float)
y = np.array([45, 105, 174, 259, 364, 496], dtype=float)
xt = float(input("Enter the value of x to interpolate: "))
start = time.time()
 
h = x[1] - x[0]

t = (xt - x[0]) / h

temp = y

s = y[0]
coeff = t
delta = temp
k = 1
n = len(y)

while k < n:
    delta = np.diff(delta)  
    s += coeff * delta[0]
    coeff = coeff * (t - k) / (k + 1)
    k += 1

print('Interpolated Value =', s)
end = time.time()
print("Time taken to execute the code:", end - start, "seconds")