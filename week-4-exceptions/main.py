a = [1,2]

# try:
#     print(b)
#     print(a[2])
# except IndexError:
#     print("Out of bounds exception")
# except NameError:
#     print("Invalid name")
#
# a = "Hello "
# b="Python"
#
#
# try:
#     c = a + b
# except:
#     print(b)
# else:
#     print(c)
# finally:
#     print("Life goes on")

try:
    raise NameError("Hello Python")
except NameError:
    print("Hello Python")