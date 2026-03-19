import random

n = int(input("Enter number of steps for the drunkard's walk: "))

position = 0

for i in range(n+1):
    step = random.randint(-1, 1)
    position += step
    print("Step", i + 1, ": Current Position =", position)

print("\nFinal Position after", n, "steps:", position)