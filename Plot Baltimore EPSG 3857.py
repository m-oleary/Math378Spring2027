import contextily as ctx
import matplotlib.pyplot as plt

# Map size
[left, right, bottom, top] = [-8.55e6, -8.51e6, 4.74e6, 4.79e6]

# Display size
height = 8
aspect = (right - left) / (top - bottom)
width = height * aspect

# Create figure
fig, ax = plt.subplots(figsize=(width,height), layout='constrained')
ax.axis([left, right, bottom, top] )

# Add the basemap
# Because EPSG:3857 is the default, we don't need to specify the crs
ctx.add_basemap(ax,crs='EPSG:3857')

plt.show()