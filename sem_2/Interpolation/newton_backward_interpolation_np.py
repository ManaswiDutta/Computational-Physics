import numpy as np 
x=[5,10,15,20,25,30] 
y=[45,105,174,259,364,496] 
h=5 
xt=int(input("Enter the value of x to interpolate: "))
t=(xt-x[-1])/h 
n=len(y) 
coeff=t 
s=y[-1]  
k=1 
for i in range(n,1,-1): 
    y=np.diff(y) 
    s+=coeff*y[-1] 
    coeff=coeff*(t+k)/(k+1) 
    k=k+1 
print('Interpolated Value = ', s) 