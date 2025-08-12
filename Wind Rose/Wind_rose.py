import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from windrose import WindroseAxes
import openpyxl

u = np.random.uniform(-5, 5, 100)  # m/s
v = np.random.uniform(-5, 5, 100)

speed = np.sqrt(u**2 + v**2)
direction = (np.degrees(np.arctan2(u, v)) + 360) % 360  # 0° = North, clockwise

# Create wind rose plot
fig = plt.figure(figsize=(9, 6))
ax = WindroseAxes.from_ax(fig=fig)
ax.bar(direction, speed, normed=True, opening=0.8, edgecolor='black')

# Move legend outside plot
legend = ax.set_legend(title="Wind speed (m/s)", loc="center left", bbox_to_anchor=(1.1, 0.5))

#plt.savefig("Windrose_example.png")
plt.show()