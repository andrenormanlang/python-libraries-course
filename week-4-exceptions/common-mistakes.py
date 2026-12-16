# function1()
#
# try:
#     function1()
# except NameError:
#     print("This is a Name Error")

# try:
#     a = 3
#     b = "Hello"
#     c = b + a
# except TypeError:
#     print("This is a Type Error")

# try:
#     a=[]
#     print(a[0])
# except IndexError:
#     print("This is an Index Error")

# try:
#     a={"one":1, "two":2}
#     print(a["three"])
# except KeyError:
#     print("This is a Key Error")

# try:
#     a = int("one")
# except ValueError:
#     print("This is a Value Error")

# try:
#     a = 10
#     b = 0
#     c = a / b
# except ZeroDivisionError:
#     print("This is a Zero Division Error")


# try:
#     import module3
# except ImportError:
#     print("This is an Import Error")

# try:
#     f = open("myfile1.txt")
# except IOError:
#     print("This is an IO Error")

try:
    exec("1 === 1")
except SyntaxError:
    print("This is a Syntax Error")

