import matplotlib.pyplot as plt
import numpy as np

x = np.arange(50)*2*np.pi/50
y1 = np.sin(x)
y2 = np.sin(x-np.pi/2)
plt.figure(facecolor='black')
plt.plot(x,y1, 'b-o', x,y2, 'r-^')
plt.axis([0,7,-1.05,1.05])

plt.xlabel("index")
plt.ylabel("value")

ax = plt.gca()
ax.spines['bottom'].set_color('white')
ax.spines['left'].set_color('white')
ax.spines['top'].set_color('white')
ax.spines['right'].set_color('white')
ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')
# Setting background color black
ax.set_facecolor('black')


plt.show()
