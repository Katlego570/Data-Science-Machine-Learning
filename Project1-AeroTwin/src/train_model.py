import numpy as np
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split

# Simulated sensor data: x, y, z positions
np.random.seed(42)
X = np.random.uniform(0, 10, (500, 3))

# Temperature: hotter near centre x=5
y = 900 - 40 * np.abs(X[:, 0] - 5) + np.random.normal(0, 10, 500)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Neural network model (base for PINN)
model = MLPRegressor(hidden_layer_sizes=(64, 64), max_iter=500)
model.fit(X_train, y_train)

score = model.score(X_test, y_test)
print("Model accuracy (R2):", round(score, 4))

# Predict temperature at a new point
point = [[5, 2, 1]]
prediction = model.predict(point)
print("Predicted temperature at", point, ":", round(prediction[0], 2), "°C")
