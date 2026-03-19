import numpy as np
f = np.loadtxt('test.txt')
print(f[:,0])
print(f[:,1])

print(f[:,0] + f[:,1])