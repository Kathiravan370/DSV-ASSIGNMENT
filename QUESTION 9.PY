print("Kathiravan-24BAD057")
import numpy as np
import matplotlib.pyplot as plt
print("Q9 Uncertainty Visualization")
x = np.arange(1, 11)
y = np.array([10, 12, 15, 18, 20, 22, 24, 23, 25, 27])
error = np.array([1, 1.2, 1.5, 1.3, 1.4, 1.6, 1.8, 1.7, 1.9, 2.0])
plt.figure(figsize=(7,5))
plt.plot(x, y)
plt.fill_between(x, y-error, y+error, alpha=0.3)
max_error_index = np.argmax(error)
plt.annotate("Max Uncertainty",
             (x[max_error_index], y[max_error_index]),
             xytext=(x[max_error_index], y[max_error_index]+5),
             arrowprops=dict())
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Uncertainty Visualization")
plt.show()