n = input("Enter to checl palindrome: ")

pal = n[::-1]

if n == pal:
    print(n , " is a Pallindrome")
else:
    print(n , " is not a Pallindrome") 