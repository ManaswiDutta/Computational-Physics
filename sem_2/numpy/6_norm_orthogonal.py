import numpy as np

def is_orthogonal(a,b):
    if np.inner(a,b) == 0:
        print('vectors are orthogonal')
    else:
        print('vectors are not orthogonal')
        

a = np.array([3j,1-1j,2+3j,1+2j])
b = np.array([-1,1+2j,3-1j ,1j])
c = np.array([4-2j,2-1j,1,1j-2])

a_norm = np.sqrt(np.vdot(a,a))
b_norm = np.sqrt(np.vdot(b,b))
c_norm = np.sqrt(np.vdot(c,c))

print('the norm of vector a is :' , a_norm)
print('the norm of vector b is :' , b_norm)
print('the norm of vector c is :' , c_norm)

print('\n checking orthogonality of vectors a and b :')
is_orthogonal(a,b)
print('\n checking orthogonality of vectors c and b :')
is_orthogonal(b,c)
print('\n checking orthogonality of vectors a and c :')
is_orthogonal(c,a)