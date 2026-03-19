import sys 
import math

def f(x): 
    return (math.exp(-x))*(math.sin(x))

a=float(input("Lower limit: ")) 
b=float(input("Upper limit: ")) 
tol=float(input("Tolerence: ")) 

if f(a)*f(b)>0: 
    print("You have not assumed the right interval") 
    sys.exit() 
while abs(b-a)>=tol: 
    c=(a+b)*0.5 
    if f(c)==0: 
        print("Root = ",c) 
        break 
    if f(a)*f(c)<0: 
        b=c 
    else: 
        a=c 
print("Root = ",(a+b)*0.5)