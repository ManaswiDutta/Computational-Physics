import math

a = float(input("Enter length of first side: "))
b = float(input("Enter length of second side: "))
angle_deg = float(input("Enter the angle between them (in degrees): "))

angle_rad = math.radians(angle_deg)

# area = (1/2) * a * b * sin(angle)
area = 0.5 * a * b * math.sin(angle_rad)

print(f"Area of the triangle: {area}")