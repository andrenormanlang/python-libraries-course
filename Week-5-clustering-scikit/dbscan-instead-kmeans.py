from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs, make_moons
import matplotlib.pyplot as plt

# For this type of dataset another type of clustering algorithm is better
# You can use the DBScan algorithm instead of KMeans
X, y = make_moons(n_samples=1000, noise=0.05)

# k=2
k=12
kmeans = KMeans(n_clusters=k)
y_pred = kmeans.fit_predict(X)

plt.scatter(X[:,0],X[:,1], s=1)
plt.scatter(kmeans.cluster_centers_[:,0],kmeans.cluster_centers_[:,1], marker='X')
plt.xlabel('$x_1$', fontsize=14)
plt.ylabel('$x_2$', fontsize=14, rotation=0)
plt.show()