import contextily as ctx
import matplotlib.pyplot as plt

baltimore = ctx.Place("Baltimore, MD")
baltimore.plot()
plt.show()