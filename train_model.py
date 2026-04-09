import pickle
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[2024],[2025],[2026],[2027],[2028]])
y = np.array([85, 90, 95, 100, 105])

model = LinearRegression()
model.fit(X, y)

pickle.dump(model, open("train_model.p", "wb"))