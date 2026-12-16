import matplotlib.pyplot as plt
import numpy as np

x = np.random.rand(200)
y = np.random.rand(200)
size = np.random.rand(200)*50
color = np.random.rand(200)

plt.figure(facecolor='black')

plt.scatter(x,y, s=size, c=color)
plt.colorbar()

plt.xlabel("index")
plt.ylabel("value")

ax = plt.gca()
ax.spines['bottom'].set_color('white')
ax.spines['left'].set_color('white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')
# Setting Background color black
ax.set_facecolor('black')

plt.show()