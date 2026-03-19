import numpy as np
a=np.array([[3,2,4],[2,1,1],[1,3,5]]) 
b=np.array([7,4,2]) 
x=np.linalg.solve(a,b)
print(x)
