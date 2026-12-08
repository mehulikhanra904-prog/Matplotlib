import matplotlib.pyplot as plt # pyright: ignore[reportMissingModuleSource]

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.show()

import matplotlib.pyplot as plt 
import numpy as np
x=np.array([2023,2024,2025,2026,2022])
y=np.array([10,14,12,13,11])


y1=np.array([23,24,25,26,27,28,29,30])
y2=np.array([1,4,6,8,0,9])
x1 = np.arange(1, len(y1) + 1)
x2 = np.arange(1, len(y2) + 1)
plt.plot(x1,y1,marker=".",
         markersize=30,
         markerfacecolor="cyan",
         markeredgecolor="#32a875",
         linestyle="dashed",
        linewidth=3,
        color="#a032a8")
plt.plot(x2,y2,marker=".",
         markersize=24,
         markerfacecolor="#a83246",
         markeredgecolor="#32a875",
         linestyle="dotted",
        linewidth=5,
        color="#a8323a")


plt.show()