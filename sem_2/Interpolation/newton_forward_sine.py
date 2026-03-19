import math

x=[0,15,30,45,60,75,90] 
y=[0,0.259,0.5,0.707,0.866,0.966,1] 
h=15 
n=len(y) 
xt=int(input("Enter the value of x to interpolate: "))
t=(xt-x[0])/h 
coeff=t 
s=y[0] 
k=1 
for i in range(n,1,-1): 
    y=[y[j+1]-y[j] for j in range(i-1)] 
    s+=coeff*y[0] 
    coeff=coeff*(t-k)/(k+1) 
    k=k+1 
 
print('Interpolated Value = ', s) 
print('value of sin(' , xt,') = ',math.sin(math.radians(xt)))