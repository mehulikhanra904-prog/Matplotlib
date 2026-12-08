import matplotlib.pyplot as plt 
import numpy as np
#Barchart= compare categories of data by representing each category 
categories=(["Grains","Fruit","Vegetables","protein","Diary","Sweets"])
values=([4,3,2,5,3,1])
plt.barh(categories,values,color="skyblue")
plt.title("Daily Consumption")
plt.xlabel("Food")
plt.ylabel("Quantity")

plt.show()
