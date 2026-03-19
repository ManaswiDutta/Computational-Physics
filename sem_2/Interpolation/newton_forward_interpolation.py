x=[5,10,15,20,25,30] 
y=[45,105,174,259,364,496] 
h=5 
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