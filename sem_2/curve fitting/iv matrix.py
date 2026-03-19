import numpy as np 
import matplotlib.pyplot as plt 
import time
start = time.time()
x = np.array(np.linspace(0.5, 5, 10)) 
y=np.array([6,12,19,25,31,38,44,50,56,62])
n=x.size 
sx=np.sum(x) 
sx2=np.sum(x**2)
sy=np.sum(y) 
sxy=np.sum(x*y) 
A=np.array([[n,sx],[sx,sx2]]) 
B=np.array([sy,sxy]) 
Ainv=np.linalg.inv(A) 
a0,a1=np.dot(Ainv,B) 
print('a0 = ', a0,' a1 = ', a1) 
yfit=a0+a1*x
plt.plot(x,y,'o') 
plt.plot(x,yfit) 
plt.title('I/V matrix Fit', size=18) 
plt.xlabel('Voltage(V)')
plt.ylabel('current(mA)')
end=time.time()
print('Time taken: ', end-start, 's')
plt.show() 
