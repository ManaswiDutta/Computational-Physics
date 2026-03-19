import numpy as np

a=np.array([3,1,-1])
b=np.array([-1,2,5])
c=np.array([0,2,-3])

ans_1 = np.vdot(c,(a-b))
ans_2 = np.vdot(a,(np.cross(b,c)))
ans_3 = np.cross(a , (np.cross(b,c)))

print("c.(a-b):", ans_1)
print("a.(b x c):", ans_2)
print("a x(b x c):", ans_3)