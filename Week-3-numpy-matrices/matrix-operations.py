import numpy as N

# Very common in ML

# Matrix Multiplication in a Numpy Array

a=N.array([[1,2,3],[4,5,6]])
b=N.array([[1,2],[3,4],[5,6]])

# print(a@b)
# The result depends on the order of the input matrices
d=N.array([[1,2],[3,4],[5,6]])
c=N.array([[1,2,3],[4,5,6]])

# print(d@c)
# Using the dot function gives the same result
r=N.dot(d,c)
# print(r)

# Transposition of a matrix (Flipping the rows and columns)
e=N.array([[1,2],[3,4]])
# print(e.T)

# Transposing a matrix for multiplying two matrices
# f=N.array([[1,2,3],[4,5,6]])
# g=N.array([[1,2],[3,4],[5,6]])

# f=f.T

# i = N.dot(f,g)
# k = N.linalg.inv(i)
# h = N.add(f,g)
# j = N.dot(f,g)

# print(k)
# print(h.shape)
# print(h)
# print(i)
# print(j)

f = N.array([[1, 2, 3], [4, 5, 6]])   # (2, 3)
g = N.array([[1, 2], [3, 4], [5, 6]]) # (3, 2)


i = N.dot(f, g)          # (2, 3) · (3, 2) → (2, 2)
k = N.linalg.inv(i)      # (2, 2) is square ✅

h = N.add(f.T, g)        # (3, 2) + (3, 2) ✅
m = N.multiply(f.T, g)   # (3, 2) * (3, 2) ✅

print(i)
print(k)
print(h.shape)
print(h)
print(m)

# For counting the determinant of a matrix
print(N.linalg.det(k))
#  Eigenvalues of a matrix
print(N.linalg.eigvals(k))

