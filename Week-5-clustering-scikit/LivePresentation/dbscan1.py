from sklearn.cluster import DBSCAN
from sklearn.cluster import KMeans
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from plotdbscan import plot_dbscan

# data = pd.read_csv("basic1.csv")
# data = pd.read_csv("boxes3.csv")
# # data = pd.read_csv("network.csv")
# data = pd.read_csv("isolation.csv")
data = pd.read_csv("face.csv")
X = np.array(data[["x","y"]])

# dbscan = DBSCAN(eps=10, min_samples=2)
# dbscan = DBSCAN(eps=15, min_samples=2)
# dbscan = DBSCAN(eps=5, min_samples=2)
# dbscan = DBSCAN(eps=10, min_samples=5)
# dbscan = DBSCAN(eps=5, min_samples=5)
# dbscan = DBSCAN(eps=10, min_samples=3)
# dbscan = DBSCAN(eps=15, min_samples=3)
dbscan = DBSCAN(eps=10, min_samples=3)
dbscan.fit(X)

plot_dbscan(dbscan, X, 50)
# plt.show()
# plt.scatter(X[:,0],X[:,1], c=dbscan.labels_, s=1)
plt.show()


