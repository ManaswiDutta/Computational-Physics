import math

def term(x, n):
    return ((-1)**n) * (x**(2*n)) / math.factorial(2*n)

angle_deg = float(input("Enter the angle in degrees: "))
angle_rad = math.radians(angle_deg)

res = 0
n = 0

while True:
    t = term(angle_rad, n)
    if abs(t) < 1e-3:   
        break
    res += t
    n += 1

print(f"(series): {res:.3f}")
print(f"(math.cos): {math.cos(angle_rad):.3f}")
