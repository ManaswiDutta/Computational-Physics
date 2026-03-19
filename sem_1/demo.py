import random

file = open("random.dat" , "w")
for x in range (10):
    text = str(random.randint(1,11)) + '\t'+ str(random.randint(1,11)) + "\n"
    file.write(text)
