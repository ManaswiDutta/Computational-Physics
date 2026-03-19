result = []

# run loop froom -5 to +5
for x  in range(-5 , 6):
    value = 3*(x**2)-(2*x)+(4)     #calculate value of function
    result.append(value)    #add to list

print(result)