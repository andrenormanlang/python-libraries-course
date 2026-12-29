from sklearn.cluster import DBSCAN
from sklearn.datasets import make_moons
from test2 import plot_dbscan
import matplotlib.pyplot as plt


# dbscan = DBSCAN(eps=0.1, min_samples=5)

# Setting epsilon to a high value will merge everything into one cluster, with little or no noise
# dbscan = DBSCAN(eps=0.5, min_samples=5)
# Also a sub-optimal value: too low, so it will result in a lot of noise and many small clusters
# dbscan = DBSCAN(eps=0.05, min_samples=5)
# If too noisy, then it will confuse the algorithm too much
# X, y = make_moons(n_samples=1000, noise=0.2)
X, y = make_moons(n_samples=1000, noise=0.12)

dbscan = DBSCAN(eps=0.1, min_samples=5)
dbscan.fit(X)

plot_dbscan(dbscan, X, size=100)
plt.show()