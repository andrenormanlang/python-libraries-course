import pandas as pd

data = pd.read_csv('ECA_kommun_tmean_w41.csv', index_col='kommun')
names = pd.read_csv('kommun_names.csv', sep=';', index_col='id')
names = names.sort_index()

data[['tmean']] = data[['tmean']].apply(lambda x: x/10)
data[['tmax']] = data[['tmax']].apply(lambda x: x/10)
data[['tmin']] = data[['tmin']].apply(lambda x: x/10)

# print(data.describe())

# How was the weather in Stockholm?
# si =names[names['label'] == 'Stockholm'].index[0]
# print(data.loc[si])

# Which kommun was the coldest and the warmest?
# print(data[data['tmin'] == data['tmin'].min()])
# print(data[data['tmax'] == data['tmax'].max()])
# Fetching the names of the municipalities
mi = data[data['tmin'] == data['tmin'].min()].index[0]
mm = data[data['tmax'] == data['tmax'].max()].index[0]

print("The coldest place in Sweden was " + names.loc[mi].item())
print("The warmest place in Sweden was " + names.loc[mm].item())


