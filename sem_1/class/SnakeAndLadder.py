import random


x = 0
count = 0

while x<100:
    n =random.randint(1, 6)
    x += n
    count+=1

print("You rolled the dice", count, "times to reach 100")

    