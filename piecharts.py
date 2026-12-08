import matplotlib.pyplot as plt
import numpy as np
categories=["Freshman","Sophomores","Juniors","Seniors"]
values=([300,250,156,289])
colors=(["red","yellow","blue","green"])
plt.pie(values,labels=categories,
            autopct="%1.1f",
            colors=colors,
            explode=[0,0,0,0.1],
            shadow=True,
            startangle=180)
plt.title("MEHULI KHANRA")
        
plt.show()