n = int(input("number of subjects: "))
fm = int(input("full marks: "))

total = 0

for x in range(n):
    marks=float(input("enter marks obtained in subject"))
    total+=marks

percent = (total/(fm*n))*100

print("percentage = " , percent ,"%")