import numpy as np 
import matplotlib.pyplot as plt 
x=np.array([0,0.5,1,1.5,2,2.5]) 
y=np.array([0.067,-0.916,1.625,3.038,3.353,7.941]) 
n=np.size(x)

sx = np.sum(x)
sx2 = np.sum(x**2)
sx3 = np.sum(x**3)
sx4 = np.sum(x**4)

a = np.array([[n,sx,sx2],[sx,sx2,sx3],[sx2,sx3,sx4]])

sy = np.sum(y)
sxy = np.sum(x*y)
sx2y = np.sum((x**2)*y)

b = np.array([sy,sxy,sx2y])

a0,a1,a2 = np.dot(np.linalg.inv(a),b)

yfit = a0 + a1*x + a2*x**2

plt.scatter(x,y)
plt.plot(x,yfit)
plt.show()