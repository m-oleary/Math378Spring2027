import contextily as ctx
import matplotlib.pyplot as plt

# Map size
[left, right, bottom, top] = [-7.41e6, -7.375e6, 4.62e6, 4.655e6]

# Display size
height = 8
aspect = (right - left) / (top - bottom)
width = height * aspect

# Create figure
fig, ax = plt.subplots(figsize=(width,height), layout='constrained')
ax.axis([left, right, bottom, top] )

# Add the basemap
ctx.add_basemap(ax,crs='EPSG:6933')

plt.show()