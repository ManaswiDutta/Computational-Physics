import numpy as np

a = np.array([-2,2])
b = np.array([5,-3])
c = np.array([-45,0])

net=a+b+c
magnitude = np.sqrt(net[0]**2 + net[1]**2)

direction = net/magnitude

print("Net Force Vector:", net)
print("Magnitude of Net Force:", magnitude)
print("Direction of Net Force:", direction)