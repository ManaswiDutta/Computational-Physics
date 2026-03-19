import numpy as np 

n = input('Enter number of vecors(2/3):')
dim = int(input('Enter dimension of vectors:'))

if n=='2':
    print('\nenter elements of first vector:\n')
    a = np.array([float(input(f"{i+1}th element of matrix A: ")) for i in range(dim)])
    print('\n' , a)

    print('\nenter elements of second vector:\n')
    b = np.array([float(input(f"{i+1}th element of matrix b: ")) for i in range(dim)])
    print('\n' , b)

    print('\n dot product of two vectors is :' , np.dot(a,b))
    print('\n cross product of two vectors is :', np.cross(a,b))

elif n=='3':
    print('\nenter elements of first vector:\n')
    a = np.array([float(input(f"{i+1}th element of matrix A: ")) for i in range(dim)])
    print('\n' , a)

    print('\nenter elements of second vector:\n')
    b = np.array([float(input(f"{i+1}th element of matrix b: ")) for i in range(dim)])
    print('\n' , b)

    print('\nenter elements of third vector:\n')
    c = np.array([float(input(f"{i+1}th element of matrix c: ")) for i in range(dim)])
    print('\n' , c)

    print('\n dot product of a,b is :' , np.dot(a,b))
    print('\n dot product of b,c is :' , np.dot(b,c))
    print('\n dot product of c,a is :' , np.dot(c,a))

    print('\n cross product of a,b vectors is :', np.cross(a,b))
    print('\n cross product of b,c vectors is :', np.cross(b,c))
    print('\n cross product of c,a vectors is :', np.cross(c,a))
