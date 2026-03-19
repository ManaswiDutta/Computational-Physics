# Write a program that defines f(x)=x-3x^2 and prints the value of f(x)for 
# different values of xranging from −10 to 10 in a file in tabular form.

def f(x):
    return x - 3*x**2

file=open("data.txt" , "w")

for x in range(-10, 11):
    file.write(f"{x}\t{f(x)}\n")