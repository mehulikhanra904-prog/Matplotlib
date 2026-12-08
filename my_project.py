import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

x = np.array([10,45,67,43,24])
y1 = np.array([1,2,3,4,5])
y2=np.array([37,23,12,15,17])
plt.title("class size",fontsize=20,
          family="Arial",
          fontweight="bold",
          color="#e5eb34")
plt.xlabel("year",fontsize=20,
           family="Arial",
           color="#eb34d2")
plt.ylabel("students",fontsize=20,
           family="Arial",
           color="#eb34d2")
line_style=dict(marker=".",
         markersize=24,
         markerfacecolor="#73adba",
         markeredgecolor="#b8ba73",
         linestyle="-",
         linewidth=3,
         color="#78ba73")
plt.tick_params(axis="both",
                colors="#34ebe5")
plt.plot(x,y1,**line_style) # pyright: ignore[reportArgumentType]
plt.plot(x,y2)# pyright: ignore[reportArgumentType]

plt.xticks(x)





plt.show()
