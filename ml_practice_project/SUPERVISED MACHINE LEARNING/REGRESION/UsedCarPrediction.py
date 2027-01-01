'''

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import pandas as pd

data = {
    "Car": [1,2,3,4,5,6,7,8,9,10,11,12],
    "Age": [1,2,3,4,5,2,6,3,7,4,8,5],
    "Mileage": [10000,20000,30000,45000,50000,15000,70000,35000,85000,40000,100000,60000],
    "Engine": [1200,1500,1200,1800,1500,2000,1200,2000,1500,1800,1200,2000],
    "Price": [2800000,2500000,2200000,2000000,1800000,3200000,1400000,2700000,1100000,2100000,900000,1900000]
}

df = pd.DataFrame(data)

# Features and target
X = df[["Age", "Mileage", "Engine"]]
y = df["Price"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Test prediction
y_pred = model.predict(X_test)

print("Predicted:", y_pred)
print("Actual:", y_test.values)

# Evaluation
print("MSE:", mean_squared_error(y_test, y_pred))
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# Model parameters
print("Intercept:", model.intercept_)
print("Coefficients:", model.coef_)

# New car prediction
new_car = pd.DataFrame({
    "Age": [3],
    "Mileage": [25000],
    "Engine": [1500]
})

prediction = model.predict(new_car)

print("Predicted Car Price:", prediction[0])
''' 


import numpy as np  
import pandas as pd 
from sklearn.model_selection import train_test_split  
from sklearn.linear_model import LogisticRegression  
from sklearn.preprocessing import StandardScaler 
from sklearn.metrics import accuracy_score  


data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8, 2, 3, 4, 5, 6, 7, 1, 8, 3, 5, 6, 4],
    "Prev":  [40, 45, 50, 55, 60, 65, 70, 80, 70, 35, 75, 45, 50, 85, 30, 90, 55, 65, 40, 60],
    "Pass":  [0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1]
}  

df = pd.DataFrame(data)

X = df[["Hours" ,"Prev"]]
y = df["Pass"]

#train test split  
X_train , X_test , y_train , y_test  = train_test_split (X , y , test_size= 0.25 , random_state= 42)

scalar = StandardScaler()
Xtr_s  = scalar.fit_transform(X_train)
Xte_s  = scalar.transform(X_test)

model  = LogisticRegression(C=np.inf)
model.fit(Xtr_s , y_train)


print(f"intercept : {model.intercept_}")
print(f"coeff : {model.coef_}")

print(f"test probablitiy pass hune  : {model.predict_proba(Xte_s)[:, 1]}")
print(f"test predict (1/0) : {model.predict(Xte_s)}")
print(f"test sahi : {y_test.to_numpy()}")
print(f"accuracy : {accuracy_score(y_test  , model.predict(Xte_s))}")
