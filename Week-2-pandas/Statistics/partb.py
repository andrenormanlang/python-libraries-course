import pandas as pd

names = pd.read_csv('kommun_names.csv', sep=';', index_col='id')
names = names.sort_index()

data = []

for i in range(41,51): #second argument should be 51 to stop at 50
    filenames = 'ECA_kommun_tmean_w' + str(i) + '.csv'
    df= pd.read_csv(filenames, index_col='kommun')
    df[['tmean']] = df[['tmean']].apply(lambda x: x/10)
    df[['tmax']] = df[['tmax']].apply(lambda x: x/10)
    df[['tmin']] = df[['tmin']].apply(lambda x: x/10)
    data.append(df)

# How did the mean temperature change in Stockholm in this time period?

# si = names[names['label'] == 'Stockholm'].index[0]
#
# stemps = []
#
# for d in data:
#     stemps.append(d.loc[si, ['tmean']].item())
#
# print(stemps)


# Which kommun saw the largest difference in mean temperatures during the period?

names['temprange'] = 0.0
names['tmmin'] = 0.0
names['tmmax'] = 0.0

for i, row in names.iterrows():
    for d in data:
        if d.loc[i, ['tmean']].item() < names.loc[i, ['tmmin']].item():
            names.loc[i, ['tmmin']] = d.loc[i, ['tmean']].item()
        if d.loc[i, ['tmean']].item() > names.loc[i, ['tmmax']].item():
            names.loc[i, ['tmmax']] = d.loc[i, ['tmean']].item()
    names.loc[i, ['temprange']] = names.loc[i, ['tmmax']].item() - names.loc[i, ['tmmin']].item()

names_s = names.sort_values(by='temprange', ascending=False)

print(names_s)
