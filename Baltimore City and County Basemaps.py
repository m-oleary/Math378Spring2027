import contextily as ctx
from dotenv import load_dotenv
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import os
from pyproj import CRS
from xyzservices import TileProvider

def get_crs() -> str:
    """Return the CRS string for an azimuthal equidistant projection
       centered on Baltimore."""
    
    # Downtown Baltimore (roughly)
    center_lon, center_lat = (-76.62, 39.28)

    # Create a custom coordinate reference system
    aeqd = CRS(proj='aeqd', datum='WGS84', lat_0=center_lat, 
               lon_0=center_lon).srs

    return aeqd

def create_figure(provider: TileProvider, name: str) -> tuple[Figure, Axes]:
    """Return a matplotlib figure and axes when given a provider and 
       a name for the map"""

    headers = {"user-agent": "Math378/1.0"}

    # Map size based on custom CRS from get_crs()
    [left, right, bottom, top] = (-25000, 25000, -15000, 50000)

    # Display size
    height = 10
    aspect = (right - left) / (top - bottom)
    width = height * aspect

    # Create figure
    fig, ax = plt.subplots(figsize=(width,height), layout='constrained')
    ax.axis([left, right, bottom, top])
    ax.set_title(name)

    # Add the basemap using the custom CRS
    ctx.add_basemap(ax, crs=get_crs(), source=provider, headers=headers)

    return fig, ax

# Needs import os; needs from dotenv import load_dotenv
# Used to get API keys for mapping services.
load_dotenv()

basemaps = []

# USGS examples
basemaps += [{"name":"USGS Topographical Map", "provider":ctx.providers.USGS.USTopo},
             {"name":"USGS Imagery Map", "provider":ctx.providers.USGS.USImagery}
 ]

# OpenStreetMap examples
basemaps += [{"name":"OpenStreetMap Mapnik", "provider":ctx.providers.OpenStreetMap.Mapnik},
             {"name":"OpenStreetMap HOT", "provider":ctx.providers.OpenStreetMap.HOT}]

# Esri examples
basemaps += [{"name":"Esri World Gray Canvas", "provider":ctx.providers.Esri.WorldGrayCanvas},
            {"name":"Esri World Street Map", "provider":ctx.providers.Esri.WorldStreetMap},
            {"name":"Esri World Topo Map", "provider":ctx.providers.Esri.WorldTopoMap},
            {"name":"Esri World Imagery", "provider":ctx.providers.Esri.WorldImagery},
            {"name":"Esri National Geographic World Map", "provider":ctx.providers.Esri.NatGeoWorldMap},
]

# Other examples
basemaps += [{"name":"Open Topo Map", "provider":ctx.providers.OpenTopoMap},
]

# # Thunderforest examples
thunderforest_key = os.getenv("THUNDERFOREST_API_KEY")
basemaps += [{"name":"Thunderforest Landscape", "provider":ctx.providers.Thunderforest.Landscape(apikey=thunderforest_key)},
            {"name":"Thunderforest Outdoors", "provider":ctx.providers.Thunderforest.Outdoors(apikey=thunderforest_key)},
            {"name":"Thunderforest Mobile Atlas", "provider":ctx.providers.Thunderforest.MobileAtlas(apikey=thunderforest_key)},
            {"name":"Thunderforest Neighborhood", "provider":ctx.providers.Thunderforest.Neighbourhood(apikey=thunderforest_key)},
            {"name":"Thunderforest Atlas", "provider":ctx.providers.Thunderforest.Atlas(apikey=thunderforest_key)},
]

# MapTiler examples
maptiler_key = os.getenv("MAPTILER_API_KEY")
basemaps += [{"name":"MapTiler Streets", "provider":ctx.providers.MapTiler.Streets(key=maptiler_key)},
            {"name":"MapTiler Satellite", "provider":ctx.providers.MapTiler.Satellite(key=maptiler_key)},
            {"name":"MapTiler Positron", "provider":ctx.providers.MapTiler.Positron(key=maptiler_key)},
            {"name":"MapTiler Pastel", "provider":ctx.providers.MapTiler.Pastel(key=maptiler_key)},
            {"name":"MapTiler Toner", "provider":ctx.providers.MapTiler.Toner(key=maptiler_key)},
            {"name":"MapTiler Topo", "provider":ctx.providers.MapTiler.Topo(key=maptiler_key)},
            {"name":"MapTiler Voyager", "provider":ctx.providers.MapTiler.Voyager(key=maptiler_key)},
]

figures = [create_figure(basemap["provider"],basemap["name"]) for basemap in basemaps]

plt.show()