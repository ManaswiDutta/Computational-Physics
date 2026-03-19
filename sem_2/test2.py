from numpy import poly1d
import numpy as np
import matplotlib.pyplot as plt

p1 = poly1d([2,7])
p2 = poly1d([5,5])
p3 = poly1d([3,4])
p4=p1*p2*p3
print(p4)

p4d = p4.deriv(1)

print('\ndifferenciating W.R.T x')
print(p4d)

print('\nintigrating W.R.T x')
print(p4d.integ(1))

# x=np.array(np.linspace(-5,1,100))
# y=p4(x)

# plt.plot(x,y)
# plt.axhline(0,color='black',linestyle='--')
# plt.show()