print("Kathiravan-24BAF057")
import numpy as np
print("Q2 Distance Matrix Computation")
points = np.array([[2, 3], [5, 4], [8, 7], [1, 6]])
diff = points[:, np.newaxis, :] - points[np.newaxis, :, :]
distance_matrix = np.sqrt(np.sum(diff**2, axis=2))
print("Euclidean Distance Matrix:\n", distance_matrix)