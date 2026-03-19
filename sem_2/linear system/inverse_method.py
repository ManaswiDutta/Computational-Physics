import numpy as np
a=np.array([[1,1,1],[1,-1,2],[2,1,-1]])
print('a \n' , a)
b=np.array([2,2,1]) 
print('b \n' , b)
ainv = np.linalg.inv(a)
x=np.dot(ainv,b)
print('x \n' , x)
