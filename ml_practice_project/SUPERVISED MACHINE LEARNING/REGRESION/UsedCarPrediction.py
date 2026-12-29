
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
