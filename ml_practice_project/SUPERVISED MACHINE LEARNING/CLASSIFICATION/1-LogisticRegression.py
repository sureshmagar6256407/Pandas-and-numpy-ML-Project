
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
 
# ============================================================
# DATA: vidyarthi pass bhayo ki bhayena?  (classification)
# Hours = kati ghanta padhyo, Prev = agil ko exam ko number
# Pass = 1 (pass), 0 (fail)
# ============================================================
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8, 2, 3, 4, 5, 6, 7, 1, 8, 3, 5, 6, 4],
    "Prev":  [40, 45, 50, 55, 60, 65, 70, 80, 70, 35, 75, 45, 50, 85, 30, 90, 55, 65, 40, 60],
    "Pass":  [0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1],
}
df = pd.DataFrame(data)
 
X = df[["Hours", "Prev"]]     # matrix (feature)
y = df["Pass"]                # vector (0 ya 1)
 
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
 
# ============================================================
# PART A: MATH BINA (sklearn le sabai garchha)
# ============================================================
print("=" * 60)
print("PART A: sklearn (math bina)")
print("=" * 60)
 
scaler = StandardScaler()
Xtr_s = scaler.fit_transform(X_train)     # train bata mean/std sikera scale
Xte_s = scaler.transform(X_test)          # test lai tyahi mean/std le scale
 
model = LogisticRegression(C=np.inf)      # C=np.inf: simple version (regularization chhaina)
model.fit(Xtr_s, y_train)
 
print("b =", model.intercept_)
print("w =", model.coef_)
print("Test probability (pass hune):", model.predict_proba(Xte_s)[:, 1])
print("Test predict (0/1):", model.predict(Xte_s))
print("Test sahi:         ", y_test.to_numpy())
print("Accuracy:", accuracy_score(y_test, model.predict(Xte_s)))
 










#=========================================================
# PART B: MATH SANGA (haat le, sklearn model chhaina)
# ============================================================
print()
print("=" * 60)
print("PART B: haat le math le (gradient descent)")
print("=" * 60)

Xtr = X_train.to_numpy(dtype=float)
ytr = y_train.to_numpy(dtype=float)
Xte = X_test.to_numpy(dtype=float)
yte = y_test.to_numpy(dtype=float)

# feature scaling (linear regression ma jastai)
mean = Xtr.mean(axis=0)
std = Xtr.std(axis=0)
Xtr_s2 = (Xtr - mean) / std
Xte_s2 = (Xte - mean) / std


def sigmoid(z):
    # z (kunai pani number) lai 0 ra 1 bichma leune
    return 1 / (1 + np.exp(-z))


n = len(Xtr_s2)
w = np.zeros(2)       # suru ma w1, w2 = 0, 0
b = 0.0               # suru ma b = 0
lr = 0.1              # learning rate

for step in range(1, 5001):
    z = Xtr_s2 @ w + b                 # linear regression jastai: Xw + b
    p = sigmoid(z)                     # sigmoid le probability banaune (0 dekhi 1)
    err = ytr - p                      # error = sahi (0/1) - probability

    # log loss: model kati galat (MSE ko satta)
    loss = -np.mean(ytr * np.log(p) + (1 - ytr) * np.log(1 - p))

    # slope (gradient) -- linear regression jastai, bas p le predict ko thau liyo
    slope_w = -(1 / n) * (Xtr_s2.T @ err)
    slope_b = -(1 / n) * err.sum()

    w = w - lr * slope_w               # naya w
    b = b - lr * slope_b               # naya b

    if step in (1, 2, 3, 10, 100, 1000, 5000):
        print(f"step {step:4d}:  loss = {loss:.4f}")

print("\nb =", b)
print("w =", w)

p_te = sigmoid(Xte_s2 @ w + b)         # test ko probability
pred_te = (p_te >= 0.5).astype(float)  # 0.5 bhanda badhi bhaye 1, natra 0
print("Test probability (pass hune):", np.round(p_te, 4))
print("Test predict (0/1):", pred_te)
print("Test sahi:         ", yte)
print("Accuracy:", np.mean(pred_te == yte))

# ============================================================
# CHECK
# ============================================================
print()
print("CHECK (sklearn sanga milchha ki?)")
print("b milyo?", np.isclose(b, model.intercept_[0], atol=1e-2))
print("w milyo?", np.allclose(w, model.coef_[0], atol=1e-2))
