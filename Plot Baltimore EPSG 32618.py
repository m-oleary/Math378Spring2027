import contextily as ctx
import matplotlib.pyplot as plt

# Map size
[left, right, bottom, top] = [344_000, 380_000, 4_334_000, 4_374_000]

# Display size
height = 6
aspect = (right - left) / (top - bottom)
width = height * aspect

# Create figure
fig, ax = plt.subplots(figsize=(width,height), layout='constrained')
ax.axis([left, right, bottom, top] )

# Add the basemap
ctx.add_basemap(ax,crs='EPSG:32618')

plt.show()