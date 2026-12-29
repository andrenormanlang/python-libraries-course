from sklearn.cluster import KMeans
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import silhouette_score

# data = pd.read_csv("network.csv")
# data = pd.read_csv("basic1.csv")
# data = pd.read_csv("boxes3.csv")
data = pd.read_csv("isolation.csv")
X = np.array(data[["x","y"]])
y = np.array(data[["color"]])

k = 5
# k = 4
# k =3
# k=12
kmeans = KMeans(n_clusters=k)
y_pred = kmeans.fit_predict(X)
print(silhouette_score(X, kmeans.labels_))


plt.scatter(X[:,0],X[:,1], c=y_pred, s=1)
plt.scatter(kmeans.cluster_centers_[:,0],kmeans.cluster_centers_[:,1], marker='X')
plt.show()