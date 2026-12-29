from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs, make_moons
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import silhouette_score

blob_centers = np.array(
    [[0.2,2.3],
     [-1.5,2.3],
     [-2.8,1.8],
     [-2.8,2.8],
     [-2.8,1.3]])
blob_std = np.array([0.4,0.3,0.1,0.1,0.1])

X,y = make_blobs(n_samples=2000, centers=blob_centers,
                 cluster_std=blob_std, random_state=7)

# print(X)
#
# print(y)

# k=5
# # k=3
# k=4
# k=8
# k=5
# kmeans = KMeans(n_clusters=k)
# kmeans = KMeans(n_clusters=k, n_init=10)
# y_pred= kmeans.fit_predict(X)
# print(silhouette_score(X, kmeans.labels_))

for k in range(3,15):
    kmeans = KMeans(n_clusters=k, n_init=10)
    y_pred = kmeans.fit_predict(X)
    print(silhouette_score(X, kmeans.labels_))

# print(kmeans.cluster_centers_)
# print(y_pred)
# print(kmeans.inertia_)

plt.scatter(X[:,0],X[:,1], s=1)
plt.scatter(kmeans.cluster_centers_[:,0],kmeans.cluster_centers_[:,1], marker='X')
plt.xlabel('$x_1$', fontsize=14)
plt.ylabel('$x_2$', fontsize=14, rotation=0)
plt.show()

