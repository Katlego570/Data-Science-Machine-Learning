import numpy as np
import matplotlib.pyplot as plt

# Simulated points on aircraft surface (x, y, z)
np.random.seed(42)
x = np.random.uniform(0, 10, 200)
y = np.random.uniform(0, 5, 200)
z = np.random.uniform(0, 2, 200)

# Simulated temperature: hotter near centre (x=5)
temp = 900 - 40 * np.abs(x - 5) + np.random.normal(0, 10, 200)

# 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
scatter = ax.scatter(x, y, z, c=temp, cmap='hot')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('AeroTwin - 3D Temperature Distribution')

plt.colorbar(scatter, label='Temperature (°C)')
plt.savefig('temperature_3d.png')
plt.show()

print("Max temperature:", round(temp.max(), 2), "°C")
print("Average temperature:", round(temp.mean(), 2), "°C")
print("3D visualization saved")
