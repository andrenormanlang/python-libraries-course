import pandas as pd

s1 = pd.Series([None,False])
s2 = pd.Series([True, False])

res = s1 | s2

print(res)