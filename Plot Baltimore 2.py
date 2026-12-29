import contextily as ctx
import matplotlib.pyplot as plt

baltimore = ctx.Place("Baltimore, MD")
left, right, bottom, top = baltimore.bbox_map
aspect = (right - left) / (top - bottom)
height = 10
width = height * aspect

fig, ax = plt.subplots(figsize=(width, height), layout='constrained')
ax.set_title("Example Map of Baltimore")
baltimore.plot(ax=ax)
plt.show()