import matplotlib.pyplot as plt 
import numpy as np
#scatter graph=shows the relationship between two 
x1=np.array([0,1,1,2,3,4])#hours studied
y1=np.array([55,60,65,62,68,70])#grades
x2=([7,8,90,56,66,34])
y2=([55,65,23,77,123,59])

plt.scatter(x1,y1,color="skyblue",
                alpha=0.5,
                s=200)
plt.scatter(x2,y2,color="#32a852",
                alpha=0.9,
                s=700)

plt.xlabel("hours studied")
plt.ylabel("Grade")
plt.legend("red")

plt.show()
plt.title("Test scores")