def maximum(a):
    max = a[0]
    for i in a:
        if i > max:
            max = i
    return max


arr=[45,5,2,3,9,7]

print("max of the array is:" , maximum(arr))