import matplotlib.pyplot as plt
import contextily as ctx

baltimore = ctx.Place("Baltimore, MD")
baltimore.plot()
plt.show()