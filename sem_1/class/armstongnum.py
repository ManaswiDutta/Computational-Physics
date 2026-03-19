n = input('enter a number to check if Armstrong: ')
num = int(n)
sum = 0
for i in n:
    sum += int(i) ** len(n)
if sum == num:
    print(num, "is an Armstrong number")
else:
    print(num,"is not an armstrong number")

    