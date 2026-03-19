import random
n = int(input("Enter number of times to toss the coin: "))

heads = 0
tails = 0
        
for i in range(n):
    toss = random.uniform(0, 1)
    if toss < 0.5:
        print("Tails")
        tails += 1
    else:
        print("Heads")
        heads += 1
    
print("Total Heads:", heads)
print("Total Tails:", tails)