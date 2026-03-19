import numpy as np 
import matplotlib.pyplot as plt 
import time
start = time.time()
x=np.array([0,10,20,30,40,50,60,70,80]) 
y=np.array([76,92,106,123,132,151,179,203,227]) 
n=x.size 
sx=np.sum(x) 
sx2=np.sum(x**2) 
sx3=np.sum(x**3) 
sx4=np.sum(x**4) 
sy=np.sum(y) 
sxy=np.sum(x*y) 
sx2y=np.sum(x**2*y) 
A=np.array([[n,sx,sx2],[sx,sx2,sx3],[sx2,sx3,sx4]]) 
B=np.array([sy,sxy,sx2y]) 
Ainv=np.linalg.inv(A) 
a0,a1,a2=np.dot(Ainv,B) 
print('a0 = ', a0,' a1 = ', a1,' a2 = ',a2) 
yfit=a0+a1*x+a2*x**2 
plt.plot(x,y,'o') 
plt.plot(x,yfit) 
plt.title('Quadratic Fit', size=18) 
plt.xlabel('x',size=16) 
plt.ylabel('y',size=16) 
end=time.time()
print('Time taken: ', end-start, 's')
plt.show() 
