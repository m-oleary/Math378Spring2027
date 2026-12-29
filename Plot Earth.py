import contextily as ctx
import matplotlib.pyplot as plt

extent = [-20e6, 20e6, -12e6, 12e6]
fig, ax = plt.subplots(layout='constrained')
ax.axis(extent)
ctx.add_basemap(ax)

plt.show()