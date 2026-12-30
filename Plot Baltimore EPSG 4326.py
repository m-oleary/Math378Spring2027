import contextily as ctx
import matplotlib.pyplot as plt

# Map size
[left, right, bottom, top] = [-76.8, -76.4, 39.15, 39.50]

# Display size
height = 8
aspect = (right - left) / (top - bottom)
width = height * aspect

# Create figure
fig, ax = plt.subplots(figsize=(width,height), layout='constrained')
ax.axis([left, right, bottom, top] )

# Add the basemap
ctx.add_basemap(ax,crs='EPSG:4326')

plt.show()