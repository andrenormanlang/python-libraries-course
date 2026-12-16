# Always Homogeneous (items of same type)
import numpy as N
from numpy import transpose

# a=N.array([[1,2,3],[4,5,6]],float)

# print(a)

# print(a.shape),"\n",a.itemsize
#
# print(a.dtype),a.dtype.type
#
# b=N.array([0,1,2,3])
#
# print(b.itemsize)
#
# print(b.nbytes)
#
# print(b.ndim)
#
# b = N.a.copy

# Interactive Python Console

# a=N.array([[1,2,3],[4,5,6]],float)

# print(a)

# a[1,1]=10

# print(a)
#
# b=a[0]
# b[1]=10
# print(b)

## Shape of the array

a=N.array([[0,1,2,3],[10,11,12,13]])

print(a.shape)
b=a.transpose()
print(b)
print(b.shape)

## Operations in arrays

# a=N.arange(0,100)
# print(a)
# b=N.arange(100,200)
# print(b)
#
# print(a*b)
#
# print(a+b)
#
# print(b-a)