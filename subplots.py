import matplotlib.pyplot as plt
import numpy as np 
#Figure= the entire canvas 
#Ax= a single plot(subplot)
x = np.array([1,2,3,4,5])
figure,axes=plt.subplots(2,2)
axes[0,0].plot(x,x*2,color="red")
axes[0,0].set_title("x*2")
axes[0,1].plot(x,x**2,color="blue")
axes[0,1].set_title("x**2")
axes[1,1].plot(x,x**3,color="green")
axes[1,1].plot("x**4")
plt.tight_layout()
print(plt.subplots(2,3))
plt.show()


import matplotlib.pyplot as plt 
import numpy as np 
import pandas as pd
df=pd.read_csv("data.csv")
type_count=df["Type1"].value_counts()
plt.bar(type_count.index,type_count.value)
print(df["Type 1"].value_counts())