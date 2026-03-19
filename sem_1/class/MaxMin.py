L=[-9, 0, 5, 7, -1, 0, 1]
length = len(L)
max_val = L[0]
min_val = L[0]
for i in L:
    if i > max_val:
        max_val = i
    if i <min_val:
        min_val = i


print('max: ' , max_val)
print('min: ' , min_val)