# Homogeneous (items of same type)

import numpy as N

a=N.array([[1,2,3],[4,5,6]],float)

# print(a)

print(a.shape),"\n",a.itemsize

print(a.dtype),a.dtype.type

b=N.array([0,1,2,3])

print(b.itemsize)

print(b.nbytes)

print(b.ndim)

b = N.a.copy