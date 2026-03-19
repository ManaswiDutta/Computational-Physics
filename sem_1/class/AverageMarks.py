f = float(input("eneter full marks of each test: "))

a = float(input("eneter marks obtained in test 1: "))
b = float(input("eneter marks obtained in test 2: "))
c = float(input("eneter marks obtained in test 3: "))
d = float(input("eneter marks obtained in test 4: "))

avg = (a + b + c + d) / 4

avg_p = (avg/f) * 100


print("Average marks obtained: ", avg)
print("Average percentage : ", avg_p)