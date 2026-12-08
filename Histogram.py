import matplotlib.pyplot as plt
import numpy as np 
#Histogram = A visual representation of the distribution of quantitative data . they group values into bins(intervals)
             #and counts how many fall in each rang
scores=np.random.normal(loc=80,scale=50,size=100)
scores=np.clip(scores,0,100)
plt.hist(scores,bins=20,
         color="lightgreen")
plt.title("Exam Scores")
plt.xlabel("score")
plt.ylabel("#of Students")
plt.show()