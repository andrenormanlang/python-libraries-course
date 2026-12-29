import matplotlib.pyplot as plt
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans

image = np.asarray(Image.open("ladybug.png"))
print(image.shape)

X=image.reshape(-1,3)
# print(image)

# kmeans = KMeans(n_clusters=15, n_init=10).fit(X)
# kmeans = KMeans(n_clusters=10, n_init=10).fit(X)
# kmeans = KMeans(n_clusters=8, n_init=10).fit(X)
# kmeans = KMeans(n_clusters=5, n_init=10).fit(X)
kmeans = KMeans(n_clusters=3, n_init=10).fit(X)
segmented_img = kmeans.cluster_centers_[kmeans.labels_]
segmented_img = segmented_img.reshape(image.shape)

plt.imshow(segmented_img / 255)
plt.show()
