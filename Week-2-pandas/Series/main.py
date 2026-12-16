import pandas as pd

list = [1,2,3,4,5]
list2 = ["a", "p", "p", "l", "e"]
list3 = [1, "a", True]

dict ={"one":1, "two":2, "three":3}

s = pd.Series(dict)

s1 = pd.Series(list, index=[1,2,2,2,5])

s2 = s.drop(labels=["one"])

s3 = pd.concat([s, s1])

s4 = pd.Series(data=list, index=[1,2,2,2,5])

s4.index = [5,4,3,2, 1]

# print(s3)

print(s4)