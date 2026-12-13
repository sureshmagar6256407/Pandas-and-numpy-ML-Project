#import necessary library 
import numpy as  np 
import matplotlib.pyplot as plt 
from sklearn.linear_model import LinearRegression  

#generating random dataset
np.random.seed(42)
X = np.random.rand(50, 1) * 100  

Y = 3.5 * X + np.random.randn(50, 1) * 20   


# Creating and Training Linear Regression Model
model = LinearRegression()
model.fit(X, Y)   

#   Predicting Y Values
Y_pred = model.predict(X)

#Visualizing the Regression Line  
plt.figure(figsize=(8,6)) 
plt.scatter(X, Y, color='blue', label='Data Points') 
plt.plot(X, Y_pred, color='red', linewidth=2, label='Regression Line') 
plt.title('Linear Regression on Random Dataset')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid(True)
plt.show()