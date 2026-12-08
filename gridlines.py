import matplotlib.pyplot as plt
import numpy as np
#grid()- helps make plot easier to read by adding references lines 
x=[1,2,3,4,5]
y=[90.6,78.9,45.6,22.89,1]
plt.grid(axis="x",
         linewidth=2,
         color="lightgray",
         linestyle="dashdot")
plt.plot(x,y)
plt.show()
