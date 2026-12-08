import matplotlib.pyplot as plt 
import numpy as np 
import pandas as pd
df=pd.read_csv("data.csv")
type_count=df["Type1"].value_counts()
plt.bar(type_count.index,type_count.value)
print(df["Type 1"].value_counts())