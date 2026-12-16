import pandas as pd

# list = [1,2,3,4,5]
# dict = {'Fruit': ["Apple", "Melon", "Strawberry"], 'Amount': [3, 1, 20], 'Price': [30, 50, 200]}
#
# df = pd.DataFrame(dict)

# print(df)

# print(df.columns)
#
# print(df.head(2))
#
# print(df.tail(2))

# column = df[['Fruit', 'Amount']]

# Filtering conditions
# column = df[df['Amount'] >= 3]
#
# print(column)

# row = df.loc[0:1, ['Fruit', 'Amount']]
#
# print(row)

#
# dict = {'Fruit': ["Apple", "Melon", "Strawberry"], 'Amount': [3, 1, 20], 'Price': [30, 50, 200]}
#
# df = pd.DataFrame(dict)

# print(df)
#
# df2 = df.set_index('Fruit')

# print(df2)

# row = df2.loc[['Apple', 'Strawberry'], ['Amount']]
# row = df2.iloc[0:2]

# df2 = df2.reset_index()

# print(df2)


# dict = {'Fruit': ["Apple", "Melon", "Strawberry"], 'Amount': [3, 1, 20], 'Price': [30, 50, 200]}
#
# df = pd.DataFrame(dict)

# df['weight'] = [0.5, 2, 0.2]
# dict2 = {'weight':[0.5, 2, 0.2] }
# df2 = pd.DataFrame(dict2)
#
# df.insert(3, 'weight', df2['weight'])

# df.loc[5] = ["Cherry", 10, 100,] #You can have cherry with the label 5
#
# print(df)

# Concatenation function
# dict = {'Fruit': ["Apple", "Melon", "Strawberry"], 'Amount': [3, 1, 20], 'Price': [30, 50, 200]}
#
# df = pd.DataFrame(dict)
#
# data2 = {'Fruit': ["Cherry"], 'Amount': [10], 'Price': [100]}
# df3 = pd.DataFrame(data2)
#
# df4 = pd.concat([df, df3])
#
# print(df4)

# Drop function
dict = {'Fruit': ["Apple", "Melon", "Strawberry"], 'Amount': [3, 1, 20], 'Price': [30, 50, 200]}

df = pd.DataFrame(dict)

df2 = df.drop(columns=['Amount', 'Price'])

df3 = df.drop(df.index[[0,1]])

print(df2)

print(df3)
