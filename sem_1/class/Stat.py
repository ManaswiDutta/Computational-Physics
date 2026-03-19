import math

numbers = input("Enter numbers separated by spaces: ").split()
numbers = [float(num) for num in numbers]

n = len(numbers)
mean = sum(numbers) / n

variance = sum((x** 2 - mean** 2)  for x in numbers) / n
std_dev = math.sqrt(variance)

print(f"Mean: {mean}")
print(f"Variance: {variance}")
print(f"Standard Deviation: {std_dev}")