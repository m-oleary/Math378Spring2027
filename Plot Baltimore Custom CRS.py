import contextily as ctx
import matplotlib.pyplot as plt
from pyproj import CRS

# Downtown Baltimore (roughly)
center_lon, center_lat = (-76.62, 39.28)

# Create a custom coordinate reference system
aeqd = CRS(proj='aeqd', datum='WGS84', lat_0=center_lat, 
           lon_0=center_lon).srs

# Map size
[left, right, bottom, top] = (-20000, 20000, -20000, 20000)

# Display size
height = 8
aspect = (right - left) / (top - bottom)
width = height * aspect

# Create figure
fig, ax = plt.subplots(figsize=(width,height), layout='constrained')
ax.axis([left, right, bottom, top] )

# Add the basemap using the custom CRS
ctx.add_basemap(ax,crs=aeqd)

plt.show()