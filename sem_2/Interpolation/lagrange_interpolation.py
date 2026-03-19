#data points

x=[5,10,15,20,25,30] 
y=[45,105,174,259,364,496] 
xt = int(input("Enter the value of x to interpolate: "))
n = len(x)
s = 0 

for i in range (n):
    l=1.0
    for j in range (n):
        if i != j:
            l = l * (xt - x[j]) / (x[i] - x[j])
    s = s + l * y[i]
print("The interpolated value at x =", xt, "is", s)