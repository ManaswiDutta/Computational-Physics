import math

v = float(input("Enter velocity of thrown projectile: "))
ang = float(input("Enter angle of projectile with the gound during launch(in Degrees): "))


angle = (math.pi*ang)/180
g = 9.81

vel = v * math.sin(angle)

h = (vel**2) / (2*g)    # h = v² / 2g

print("Max height obtained: " , h)