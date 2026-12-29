'''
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
'''



import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

np.set_printoptions(suppress=True, linewidth=150)

# ------------------------------------------------------------
# 1. DATA
# ------------------------------------------------------------
data = {
    "Car": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    "Age": [1, 2, 3, 4, 5, 2, 6, 3, 7, 4, 8, 5],
    "Mileage": [10000, 20000, 30000, 45000, 50000, 15000, 70000, 35000, 85000, 40000, 100000, 60000],
    "Engine": [1200, 1500, 1200, 1800, 1500, 2000, 1200, 2000, 1500, 1800, 1200, 2000],
    "Price": [2800000, 2500000, 2200000, 2000000, 1800000, 3200000, 1400000, 2700000, 1100000, 2100000, 900000, 1900000],
}
df = pd.DataFrame(data)

# Features (matrix X) and target (vector y)
X = df[["Age", "Mileage", "Engine"]]
y = df["Price"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ------------------------------------------------------------
# 2. PART A: sklearn version
# ------------------------------------------------------------
print("=" * 60)
print("PART A: sklearn")
print("=" * 60)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Predicted:", y_pred)
print("Actual:", y_test.values)
print("MSE:", mean_squared_error(y_test, y_pred))
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))
print("Intercept:", model.intercept_)
print("Coefficients:", model.coef_)

new_car = pd.DataFrame({"Age": [3], "Mileage": [25000], "Engine": [1500]})
print("Predicted Car Price:", model.predict(new_car)[0])

# ------------------------------------------------------------
# 3. PART B: same thing by hand with linear algebra (NumPy)
# ------------------------------------------------------------
print()
print("=" * 60)
print("PART B: by hand with NumPy (linear algebra)")
print("=" * 60)

Xtr = X_train.to_numpy(dtype=float)   # 9 x 3 matrix
Xte = X_test.to_numpy(dtype=float)    # 3 x 3 matrix
ytr = y_train.to_numpy(dtype=float)   # vector of 9
yte = y_test.to_numpy(dtype=float)    # vector of 3

# Add a column of 1s so the intercept b becomes part of w
A = np.column_stack([np.ones(len(Xtr)), Xtr])      # 9 x 4

# fit(): normal equation  w = (A^T A)^-1 A^T y
w = np.linalg.solve(A.T @ A, A.T @ ytr)
print("w (b, Age, Mileage, Engine):", w)

# predict(): matrix x vector
Ate = np.column_stack([np.ones(len(Xte)), Xte])    # 3 x 4
yp = Ate @ w
print("Predicted:", yp)
print("Actual:   ", yte)

# error vector
err = yte - yp
print("Error vector:", err)

# MSE = (err . err) / n      (norm squared, averaged)
mse = (err @ err) / len(err)
print("MSE (manual):", mse)

# MAE
mae = np.abs(err).sum() / len(err)
print("MAE (manual):", mae)

# R2 = 1 - SSE / SST, both are dot products
sse = err @ err
dev = yte - yte.mean()
sst = dev @ dev
r2 = 1 - sse / sst
print("SSE:", sse)
print("SST:", sst)
print("R2 (manual):", r2)

# New car: one dot product
new = np.array([1, 3, 25000, 1500.0])   # [1, Age, Mileage, Engine]
print("Predicted Car Price (manual):", new @ w)

# ------------------------------------------------------------
# 4. CHECK: manual result matches sklearn
# ------------------------------------------------------------
print()
print("=" * 60)
print("CHECK")
print("=" * 60)
print("Intercept match:   ", np.isclose(w[0], model.intercept_))
print("Coefficients match:", np.allclose(w[1:], model.coef_))
print("MSE match:         ", np.isclose(mse, mean_squared_error(y_test, y_pred)))
print("R2 match:          ", np.isclose(r2, r2_score(y_test, y_pred)))